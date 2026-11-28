# -*- coding: utf-8 -*-
"""验收填空题逐空解析：:explains 存在、JSON 合法、长度与 ___ 个数一致、每项非空。"""
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SPEC = json.loads((ROOT / ".workbuddy" / "course-spec.json").read_text(encoding="utf-8"))
TAG = re.compile(r"<FillBlank\b([^>]*)>")


def main():
    total = ok = 0
    problems = []
    for lesson in SPEC["lessons"]:
        p = ROOT / lesson["file"]
        s = p.read_text(encoding="utf-8")
        for m in TAG.finditer(s):
            a = m.group(1)
            total += 1
            line = s.count("\n", 0, m.start()) + 1
            tpl = re.search(r'\btpl="([^"]*)"', a)
            blanks = tpl.group(1).count("___") if tpl else -1
            ex = re.search(r":explains='(\[.*?\])'", a)
            if not ex:
                problems.append((lesson["num"], p.name, line, "缺 :explains"))
                continue
            try:
                arr = json.loads(ex.group(1))
            except Exception as e:
                problems.append((lesson["num"], p.name, line, "JSON 解析失败: %s" % str(e)[:60]))
                continue
            if not isinstance(arr, list):
                problems.append((lesson["num"], p.name, line, "不是数组"))
            elif len(arr) != blanks:
                problems.append((lesson["num"], p.name, line, "长度 %d != 空数 %d" % (len(arr), blanks)))
            elif any(not str(x).strip() for x in arr):
                problems.append((lesson["num"], p.name, line, "有空解析"))
            else:
                ok += 1
    print("=" * 64)
    print("填空题逐空解析：%d / %d 道达标" % (ok, total))
    print("=" * 64)
    for n, f, line, msg in problems[:30]:
        print("  %3d %-32s :%d  %s" % (n, f, line, msg))
    if len(problems) > 30:
        print("  ... 还有 %d 条" % (len(problems) - 30))
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
