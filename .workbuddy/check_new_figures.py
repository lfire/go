# -*- coding: utf-8 -*-
"""校验新增的架构蓝图 / 时序图属性语义（JSON 合法、参与方与消息对应、detail 有内容）。"""
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
DOCS = ROOT / "docs"
ATTR = lambda name: re.compile(r":" + name + r"='([^']*)'")


def grab(attrs: str, name: str):
    m = ATTR(name).search(attrs)
    if not m:
        return None, "缺 :%s" % name
    try:
        return json.loads(m.group(1)), None
    except Exception as e:
        return None, ":%s 不是合法 JSON（%s）" % (name, str(e)[:50])


def main():
    errs = []
    n_arch = n_seq = 0
    for p in sorted(DOCS.rglob("*.md")):
        if ".vitepress" in str(p):
            continue
        for lineno, line in enumerate(p.read_text(encoding="utf-8").splitlines(), 1):
            for m in re.finditer(r"<ArchBlueprint\b([^>]*)>", line):
                n_arch += 1
                layers, e = grab(m.group(1), "layers")
                if e:
                    errs.append((p, lineno, "ArchBlueprint " + e)); continue
                if not isinstance(layers, list) or len(layers) < 3:
                    errs.append((p, lineno, "ArchBlueprint 层数 < 3")); continue
                for i, layer in enumerate(layers):
                    if not isinstance(layer, dict) or not layer.get("name"):
                        errs.append((p, lineno, "第 %d 层缺 name" % (i + 1))); continue
                    items = layer.get("items") or []
                    if not isinstance(items, list) or len(items) < 2:
                        errs.append((p, lineno, "层「%s」模块 < 2" % layer.get("name")))
                    for it in items if isinstance(items, list) else []:
                        detail = (it or {}).get("detail", "")
                        if len(str(detail)) < 20:
                            errs.append((p, lineno, "模块「%s」detail 过短" % (it or {}).get("label", "?")))
            for m in re.finditer(r"<SequenceDiagram\b([^>]*)>", line):
                n_seq += 1
                actors, e = grab(m.group(1), "actors")
                if e:
                    errs.append((p, lineno, "SequenceDiagram " + e)); continue
                steps, e = grab(m.group(1), "steps")
                if e:
                    errs.append((p, lineno, "SequenceDiagram " + e)); continue
                if not isinstance(actors, list) or not (3 <= len(actors) <= 6):
                    errs.append((p, lineno, "参与方数量应为 3~6")); continue
                if not isinstance(steps, list) or len(steps) < 6:
                    errs.append((p, lineno, "消息数 < 6")); continue
                for i, st in enumerate(steps, 1):
                    if not isinstance(st, dict):
                        errs.append((p, lineno, "第 %d 条消息格式错" % i)); continue
                    for key in ("from", "to", "label"):
                        if not st.get(key):
                            errs.append((p, lineno, "第 %d 条消息缺 %s" % (i, key)))
                    if st.get("from") and st["from"] not in actors:
                        errs.append((p, lineno, "第 %d 条 from 不在 actors 里: %s" % (i, st["from"])))
                    if st.get("to") and st["to"] not in actors:
                        errs.append((p, lineno, "第 %d 条 to 不在 actors 里: %s" % (i, st["to"])))
                    if len(str(st.get("label", ""))) > 16:
                        errs.append((p, lineno, "第 %d 条 label 过长" % i))

    print("=" * 62)
    print("ArchBlueprint: %d | SequenceDiagram: %d | 问题: %d" % (n_arch, n_seq, len(errs)))
    print("=" * 62)
    for p, ln, msg in errs[:50]:
        print("  - %s:%d %s" % (p.relative_to(ROOT), ln, msg))
    if len(errs) > 50:
        print("  ... 还有", len(errs) - 50)
    return 1 if errs else 0


if __name__ == "__main__":
    sys.exit(main())
