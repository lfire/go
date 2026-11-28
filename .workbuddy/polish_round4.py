# -*- coding: utf-8 -*-
"""迭代 4：遍历 118 讲，检查随堂检测的逻辑一致性与学习闭环覆盖。"""
import json
import pathlib
import re
from collections import Counter

ROOT = pathlib.Path(__file__).resolve().parent.parent
SPEC = json.loads((ROOT / ".workbuddy" / "course-spec.json").read_text(encoding="utf-8"))
LESSONS = SPEC["lessons"]
texts = {l["num"]: (ROOT / l["file"]).read_text(encoding="utf-8") for l in LESSONS}

TAG = re.compile(r"<(Quiz|Predict|FillBlank)\b([^>]*)>")

print("=" * 78)
print("迭代 4 · 检测题逻辑与学习闭环（遍历 118 讲全文）")
print("=" * 78)

neg, pos, dup, absol, no_explains = [], [], [], [], []
quiz_total = predict_total = fb_total = 0
for num, s in texts.items():
    for m in TAG.finditer(s):
        kind, a = m.group(1), m.group(2)
        q = re.search(r'\bq="([^"]*)"', a)
        opts = re.search(r":options='(\[.*?\])'", a)
        ans = re.search(r'\banswer="(\d+)"', a)
        tpl = re.search(r'\btpl="([^"]*)"', a)
        expl = re.search(r':explains=\'(\[.*?\])\'', a)
        if kind == "Quiz":
            quiz_total += 1
        elif kind == "Predict":
            predict_total += 1
        else:
            fb_total += 1
            if tpl and not expl:
                no_explains.append((num, tpl.group(1)[:50]))
        if not q or not opts or not ans:
            continue
        try:
            arr = json.loads(opts.group(1))
        except Exception:
            continue
        i = int(ans.group(1))
        if not (0 <= i < len(arr)):
            continue
        text = q.group(1)
        chosen = str(arr[i])
        if len(set(map(str, arr))) != len(arr):
            dup.append((num, text[:50]))
        # 「哪项是错误/不正确」类：正确答案应是一条错误陈述
        if re.search(r"错误|不正确|不对|站不住|说法有误|哪一项.*不是", text):
            neg.append((num, text[:76], i, chosen[:96]))
        elif re.search(r"正确|哪项.*是|最符合", text):
            pos.append((num, text[:60], i, chosen[:70]))
        if re.search(r"一定|必须|绝不|永远不会|任何|全部|都不会", chosen):
            absol.append((num, "答案", chosen[:96]))
        for j, o in enumerate(arr):
            if j != i and re.search(r"一定|必须|绝不|永远不会", str(o)):
                absol.append((num, "干扰项%d" % j, str(o)[:80]))

print("\n题量：Quiz %d / Predict %d / FillBlank %d" % (quiz_total, predict_total, fb_total))
print("FillBlank 缺 :explains：%d 道 %s" % (len(no_explains), no_explains[:6]))
print("选项文本重复：%d 道 %s" % (len(dup), dup[:6]))

print("\n【问「哪项错误」的 Quiz 及其正确答案】（需人工确认答案确为错误陈述）共 %d 道" % len(neg))
for num, q, i, chosen in neg[:45]:
    print("  讲%03d 答%d %s" % (num, i, q))
    print("        → %s" % chosen)

print("\n【答案或干扰项含绝对化措辞】共 %d 处" % len(absol))
for num, kind, txt in absol[:30]:
    print("  讲%03d %-8s %s" % (num, kind, txt))
