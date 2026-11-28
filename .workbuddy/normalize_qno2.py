# -*- coding: utf-8 -*-
"""题号规则统一（第二版）：只有章末「随堂检测」里的题带编号，从 NN-1 起连续。

上一版按整篇出现顺序编号，导致正文里嵌入的即时互动题（共 91 道）占掉 -1，
79 讲的「随堂检测」首题变成 -2 甚至更后。本脚本改为按章节块判定：
- `## 随堂检测` 块内的 Quiz / Predict / FillBlank：NN-1、NN-2 … 连续编号；
- 其它章节里的同类组件：移除 no 属性，组件 v-if="no" 不渲染徽章。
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
    total_sec = 0
    changed = 0
    for lesson in SPEC["lessons"]:
        p = ROOT / lesson["file"]
        lines = p.read_text(encoding="utf-8").splitlines(keepends=True)
        num = lesson["num"]
        in_sec = False
        counter = 0
        out = []
        for line in lines:
            if line.startswith("## "):
                in_sec = "随堂检测" in line

            def repl(m: re.Match) -> str:
                nonlocal counter
                tag = m.group(0)
                if in_sec:
                    counter += 1
                    wanted = f'no="{num:03d}-{counter}"'
                    if NO.search(tag):
                        return NO.sub(wanted, tag, count=1)
                    return re.sub(r"\s*/?>$", " " + wanted + " />", tag, count=1)
                # 正文中嵌入的即时互动题：不带编号
                return re.sub(r'\s+no="[^"]*"', "", tag)

            out.append(TAG.sub(repl, line))
        total_sec += counter
        new = "".join(out)
        if new != "".join(lines):
            p.write_text(new, encoding="utf-8")
            changed += 1
    print("编号规则统一完成：改动 %d 篇 | 随堂检测内题号 %d 个（各讲均从 -1 起）" % (changed, total_sec))


if __name__ == "__main__":
    main()
