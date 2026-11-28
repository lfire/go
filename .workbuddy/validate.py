# -*- coding: utf-8 -*-
"""教程全量体检：文件齐备性、正文质量、组件 type、站内死链、导航一致性。"""
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
DOCS = ROOT / "docs"
SPEC = json.loads((ROOT / ".workbuddy" / "course-spec.json").read_text(encoding="utf-8"))

COMPONENTS = [
    "StageHeader", "CheckList", "ConceptDiagram", "Callout", "Term", "Compare",
    "CodeTabs", "Quiz", "Predict", "FillBlank", "Exercise", "StepBox", "StepLab",
    "OwnershipLab", "FlowTimeline", "OutputBox", "LineByLine", "KnowledgeCard",
    "PathMap", "ScenarioMatrix", "ProgressTracker",
]
BAD_WORDS = ["待编写", "占位内容", "TODO", "待补充", "此处省略", "（略）", "内容建设中"]
DIAGRAM_TYPES = set(SPEC["diagram_types"])


def md_files():
    return sorted([p for p in DOCS.rglob("*.md") if ".vitepress" not in str(p)])


def check_lesson(l):
    p = ROOT / l["file"]
    errs = []
    if not p.exists():
        return ["文件缺失"]
    s = p.read_text(encoding="utf-8")
    body = re.sub(r"```.*?```", "", s, flags=re.S)
    cn = len(re.findall(r"[\u4e00-\u9fff]", body))
    if cn < 750:
        errs.append("中文正文偏少(%d 字)" % cn)
    if not s.startswith("---"):
        errs.append("缺少 frontmatter")
    go_blocks = len(re.findall(r"```go\s", s))
    if go_blocks < 3:
        errs.append("Go 代码块不足(%d)" % go_blocks)
    comps = set(re.findall(r"<([A-Z][A-Za-z]+)\b", s)) & set(COMPONENTS)
    if len(comps) < 3:
        errs.append("交互组件种类不足(%d: %s)" % (len(comps), ",".join(sorted(comps))))
    types = re.findall(r'<ConceptDiagram[^>]*\btype="([^"]+)"', s)
    for t in types:
        if t not in DIAGRAM_TYPES:
            errs.append("未知图示 type: " + t)
    if "| ---" not in s:
        errs.append("没有表格")
    for w in BAD_WORDS:
        if w in s:
            errs.append("出现禁用词: " + w)
            break
    if "KnowledgeCard" not in s:
        errs.append("缺少速记卡")
    return errs


def internal_links():
    """收集所有站内绝对链接，检查目标 md 是否存在。"""
    targets = set()
    for p in md_files():
        rel = "/" + str(p.relative_to(DOCS)).replace(".md", "").replace("/index", "/")
        targets.add(rel)
        targets.add(rel.rstrip("/") + "/")
    broken = {}
    for p in md_files():
        s = p.read_text(encoding="utf-8")
        for link in re.findall(r"\]\((/[^)#\s]+)", s):
            link = link.split("#")[0].rstrip("/")
            if not link:
                continue
            if link.startswith("/go/"):
                continue
            ok = (link in targets or link + "/" in targets or
                  (DOCS / (link.lstrip("/") + ".md")).exists() or
                  (DOCS / link.lstrip("/") / "index.md").exists())
            if not ok:
                broken.setdefault(str(p.relative_to(ROOT)), []).append(link)
    return broken


def main():
    lessons = SPEC["lessons"]
    problems = {}
    for l in lessons:
        e = check_lesson(l)
        if e:
            problems[l["file"]] = e
    missing = [l["file"] for l in lessons if not (ROOT / l["file"]).exists()]
    broken = internal_links()

    print("=" * 62)
    print("讲次总数: %d | 已生成: %d | 缺失: %d"
          % (len(lessons), len(lessons) - len(missing), len(missing)))
    print("Markdown 页面总数: %d" % len(md_files()))
    print("质量待精修文件: %d" % len(problems))
    print("存在站内死链的文件: %d" % len(broken))
    print("=" * 62)
    if missing:
        print("\n[缺失文件]")
        for f in missing[:40]:
            print("  -", f)
        if len(missing) > 40:
            print("  ... 还有", len(missing) - 40)
    if problems:
        print("\n[质量待精修]")
        for f, errs in list(problems.items())[:60]:
            print("  -", f, "→", "; ".join(errs))
        if len(problems) > 60:
            print("  ... 还有", len(problems) - 60)
    if broken:
        print("\n[站内死链]")
        for f, links in list(broken.items())[:30]:
            print("  -", f, "→", ", ".join(sorted(set(links))[:6]))
    # 组件 type 覆盖统计
    used = {}
    for p in md_files():
        s = p.read_text(encoding="utf-8")
        for t in re.findall(r'<ConceptDiagram[^>]*\btype="([^"]+)"', s):
            used[t] = used.get(t, 0) + 1
    print("\n[概念图使用] 不同 type: %d / %d" % (len(used), len(DIAGRAM_TYPES)))
    print("  未使用的 type:", sorted(DIAGRAM_TYPES - set(used))[:20])
    if missing or problems or broken:
        sys.exit(1)
    print("\n✅ 全部检查通过")


if __name__ == "__main__":
    main()
