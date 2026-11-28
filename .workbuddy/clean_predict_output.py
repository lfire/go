# -*- coding: utf-8 -*-
"""清理 Predict 里与正确选项文本完全重复的 output 属性。

Predict 的 output 语义是「运行输出」，有 42 处被误写成正确选项文本本身。
共用结果卡片已对这种重复做了展示层去重，这里把数据源也清干净。
注意：「1 2」与「1\\n2」这类仅换行格式不同的 output 是真实运行输出，保留。
幂等。
"""
import json
import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parent.parent
SPEC = json.loads((ROOT / ".workbuddy" / "course-spec.json").read_text(encoding="utf-8"))
TAG = re.compile(r"<Predict\b([^>]*)>")


def main():
    removed = 0
    kept_fmt = 0
    for lesson in SPEC["lessons"]:
        p = ROOT / lesson["file"]
        s = p.read_text(encoding="utf-8")

        def repl(m: re.Match) -> str:
            nonlocal removed, kept_fmt
            a = m.group(1)
            ans = re.search(r'\banswer="(\d+)"', a)
            opts = re.search(r":options='(\[.*?\])'", a)
            out = re.search(r'\boutput="([^"]*)"', a)
            if not (ans and opts and out):
                return m.group(0)
            try:
                arr = json.loads(opts.group(1))
            except Exception:
                return m.group(0)
            i = int(ans.group(1))
            if not (0 <= i < len(arr)):
                return m.group(0)
            pretty = out.group(1).replace("\\n", "\n").strip()
            if pretty != str(arr[i]).strip():
                if out.group(1).replace("\\n", " ").strip() == str(arr[i]).strip():
                    kept_fmt += 1  # 仅换行格式不同：真实运行输出
                return m.group(0)
            removed += 1
            return "<Predict" + re.sub(r'\s+output="[^"]*"', "", a, count=1) + ">"

        new = TAG.sub(repl, s)
        if new != s:
            p.write_text(new, encoding="utf-8")
    print("清理重复 output：%d 处；保留真实运行输出（换行格式不同）：%d 处" % (removed, kept_fmt))


if __name__ == "__main__":
    main()
