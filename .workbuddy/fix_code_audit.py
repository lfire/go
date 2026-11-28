# -*- coding: utf-8 -*-
"""全站代码审查后的问题修复（L8–L10 语义抽查结论）。

精确字符串替换；若某条 old 未命中会报警，避免静默失败。
"""
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent

FIXES = {
    # ---- 第 117 讲：RV 字符串字典序比较导致乱序防护反了（严重） ----
    "docs/projects/cloud-operator.md": [
        ('// 文件：internal/informer/store.go\npackage main\n\nimport (\n\t"fmt"\n\t"sync"\n)',
         '// 文件：internal/informer/store.go\npackage main\n\nimport (\n\t"fmt"\n\t"strconv"\n\t"sync"\n)'),
        ("`Update` 用 `resourceVersion` 字符串比较判断乱序。",
         "`Update` 用 `resourceVersion` 的**数值**比较判断乱序——直接按字符串字典序会把 `\"100\"` 判成小于 `\"99\"`，让迟到事件被接受。"),
        ("// Update 拒绝乱序事件：RV 不大于当前值就丢弃，返回是否接受。\n"
         "func (s *Store) Update(o Object) bool {\n"
         "\ts.mu.Lock()\n"
         "\tdefer s.mu.Unlock()\n"
         "\tif cur, ok := s.byK[o.Key]; ok && cur.ResourceVersion >= o.ResourceVersion {",
         "// RV 是 uint64 的十进制字符串：字典序会把 \"100\" 判成小于 \"99\"，必须按数值比较。\n"
         "func rvAtLeast(cur, incoming string) bool {\n"
         "\ta, errA := strconv.ParseUint(cur, 10, 64)\n"
         "\tb, errB := strconv.ParseUint(incoming, 10, 64)\n"
         "\tif errA != nil || errB != nil {\n"
         "\t\treturn cur >= incoming // 非数字 RV 退回字典序\n"
         "\t}\n"
         "\treturn a >= b\n"
         "}\n\n"
         "// Update 拒绝乱序事件：RV 不大于当前值就丢弃，返回是否接受。\n"
         "func (s *Store) Update(o Object) bool {\n"
         "\ts.mu.Lock()\n"
         "\tdefer s.mu.Unlock()\n"
         "\tif cur, ok := s.byK[o.Key]; ok && rvAtLeast(cur.ResourceVersion, o.ResourceVersion) {"),
    ],
    # ---- 第 118 讲：P99 用 (n-1)*0.99 取整，2 个样本返回下界 320，与输出 410 矛盾 ----
    "docs/projects/ai-gateway.md": [
        ('\t"log/slog"\n\t"os"\n\t"sort"', '\t"log/slog"\n\t"math"\n\t"os"\n\t"sort"'),
        ("\tidx := int(float64(len(cp)-1) * 0.99)\n\treturn cp[idx]",
         "\t// nearest-rank：取 ceil(n*0.99) 个样本里最后一个，小样本时 P99 才落在上限\n"
         "\tidx := int(math.Ceil(float64(len(cp)) * 0.99)) - 1\n"
         "\tif idx < 0 {\n\t\tidx = 0\n\t}\n"
         "\tif idx >= len(cp) {\n\t\tidx = len(cp) - 1\n\t}\n"
         "\treturn cp[idx]"),
    ],
    # ---- 第 105 讲：输出与代码格式不符 ----
    "docs/projects/net-shortlink.md": [
        ("重启后首个: 1001 code=g7", "重启后首个: 1001 G9"),
        ("命中已存在短码: https://go.dev err=nil", "命中已存在短码: https://go.dev err=<nil>"),
    ],
    # ---- 第 106 讲：err=nil / bytes 数值与实际不符 ----
    "docs/projects/net-image-server.md": [
        ("合法小图: 2 2 png err=nil", "合法小图: 2 2 png err=<nil>"),
        ("EXIF 方向: 6 err=nil", "EXIF 方向: 6 err=<nil>"),
        ("首次: 200 bytes= 17 ETag 有引号= true", "首次: 200 bytes= 16 ETag 有引号= true"),
        ("合法校验: err=nil", "合法校验: err=<nil>"),
    ],
    # ---- 第 113 讲：Predict 解析把 clean 布尔值说反 ----
    "docs/projects/kv-3-async.md": [
        ("replayOne 把 clean 置为 false 并返回当前 pos；Replay 收到后停止遍历，返回该干净位点和 nil。",
         "replayOne 把 clean 置为 true（读不满 8 字节头即干净段尾）并返回当前 pos；Replay 遍历完所有段后返回该干净位点和 nil。"),
    ],
    # ---- 第 115 讲：OutputBox 漏了 state= 字段 ----
    "docs/projects/micro-ecommerce.md": [
        ('output="err=saga: aborted at charge: payment declined"',
         'output="err=saga: aborted at charge: payment declined\\nstate=map[order:CANCELED payment:none stock:10]"'),
    ],
    # ---- 第 116 讲：令牌桶通过数受计时影响，不能写成确定值 ----
    "docs/projects/micro-seckill.md": [
        ('output="limiter passed=10000 quota admitted=300 quota left=0"',
         'output="limiter passed≈10000 quota admitted=300 quota left=0"'),
        ("10 万次请求经令牌桶剩 1 万，再经一次性配额只剩 300 个进入预扣",
         "10 万次请求经令牌桶通过约 1 万（受计时影响），再经一次性配额只剩 300 个进入预扣"),
    ],
    # ---- 第 108 讲：GC 后堆增量并非精确 0 ----
    "docs/projects/data-sql-tool.md": [
        ("执行后常驻堆增量=0 KB", "执行后常驻堆增量≈0 KB"),
    ],
}


def main():
    total = 0
    miss = []
    for rel, pairs in FIXES.items():
        p = ROOT / rel
        s = p.read_text(encoding="utf-8")
        for old, new in pairs:
            if old in s:
                s = s.replace(old, new, 1)
                total += 1
            elif new in s:
                pass  # 已修过
            else:
                miss.append((rel, old[:64]))
        p.write_text(s, encoding="utf-8")
    print("代码审查修复：%d 处替换完成" % total)
    for rel, old in miss:
        print("  ! 未命中 %s : %s" % (rel, old))


if __name__ == "__main__":
    main()
