# -*- coding: utf-8 -*-
"""修正 FillBlank 答案数据：同义词分隔符 | → ~，并补齐空数与答案数不一致的题。

组件 okAt() 用 `want.split('~')` 判定可接受的写法；数组元素里的 `|` 只是普通字符，
会让「填了同义答案却判错」。另有一题 4 个空只给了 3 组答案。
幂等：可重复运行。
"""
import json
import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parent.parent
SPEC = json.loads((ROOT / ".workbuddy" / "course-spec.json").read_text(encoding="utf-8"))
TAG = re.compile(r"(<FillBlank\b[^>]*?:answers=')(\[.*?\])('[^>]*>)", re.S)


def main():
    fixed = 0
    for lesson in SPEC["lessons"]:
        p = ROOT / lesson["file"]
        s = p.read_text(encoding="utf-8")

        def repl(m: re.Match) -> str:
            nonlocal fixed
            try:
                arr = json.loads(m.group(2))
            except Exception:
                return m.group(0)
            arr = [str(a).replace("|", "~") for a in arr]
            # 第 116 讲把「可___不可___」两个空的答案误合并成一组
            if "少卖~多卖" in arr:
                i = arr.index("少卖~多卖")
                arr[i:i + 1] = ["少卖", "多卖"]
            out = json.dumps(arr, ensure_ascii=False, separators=(",", ":"))
            if out != m.group(2):
                fixed += 1
            return m.group(1) + out + m.group(3)

        new = TAG.sub(repl, s)
        if new != s:
            p.write_text(new, encoding="utf-8")
    print("FillBlank 答案修正：处理 %d 处" % fixed)


if __name__ == "__main__":
    main()
