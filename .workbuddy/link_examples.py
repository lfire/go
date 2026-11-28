# -*- coding: utf-8 -*-
"""在 118 讲「动手练一练」前插入配套示例工程的 GitHub 链接（幂等）。

只新增提示，不改动章节内任何代码与讲解。
"""
import json
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
MAP = json.loads((ROOT / ".workbuddy" / "examples-map.json").read_text(encoding="utf-8"))
MARK = "配套示例工程"
ANCHOR = "## 动手练一练"


def block(m):
    return (
        '<Callout type="idea" title="配套示例工程">\n\n'
        f'本讲的全部示例代码已整理为可运行工程：'
        f'[`examples/{m["stage"]}/{m["dir"]}`]({m["url"]})。'
        f'clone 仓库后进入 `examples/{m["stage"]}`，按该目录 `README.md` 里的命令 '
        '`go run` / `go test` 即可逐段验证。章节内的代码与讲解仍按教学需要完整保留，'
        '这里提供的是工程化、可直接运行的版本。\n\n'
        '</Callout>\n\n'
    )


def main():
    added = skipped = 0
    for m in MAP:
        p = ROOT / m["file"]
        s = p.read_text(encoding="utf-8")
        if MARK in s:
            skipped += 1
            continue
        if ANCHOR not in s:
            p.write_text(s.rstrip() + "\n\n" + block(m), encoding="utf-8")
        else:
            s = s.replace(ANCHOR, block(m) + ANCHOR, 1)
            p.write_text(s, encoding="utf-8")
        added += 1
    print("插入示例工程链接: %d 篇 | 已有跳过: %d 篇" % (added, skipped))


if __name__ == "__main__":
    main()
