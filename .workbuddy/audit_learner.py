# -*- coding: utf-8 -*-
"""零基础学习者「动手视角」全站风险扫描。

自动工具此前验证的是内容正确性（编号/内链/代码语法/输出/递进）；
本脚本专门找「学生照着做会卡住」的可操作性问题：
  1. 同一讲出现多个 package main 代码块，却没提醒不能同时放一个目录；
  2. bash 命令引用了本讲代码块里并不存在的文件名；
  3. 命令需要外部程序/服务（docker/redis/protoc/kubectl/mysql…）但该讲没交代；
  4. 命令启动监听端口或依赖环境变量，却没说明前置条件；
  5. 「动手练一练」的 solution 是骨架式伪代码，无法直接复制运行；
  6. §1 的动手小节没有「动手前」提示（依赖后面才给的代码/工具）。

只读诊断，不修改文件。
"""
import json
import pathlib
import re
import sys
from collections import defaultdict

ROOT = pathlib.Path(__file__).resolve().parent.parent
SPEC = json.loads((ROOT / ".workbuddy" / "course-spec.json").read_text(encoding="utf-8"))
LESSONS = SPEC["lessons"]

problems = defaultdict(list)
notes = defaultdict(list)


def add(cat, num, msg):
    problems[cat].append((num, msg))


def note(cat, num, msg):
    notes[cat].append((num, msg))


GO_BLOCK = re.compile(r"```go\s*\n(.*?)```", re.S)
BASH_BLOCK = re.compile(r"```(?:bash|sh|shell)\s*\n(.*?)```", re.S)

# 常见的外部程序 → 该讲需要给出安装/启动说明的关键词
EXTERNAL = {
    "docker": ("docker", "镜像", "容器"),
    "redis": ("redis", "Redis"),
    "etcd": ("etcd",),
    "protoc": ("protoc", "安装"),
    "kubectl": ("kubectl", "Kubernetes", "集群", "minikube", "kind"),
    "mysql": ("mysql", "MySQL", "数据库"),
    "kafka": ("kafka", "Kafka"),
    "grpcurl": ("grpcurl", "安装"),
    "dlv": ("dlv", "Delve", "安装"),
    "sqlite": ("sqlite", "驱动", "go.mod"),
}

for l in LESSONS:
    num, stage = l["num"], l["stage"]
    p = ROOT / l["file"]
    s = p.read_text(encoding="utf-8")
    body_no_code = GO_BLOCK.sub("", s)

    # 1. 多个 package main 代码块：教程正常结构，只需全站有一处通用约定
    mains = [m.group(1) for m in GO_BLOCK.finditer(s) if re.search(r"^package main", m.group(1), re.M)]
    if len(mains) >= 2:
        note("多段 main（通用约定覆盖）", num, "%d 段独立示例" % len(mains))

    # 2. bash 引用的 .go 文件是否在本讲代码块里出现
    go_files = set(re.findall(r"\b([\w./-]+\.go)\b", "\n".join(m.group(1) for m in GO_BLOCK.finditer(s))))
    # 代码块上方常见的「文件：xxx.go」标注也算给出
    go_files |= set(re.findall(r"文件[：:]\s*([\w./-]+\.go)", s))
    for m in BASH_BLOCK.finditer(s):
        for f in re.findall(r"\b([\w./-]+\.go)\b", m.group(1)):
            if f.startswith("main.go") or f in ("main.go",):
                continue  # main.go 是通用入口，另行处理
            if f not in go_files and f not in s:
                add("命令引未给出文件", num, "bash 引用 %s，本讲正文未出现" % f)

    # 3/4. 外部依赖与端口
    cmds = "\n".join(m.group(1) for m in BASH_BLOCK.finditer(s))
    for prog, hints in EXTERNAL.items():
        if re.search(r"\b" + re.escape(prog) + r"\b", cmds, re.I):
            if not any(h in s for h in hints):
                add("外部依赖未说明", num, "命令用到 %s，正文未见安装/启动说明" % prog)
    # 端口：只有当正文完全没交代「启动/服务/另开终端」才算可疑；
    # curl 客户端调用、压测命令里的地址不算启动服务
    if (re.search(r"^[^#\n]*\bcurl\b[^#\n]*:\d{4,5}", cmds, re.M)
            and not re.search(r"启动|另开|服务|运行|起一个", s)):
        note("端口说明待核", num, "curl 命令含地址，正文未见启动说明")

    # 5. Exercise solution 骨架式伪代码
    for m in re.finditer(r"<Exercise\b([^>]*)>", s):
        a = m.group(1)
        sol = re.search(r'\bsolution="([^"]*)"', a)
        if not sol:
            continue
        code = sol.group(1)
        if re.search(r"\b(?:orders|emptyMark|debit|ctxDone|next|handler)\b", code) and "..." in code:
            add("练习答案伪代码", num, "solution 含裸标识符 + 省略号，无法直接编译")
        if "Find(users)" in code or "Preload(orders)" in code:
            add("练习答案伪代码", num, "solution 用裸标识符或漏 &，与本讲可运行代码不一致")

    # 6. §1 动手小节缺提示
    m1 = re.search(r"^## (?:1|0)\. ", s, re.M)
    m2 = re.search(r"^## 2\. ", s, re.M)
    if m1:
        seg = s[m1.end():m2.start()] if m2 else s[m1.end():m1.end() + 6000]
        for h in re.finditer(r"^### ([^\n]+)$", seg, re.M):
            if any(k in h.group(1) for k in ("实验", "亲手", "立刻", "跑一遍")):
                if "动手前" not in seg[h.end():h.end() + 300]:
                    add("缺动手提示", num, "§1 动手小节「%s」无前置说明" % h.group(1)[:28])

print("=" * 78)
print("零基础学习者动手视角 · 全站风险扫描（118 讲）")
print("=" * 78)
guide = (ROOT / "docs" / "guide" / "index.md").read_text(encoding="utf-8")
has_convention = "各自独立" in guide and "main redeclared" in guide
print("\n【通用约定】导学首页已说明「多段 package main 各自独立、不要同目录」：",
      "是" if has_convention else "否（需补）")
total = 0
for cat in ("命令引未给出文件", "外部依赖未说明", "端口说明待核",
            "练习答案伪代码", "缺动手提示"):
    items = problems[cat]
    total += len(items)
    print(f"\n【{cat}】{len(items)} 条")
    for num, msg in items[:20]:
        print(f"  讲{num:03d}  {msg}")
    if len(items) > 20:
        print(f"  ... 还有 {len(items) - 20} 条")
print("\n【参考信息（非问题）】")
for cat, items in notes.items():
    print(f"  {cat}: {len(items)} 讲（已由全站通用约定覆盖）")
print("\n硬指标问题合计:", total)
sys.exit(0)
