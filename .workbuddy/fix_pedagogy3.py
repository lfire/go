# -*- coding: utf-8 -*-
"""教学设计审查第三批：进阶段落标注（L3）+ 术语首次定义 + 前置用法回指。

幂等；只加标注、括注与 <Term>，不改代码、不重排讲次。
"""
import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parent.parent

ADVANCED = (
    '<Callout type="note" title="进阶选读 · 首次学习可跳过" '
    'text="本段沿运行时/编译器源码做推导，属于加深理解的可选层。'
    '第一次学建议先掌握本讲主线与可运行结论，遇到尚未讲过的源码术语不必停下，'
    '学完对应讲次再回看，不影响后续理解。" />'
)

FIXES = {
    # ---- 083：ReadIndex 首次出现早于 088 讲定义，且在 CAP 故障表里当已知使用 ----
    "docs/distributed/cap-base.md": [
        ("| 读请求落在落后副本 | 走 ReadIndex 或读多数派取新值 |",
         "| 读请求落在落后副本 | 走 ReadIndex（先向 Leader 确认仍是主再读状态机，第 088 讲详述）或读多数派取新值 |"),
    ],
    # ---- 111：Apply 词形与 WAL 缩写 ----
    "docs/projects/kv-1-memory.md": [
        ("`Apply` 把它落到任意实现",
         "包级函数 `Apply(s, c)` 把它落到任意实现（本讲要把它收进 `Storage` 接口，成为唯一方法）"),
        ("网络帧、WAL 记录、Raft 日志更希望只搬运**一条命令**",
         "网络帧、WAL（写前日志，第 113 讲展开）记录、Raft 日志更希望只搬运**一条命令**"),
    ],
    # ---- 117：主场讲次补 CRD / Reconcile 术语 ----
    "docs/projects/cloud-operator.md": [
        ("本讲要解决的核心矛盾可以浓缩成一句话：",
         "先认两个术语：<Term word=\"CRD\" text=\"CustomResourceDefinition，K8s 里用户自定义的资源类型，"
         "用 OpenAPI schema 声明期望状态的字段与合法值\" />；"
         "<Term word=\"Reconcile\" text=\"调谐循环：反复读取实际状态、与 CRD 声明的期望状态比对，"
         "每次只推进一步动作，直到两者一致；与第 092 讲 GitOps『现实向声明收敛』是同一套思路\" />。\n\n"
         "本讲要解决的核心矛盾可以浓缩成一句话："),
    ],
    # ---- 118：SSE 全称（TTFT 已有 Term，且中文全称先出现，无需改） ----
    "docs/projects/ai-gateway.md": [
        ('<Term word="TTFT" text="Time To First Token，从请求发出到收到第一个数据块的时间，是流式体验最关键的指标，与整段生成时长无关" />',
         '<Term word="TTFT" text="Time To First Token，从请求发出到收到第一个数据块的时间，是流式体验最关键的指标，与整段生成时长无关" />\n'
         '<Term word="SSE" text="Server-Sent Events，基于普通 HTTP 的服务端单向事件流，'
         '帧以 data:/event:/id: 文本行组织；第 064 讲给过零依赖实现，本讲做逐帧转发" />'),
    ],
    # ---- 039：ctx.Done() 早于 047 讲，补归属 ----
    "docs/concurrency/goroutine.md": [
        ("从 `jobs` 关闭或 `ctx.Done()` 退出",
         "从 `jobs` 关闭或 `ctx.Done()`（取消信号，第 047 讲展开）退出"),
    ],
}


def main():
    total, miss = 0, []
    for rel, pairs in FIXES.items():
        p = ROOT / rel
        s = p.read_text(encoding="utf-8")
        for old, new in pairs:
            if old in s:
                s = s.replace(old, new, 1)
                total += 1
            elif new in s:
                pass
            else:
                miss.append((rel, old[:66]))
        p.write_text(s, encoding="utf-8")

    # L3 的 9 个「推导链」加进阶选读标注
    marked = 0
    for p in (ROOT / "docs").rglob("*.md"):
        if ".vitepress" in str(p):
            continue
        s = p.read_text(encoding="utf-8")
        if ADVANCED in s:
            continue
        new, n = re.subn(r"^(### 推导链：[^\n]+)$",
                         lambda m: m.group(1) + "\n\n" + ADVANCED,
                         s, flags=re.M)
        if n:
            p.write_text(new, encoding="utf-8")
            marked += n

    print("教学改进第三批：精确替换 %d 处 | 推导链标注 %d 处" % (total, marked))
    for rel, old in miss:
        print("  ! 未命中 %s : %s" % (rel, old))


if __name__ == "__main__":
    main()
