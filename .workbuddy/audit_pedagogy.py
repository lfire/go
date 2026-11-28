# -*- coding: utf-8 -*-
"""教学设计审查：知识递进 / 学习闭环 / 结构一致性 / 概念前置。

只读诊断，不修改文件。输出「硬指标问题」与「需人工判断的候选」两类。
"""
import json
import pathlib
import re
import sys
from collections import defaultdict

ROOT = pathlib.Path(__file__).resolve().parent.parent
SPEC = json.loads((ROOT / ".workbuddy" / "course-spec.json").read_text(encoding="utf-8"))
LESSONS = SPEC["lessons"]
BY = {l["num"]: l for l in LESSONS}

problems = defaultdict(list)
notes = defaultdict(list)


def add(cat, num, msg):
    problems[cat].append((num, msg))


# 关键概念 → 正式讲解讲次（按目录人工核定，避免 title 里同名英文词误判）
FIRST = {
    "闭包": 15, "interface": 19, "defer": 21, "泛型": 22, "reflect": 23,
    "逃逸分析": 27, "interface 底层": 30, "GC": 33, "GMP": 40,
    "goroutine": 39, "channel": 42, "select": 44, "context": 47,
    "net/http": 61, "gRPC": 72, "CAP": 83, "Raft": 88, "WAL": 113, "SSE": 118,
}

texts = {}
for l in LESSONS:
    texts[l["num"]] = (ROOT / l["file"]).read_text(encoding="utf-8")

# ---------------------------------------------------------------- 学习闭环
for l in LESSONS:
    num, s, stage = l["num"], texts[l["num"]], l["stage"]
    if "<StageHeader" not in s:
        add("闭环", num, "缺 StageHeader")
    if not re.search(r'\bprereq="[^"]+"', s):
        add("闭环", num, "缺 prereq")
    cl = re.search(r"<CheckList\b([^>]*)>", s)
    if not cl:
        add("闭环", num, "缺 CheckList 本讲目标")
    else:
        items = re.search(r":items='(\[.*?\])'", cl.group(1))
        if not items:
            add("闭环", num, "CheckList 缺 items")
        else:
            try:
                arr = json.loads(items.group(1))
                if len(arr) < 3:
                    add("闭环", num, "目标仅 %d 条，偏少" % len(arr))
                # 只把「了解 X / 熟悉 X」这类空泛且极短的目标算问题；
                # 「知道 defer 的执行时机与两条规则」「分清数组是值」都是具体动作，不算
                vague = [x for x in arr if re.match(
                    r"^(了解|熟悉|学习|认识)\s*\S{0,6}$", str(x))]
                if vague:
                    add("闭环", num, "目标过于空泛：%s" % str(vague[0])[:30])
            except Exception:
                add("闭环", num, "CheckList items JSON 非法")
    for marker, label in [("## 动手练一练", "动手练一练"),
                          ("## 随堂检测", "随堂检测"),
                          ("## 一页纸速记", "一页纸速记"),
                          ("## 小结与下一讲", "小结与下一讲")]:
        if marker not in s:
            add("闭环", num, "缺区块 " + label)
    if "<KnowledgeCard" not in s:
        add("闭环", num, "缺 KnowledgeCard")
    # 直觉引入：普通讲次用「## 1. 先建立直觉」，L10 用「## 0. 项目定位」
    if stage == "L10":
        if "## 0. " not in s:
            add("骨架", num, "L10 缺「0. 项目定位与真实场景」开场")
    elif "先建立直觉" not in s:
        add("骨架", num, "缺「先建立直觉」开场")

    # 二级标题编号连续性
    h2 = [int(m.group(1)) for m in re.finditer(r"^## (\d+)\. ", s, re.M)]
    seqs = (list(range(1, len(h2) + 1)), list(range(0, len(h2))))
    if h2 and h2 not in seqs:
        add("骨架", num, "二级标题序号不连续 " + str(h2))

# ---------------------------------------------------------------- prereq 递进
for l in LESSONS:
    num, s = l["num"], texts[l["num"]]
    pr = re.search(r'<StageHeader\b([^>]*?)\bprereq="([^"]*)"', s, re.S)
    if not pr:
        continue
    refs = [int(x) for x in re.findall(r"第\s*(\d{1,3})\s*讲", pr.group(2))]
    if refs and max(refs) < num - 12:
        notes["prereq 跨度"].append((num, "prereq 只引到第 %03d 讲，距本讲 %d 讲" % (max(refs), num - max(refs))))

# ---------------------------------------------------------------- 概念前置候选
for kw, first in sorted(FIRST.items(), key=lambda x: x[1]):
    early = []
    for num in sorted(texts):
        if num >= first:
            break
        s = texts[num]
        # 只统计正文正文段落（跳过组件属性与代码块），避免链接/预告文字干扰
        body = re.sub(r"```.*?```", "", s, flags=re.S)
        body = re.sub(r"<[A-Z][^>]*>", "", body)
        # 英文缩写大小写敏感 + 词边界，避免把切片容量 cap 当成 CAP、把 gc 子串当 GC
        pat = (r"\b" + re.escape(kw) + r"\b") if re.match(r"^[A-Za-z/]+$", kw) else re.escape(kw)
        if re.search(pat, body, 0 if re.match(r"^[A-Za-z/]+$", kw) else re.I):
            early.append(num)
    if early:
        notes["提前提及"].append((kw, first, early[:8], len(early)))

# ---------------------------------------------------------------- 输出
print("=" * 78)
print("教学设计审查：学习闭环 / 骨架 / 递进")
print("=" * 78)
total = 0
for cat in ("闭环", "骨架"):
    items = problems[cat]
    total += len(items)
    print(f"\n【{cat}】硬指标问题 {len(items)} 条")
    for num, msg in items[:25]:
        print(f"  讲{num:03d}  {msg}")
    if len(items) > 25:
        print(f"  ... 还有 {len(items) - 25} 条")

print("\n【需人工判断的候选】")
for kw, first, early, n in notes["提前提及"]:
    print("  %-12s 正式讲次 %03d | 之前 %2d 讲正文出现：%s" %
          (kw, first, n, ",".join("%03d" % x for x in early)))
print("\n  prereq 跨度较大（非错误，仅提示）：")
for num, msg in notes["prereq 跨度"][:8]:
    print("    讲%03d  %s" % (num, msg))
print("\n硬指标问题合计:", total)
sys.exit(1 if total else 0)
