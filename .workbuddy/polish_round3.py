# -*- coding: utf-8 -*-
"""迭代 3：遍历 118 讲，检查术语定义一致性、缩写首现、关键常量与版本口径。"""
import json
import pathlib
import re
from collections import defaultdict

ROOT = pathlib.Path(__file__).resolve().parent.parent
SPEC = json.loads((ROOT / ".workbuddy" / "course-spec.json").read_text(encoding="utf-8"))
LESSONS = SPEC["lessons"]

texts = {l["num"]: (ROOT / l["file"]).read_text(encoding="utf-8") for l in LESSONS}
TERM = re.compile(r'<Term word="([^"]+)"\s+text="([^"]*)"\s*/>')

# 1. 同一个词被定义多次，且文本不一致
defs = defaultdict(list)
for num, s in texts.items():
    for m in TERM.finditer(s):
        defs[m.group(1)].append((num, m.group(2)))

# 2. 缩写首次出现的讲次与「首次解释」的讲次
ABBR = ["GIL", "GC", "IR", "BCE", "SSA", "itab", "hmap", "tophash", "DRF-SC",
        "TOCTOU", "Quorum", "ReadIndex", "CRD", "Reconcile", "SSE", "TTFT",
        "WAL", "fencing", "RPO", "RTO", "SLO", "SLI", "p99", "P99", "ADR",
        "GOMAXPROCS", "ABI", "PGO", "NDJSON", "DAG", "LSM", "MVCC"]

# 3. 关键常量的全站写法
CONST = {
    "recordHead": r"recordHead\s*=\s*(\d+)",
    "maxSmallSize": r"maxSmallSize\s*=\s*(\d+)",
    "TCP帧头字节": r"(\d+)\s*字节(?:定长)?帧?头",
    "WAL记录头字节": r"头部?\s*(?:length|crc)[^\n]{0,40}?(\d+)\s*字节",
}

print("=" * 78)
print("迭代 3 · 术语 / 数值 / 版本一致性（遍历 118 讲全文）")
print("=" * 78)
print("\n【术语定义冲突】")
conf = 0
for word, items in sorted(defs.items()):
    uniq = {t for _, t in items}
    if len(items) > 1 and len(uniq) > 1:
        conf += 1
        print("  「%s」定义 %d 次且措辞不同：%s" % (word, len(items), [n for n, _ in items]))
        for n, t in items[:3]:
            print("      讲%03d: %s" % (n, t[:72]))
print("  合计 %d 个词（0 表示全部一致）" % conf)

print("\n【缩写首次出现 vs 首次解释】")
for a in ABBR:
    first_use = None
    first_expl = None
    for num in sorted(texts):
        s = texts[num]
        pat = re.compile(r"(?<![A-Za-z])" + re.escape(a) + r"(?![A-Za-z])")
        if first_use is None and pat.search(s):
            first_use = num
        # 解释信号：Term、中文括注、「即/指/全称/是」紧邻
        if first_expl is None and (
            re.search(r'<Term word="' + re.escape(a) + r'"', s)
            or re.search(re.escape(a) + r"[（(][^）)]{4,}", s)
            or re.search(r"(?:即|指|全称|称为|意思是|表示)[^\n]{0,12}" + re.escape(a), s)
        ):
            first_expl = num
    if first_use and (first_expl is None or first_expl > first_use):
        print("  %-10s 首次出现讲%03d | 首次解释讲%s" % (a, first_use, first_expl or "无"))

print("\n【关键常量写法分布】")
for name, pat in CONST.items():
    vals = defaultdict(list)
    for num, s in texts.items():
        for m in re.finditer(pat, s):
            vals[m.group(1)].append(num)
    if vals:
        print("  %-16s %s" % (name, {v: sorted(set(n))[:6] for v, n in vals.items()}))

print("\n【版本号口径分布】")
vers = defaultdict(int)
for num, s in texts.items():
    for v in re.findall(r"Go 1\.(?:21|22|23|24|25|26)(?:\.\d+)?", s):
        vers[v] += 1
for v, c in sorted(vers.items(), key=lambda x: -x[1])[:12]:
    print("  %-12s %d 处" % (v, c))
