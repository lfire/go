# -*- coding: utf-8 -*-
"""组件标签属性级转义修复（可重复运行）。

问题：solution="...New("d")..." / chan <- ch / a > b 这类写在引号属性里的
Go 代码，会让 Vue 把属性提前截断。这里按属性边界消歧，把「不是属性结束符」
的引号、<、> 转成 HTML 实体；Vue 解码后组件拿到的仍是原始代码。

只处理以 <大写字母 开头的组件标签行，不动正文、代码块与单引号 JSON 属性里的合法转义。
"""
import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parent.parent
DOCS = ROOT / "docs"
ATTR_END = re.compile(r"^\s*(?:/?>|[\w:.\-@]+\s*=|[A-Za-z:][\w:.\-]*\s|$)")


def fix_line(line: str):
    if not re.match(r"^\s*<[A-Z]", line):
        return line, 0
    out = []
    i = 0
    n = 0
    while i < len(line):
        c = line[i]
        if c in ('"', "'"):
            q = c
            entity = "&quot;" if q == '"' else "&#39;"
            out.append(q)
            i += 1
            while i < len(line):
                c2 = line[i]
                if c2 == "\\" and i + 1 < len(line) and line[i + 1] == q:
                    out.append(entity)
                    n += 1
                    i += 2
                elif c2 == q:
                    if ATTR_END.match(line[i + 1:]):
                        out.append(q)
                        i += 1
                        break
                    out.append(entity)
                    n += 1
                    i += 1
                elif c2 == "<":
                    out.append("&lt;")
                    n += 1
                    i += 1
                elif c2 == ">":
                    out.append("&gt;")
                    n += 1
                    i += 1
                else:
                    out.append(c2)
                    i += 1
        else:
            out.append(c)
            i += 1
    return "".join(out), n


def main():
    changed, total = 0, 0
    for p in sorted(DOCS.rglob("*.md")):
        if ".vitepress" in str(p):
            continue
        lines = p.read_text(encoding="utf-8").splitlines(keepends=True)
        new, count = [], 0
        for l in lines:
            f, c = fix_line(l)
            new.append(f)
            count += c
        if count:
            p.write_text("".join(new), encoding="utf-8")
            changed += 1
            total += count
            print("fixed %-48s %d 处" % (str(p.relative_to(ROOT)), count))
    print("共修复 %d 个文件、%d 处属性转义" % (changed, total))


if __name__ == "__main__":
    main()
