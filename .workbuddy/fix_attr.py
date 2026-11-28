# -*- coding: utf-8 -*-
"""修复 Markdown 组件属性里的非法转义。

问题：solution="...(\"fmt\"...)" 这类双引号属性中的 \\" 不是合法 HTML 转义，
Vue 编译器会在第一个引号处截断属性并报错。改为 &quot; 实体后，Vue 会解码回 "。

只处理 双引号包裹的属性（name="..."）；单引号包裹的 JSON 属性
（:panels='[{"code":"... \\"..."}]'）里的 \\" 是合法 JSON 转义，保持不动。
可重复运行。
"""
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
DOCS = ROOT / "docs"


def fix_line(line: str):
    if '\\"' not in line or "<" not in line:
        return line, 0
    out = []
    i = 0
    n = 0
    while i < len(line):
        if line[i:i + 2] == '="':
            out.append('="')
            i += 2
            while i < len(line):
                if line[i] == "\\" and i + 1 < len(line) and line[i + 1] == '"':
                    out.append("&quot;")
                    n += 1
                    i += 2
                elif line[i] == '"':
                    out.append('"')
                    i += 1
                    break
                else:
                    out.append(line[i])
                    i += 1
        else:
            out.append(line[i])
            i += 1
    return "".join(out), n


def main():
    changed, total = 0, 0
    for p in sorted(DOCS.rglob("*.md")):
        if ".vitepress" in str(p):
            continue
        s = p.read_text(encoding="utf-8")
        lines = s.splitlines(keepends=True)
        count = 0
        new = []
        for l in lines:
            f, c = fix_line(l)
            new.append(f)
            count += c
        if count:
            p.write_text("".join(new), encoding="utf-8")
            changed += 1
            total += count
            print("fixed %-48s %d 处" % (str(p.relative_to(ROOT)), count))
    print("共修复 %d 个文件、%d 处非法转义" % (changed, total))


if __name__ == "__main__":
    main()
