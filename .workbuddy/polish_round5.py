# -*- coding: utf-8 -*-
"""迭代 5：遍历 118 讲，检查交叉引用方向、链接锚点与排版细节。"""
import json
import pathlib
import re
from collections import defaultdict

ROOT = pathlib.Path(__file__).resolve().parent.parent
SPEC = json.loads((ROOT / ".workbuddy" / "course-spec.json").read_text(encoding="utf-8"))
LESSONS = SPEC["lessons"]
texts = {l["num"]: (ROOT / l["file"]).read_text(encoding="utf-8") for l in LESSONS}

print("=" * 78)
print("迭代 5 · 交叉引用 / 锚点 / 排版（遍历 118 讲全文）")
print("=" * 78)

# 1. 后序引用：本讲正文提到比自己靠后的讲次，检查同句是否有预告措辞
future = defaultdict(list)
for num, s in texts.items():
    for m in re.finditer(r"[^\n。；]{0,60}第\s*(\d{3})\s*讲[^\n。；]{0,60}", s):
        target = int(m.group(1))
        if target > num + 1:
            sent = m.group(0)
            if not re.search(r"后面|后续|将|会|下一|第\s*\d+\s*阶段|阶段[一二三四五六七八九十]|预告|留到|再讲|展开|见第|详见|到时", sent):
                future[num].append((target, sent.strip()[:100]))

print("\n【引用后序讲次但同句无预告措辞】共 %d 讲 / %d 处" %
      (len(future), sum(len(v) for v in future.values())))
for num in sorted(future)[:18]:
    for target, sent in future[num][:2]:
        print("  讲%03d → 第%03d讲：%s" % (num, target, sent))

# 2. 站内锚点链接
anchors = []
for num, s in texts.items():
    for m in re.finditer(r"\]\((/[^)#]+)#([^)]+)\)", s):
        anchors.append((num, m.group(1), m.group(2)))
print("\n【站内锚点链接】%d 条 %s" % (len(anchors), anchors[:6]))

# 3. 代码块语言标签
langs = defaultdict(int)
for num, s in texts.items():
    inside = False
    for line in s.splitlines():
        st = line.strip()
        if st.startswith("```"):
            if not inside:
                langs[st[3:].strip() or "(空)"] += 1
                inside = True
            else:
                inside = False
print("\n【代码块语言标签】%s（共 %d 块）" % (dict(langs), sum(langs.values())))

# 4. Callout type 取值
types = defaultdict(int)
for num, s in texts.items():
    for m in re.finditer(r'<Callout\b[^>]*\btype="([^"]*)"', s):
        types[m.group(1)] += 1
print("【Callout type】%s" % dict(types))

# 5. 表格列数不一致（同一段表格内）
bad_tables = []
for num, s in texts.items():
    lines = s.splitlines()
    i = 0
    while i < len(lines):
        if lines[i].strip().startswith("|") and i + 1 < len(lines) and re.match(r"^\|[\s:|-]+\|$", lines[i+1].strip()):
            cols = lines[i].count("|")
            j = i + 2
            while j < len(lines) and lines[j].strip().startswith("|"):
                if lines[j].count("|") != cols:
                    bad_tables.append((num, j + 1, cols, lines[j].count("|")))
                j += 1
            i = j
        else:
            i += 1
print("\n【表格列数不一致】%d 行 %s" % (len(bad_tables), bad_tables[:10]))

# 6. 连续 3 个以上空行
blank = []
for num, s in texts.items():
    for m in re.finditer(r"\n{4,}", s):
        blank.append((num, s[:m.start()].count("\n") + 1))
print("【连续 3 个以上空行】%d 处 %s" % (len(blank), blank[:10]))
