# -*- coding: utf-8 -*-
"""把 118 讲里 Quiz / Predict / FillBlank 的 no 统一成「讲次-出现序号」。

原先 378 处是 NN-M，另有 6 处是 103-f1 / 115-fb / 117-F1 之类，
且部分填空题排在最前却带字母后缀，视觉上不连续。本脚本按每讲内
三类组件的**出现顺序**重编号，保证从 1 开始连续、格式一致。
幂等：可重复运行。
"""
import json
import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parent.parent
SPEC = json.loads((ROOT / ".workbuddy" / "course-spec.json").read_text(encoding="utf-8"))
TAG = re.compile(r"<(Quiz|Predict|FillBlank)\b[^>]*>")
NO = re.compile(r'\bno="[^"]*"')


def main():
    changed_files = changed_tags = 0
    for lesson in SPEC["lessons"]:
        p = ROOT / lesson["file"]
        s = p.read_text(encoding="utf-8")
        num = lesson["num"]
        counter = {"i": 0}

        def repl(m: re.Match) -> str:
            tag = m.group(0)
            counter["i"] += 1
            wanted = f'no="{num}-{counter["i"]}"'
            if NO.search(tag):
                return NO.sub(wanted, tag, count=1)
            # 极端兜底：没写 no 时补上（自闭合标签）
            return re.sub(r"\s*/?>$", " " + wanted + " />", tag, count=1)

        out = TAG.sub(repl, s)
        if out != s:
            p.write_text(out, encoding="utf-8")
            changed_files += 1
            changed_tags += counter["i"]
    print("题号规范化完成：改动 %d 篇、共 %d 个随堂检测编号" % (changed_files, changed_tags))


if __name__ == "__main__":
    main()
