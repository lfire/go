# -*- coding: utf-8 -*-
"""全站代码静态审查：占位符 / 空块 / 组件答案索引 / 输出冗余 / examples 同步。

只读诊断，输出分类问题清单。与 check_go.py（gofmt 语法）、check_examples.py
（go build + test 编译）互补，专查它们覆盖不到的静态问题。
"""
import json
import pathlib
import re
import sys
from collections import Counter, defaultdict

ROOT = pathlib.Path(__file__).resolve().parent.parent
DOCS = ROOT / "docs"
SPEC = json.loads((ROOT / ".workbuddy" / "course-spec.json").read_text(encoding="utf-8"))
BY = {l["num"]: l for l in SPEC["lessons"]}

problems = defaultdict(list)
BLOCK = re.compile(r"```(\w+)\s*\n(.*?)```", re.S)
PLACEHOLDER = re.compile(r"\bTODO\b|\bFIXME\b|待实现|待补充|your code here|省略具体实现|coming soon|代码占位")


def add(cat, num, msg):
    problems[cat].append((num, msg))


stats = Counter()
for p in DOCS.rglob("*.md"):
    rel = str(p.relative_to(ROOT))
    if "/dist/" in rel or "/cache/" in rel or ".vitepress" in rel:
        continue
    s = p.read_text(encoding="utf-8")
    num = next((l["num"] for l in SPEC["lessons"] if l["file"] == rel), 0)
    for m in BLOCK.finditer(s):
        lang, code = m.group(1), m.group(2)
        line = s[:m.start()].count("\n") + 1
        stats[lang] += 1
        if not code.strip():
            add("空块", num, f"{p.name}:{line} 空 {lang} 代码块")
        if PLACEHOLDER.search(code):
            hit = PLACEHOLDER.search(code).group(0)
            add("占位", num, f"{p.name}:{line} 含「{hit}」")
        if lang == "json":
            try:
                json.loads(code)
            except Exception:
                # 也允许 JSON Lines（NDJSON：每行一个独立 JSON 对象）
                try:
                    for row in (x for x in code.splitlines() if x.strip()):
                        json.loads(row)
                except Exception:
                    add("JSON", num, f"{p.name}:{line} JSON / JSONL 片段均无法解析")

    # Predict：答案索引 / 选项 / output 与正确选项重复
    for m in re.finditer(r"<Predict\b([^>]*)>", s):
        a = m.group(1)
        line = s[:m.start()].count("\n") + 1
        ans = re.search(r'\banswer="(\d+)"', a)
        opts = re.search(r":options='(\[.*?\])'", a)
        out = re.search(r'\boutput="([^"]*)"', a)
        if not (ans and opts):
            add("Predict", num, f"{p.name}:{line} 缺 answer/options")
            continue
        try:
            arr = json.loads(opts.group(1))
        except Exception:
            add("Predict", num, f"{p.name}:{line} options JSON 非法")
            continue
        i = int(ans.group(1))
        if not (0 <= i < len(arr)):
            add("Predict", num, f"{p.name}:{line} answer 索引 {i} 越界（{len(arr)} 个选项）")
        elif out and out.group(1).replace("\\n", "\n").strip() == str(arr[i]).strip():
            # 只有「换行格式不同」的 output 是真实运行输出，组件会保留展示，不算冗余
            add("Predict", num, f"{p.name}:{line} output 与正确选项文本重复（数据冗余）")

    # Exercise：solution 非空
    for m in re.finditer(r"<Exercise\b([^>]*)>", s):
        a = m.group(1)
        line = s[:m.start()].count("\n") + 1
        sol = re.search(r'\bsolution="([^"]*)"', a)
        if sol and len(sol.group(1).strip()) < 20:
            add("Exercise", num, f"{p.name}:{line} solution 过短或为空")

# examples 同步：md 是否比生成时间新
gen = (ROOT / "examples" / "README.md").stat().st_mtime
stale = [p for p in DOCS.rglob("*.md")
         if ".vitepress" not in str(p) and p.stat().st_mtime > gen]
if stale:
    add("同步", 0, "examples 生成后有 %d 个 md 改动，需重跑 gen_examples.py" % len(stale))

print("=" * 72)
print("全站代码静态审查")
print("=" * 72)
print("代码块语言分布:", dict(stats), "| 合计", sum(stats.values()))
total = 0
for cat in ("占位", "空块", "Predict", "Exercise", "JSON", "同步"):
    items = problems[cat]
    total += len(items)
    print(f"\n【{cat}】{len(items)} 条")
    for num, msg in items[:15]:
        print(f"  讲{num:03d}  {msg}")
    if len(items) > 15:
        print(f"  ... 还有 {len(items) - 15} 条")
print("\n合计问题:", total)
sys.exit(1 if total else 0)
