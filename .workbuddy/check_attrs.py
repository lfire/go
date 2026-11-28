# -*- coding: utf-8 -*-
"""扫描所有 Markdown 里组件的 JSON 属性，找出 Vue 会解析失败的写法。"""
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
DOCS = ROOT / "docs"
# :xxx='[...]'  /  :xxx='{...}'  （单引号包裹，内部为 JSON）
ATTR = re.compile(r":([\w-]+)='([^']*)'")


def main():
    bad = []
    total = 0
    for p in sorted(DOCS.rglob("*.md")):
        if ".vitepress" in str(p):
            continue
        for lineno, line in enumerate(p.read_text(encoding="utf-8").splitlines(), 1):
            if not line.lstrip().startswith("<") or "='" not in line:
                continue
            for m in ATTR.finditer(line):
                name, raw = m.group(1), m.group(2)
                if not raw.lstrip().startswith(("[", "{")):
                    continue
                total += 1
                try:
                    json.loads(raw)
                except Exception as e:
                    bad.append((str(p.relative_to(ROOT)), lineno, name, str(e)[:70], raw[:120]))
    print("=" * 62)
    print("JSON 组件属性: %d | 解析失败: %d" % (total, len(bad)))
    print("=" * 62)
    for f, ln, name, err, raw in bad[:60]:
        print("  - %s:%d [:%s] %s" % (f, ln, name, err))
        print("      %s..." % raw)
    if len(bad) > 60:
        print("  ... 还有", len(bad) - 60)
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
