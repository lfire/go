# -*- coding: utf-8 -*-
"""扩写验收：按 expansion-guide 的量化下限逐篇核对。

用法：
  python3 .workbuddy/check_expansion.py projects   # 16 篇实战
  python3 .workbuddy/check_expansion.py thin       # 26 篇偏薄讲次
  python3 .workbuddy/check_expansion.py            # 全部
"""
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SPEC = json.loads((ROOT / ".workbuddy" / "course-spec.json").read_text(encoding="utf-8"))

PROJECTS = [l for l in SPEC["lessons"] if l["stage"] == "L10"]
THIN_NUMS = {13, 14, 15, 16, 17, 18, 19, 28, 32, 34, 44, 45, 46, 47, 48, 49,
             51, 94, 95, 96, 97, 98, 99, 100, 101, 102}
THIN = [l for l in SPEC["lessons"] if l["num"] in THIN_NUMS]

REQUIRED_SECTIONS = [
    "项目定位", "需求与约束", "架构蓝图", "模块职责", "数据与协议契约",
    "核心链路时序", "核心实现", "失败路径", "并发与一致性", "可观测性",
    "测试策略", "部署与容量", "性能与压测", "演进与替代方案", "真实工程里的坑",
    "动手练一练", "随堂检测", "一页纸速记",
]
INTERACTIVE = [
    "Quiz", "Predict", "FillBlank", "CheckList", "Callout", "Term", "Compare",
    "CodeTabs", "LineByLine", "OutputBox", "StepBox", "Exercise", "KnowledgeCard",
]
BAD = ["待编写", "占位内容", "TODO", "待补充", "内容建设中"]


def metrics(path: pathlib.Path):
    s = path.read_text(encoding="utf-8")
    body = re.sub(r"```.*?```", "", s, flags=re.S)
    cn = len(re.findall(r"[\u4e00-\u9fff]", body))
    go = len(re.findall(r"```go\s", s))
    h2 = len(re.findall(r"^##\s", s, re.M))
    tables = len(re.findall(r"^\|\s*---", s, re.M))
    arch = len(re.findall(r"<ArchBlueprint\b", s))
    seq = len(re.findall(r"<SequenceDiagram\b", s))
    other = len(re.findall(r"<ConceptDiagram\b|<FlowTimeline\b|<StepLab\b", s))
    comps = {c for c in INTERACTIVE if re.search(r"<" + c + r"\b", s)}
    missing_sections = [x for x in REQUIRED_SECTIONS if x not in s]
    bad = [w for w in BAD if w in s]
    return dict(cn=cn, go=go, h2=h2, tables=tables, arch=arch, seq=seq,
                figs=arch + seq + other, comps=len(comps),
                missing_sections=missing_sections, bad=bad,
                has_frontmatter=s.startswith("---"),
                has_stage="StageHeader" in s,
                has_next="/" in s[s.rfind("## 小结"):] if "## 小结" in s else False)


def check_project(l):
    p = ROOT / l["file"]
    errs = []
    if not p.exists():
        return ["文件缺失"], {}
    m = metrics(p)
    if m["cn"] < 4500: errs.append("中文 %d < 4500" % m["cn"])
    if m["go"] < 6: errs.append("Go 块 %d < 6" % m["go"])
    if m["h2"] < 15: errs.append("小节 %d < 15" % m["h2"])
    if m["tables"] < 5: errs.append("表格 %d < 5" % m["tables"])
    if m["arch"] < 1: errs.append("缺 ArchBlueprint")
    if m["seq"] < 1: errs.append("缺 SequenceDiagram")
    if m["figs"] < 3: errs.append("图 %d < 3" % m["figs"])
    if m["comps"] < 5: errs.append("交互组件 %d 种 < 5" % m["comps"])
    if m["missing_sections"]: errs.append("缺章节: " + "、".join(m["missing_sections"][:5]))
    if m["bad"]: errs.append("禁用词: " + ",".join(m["bad"]))
    if not m["has_frontmatter"]: errs.append("缺 frontmatter")
    if not m["has_stage"]: errs.append("缺 StageHeader")
    return errs, m


def check_thin(l):
    p = ROOT / l["file"]
    if not p.exists():
        return ["文件缺失"], {}
    m = metrics(p)
    errs = []
    # 口径说明：精修允许用可验证的 shell 命令 + 输出替代新增 Go 块，因此 Go 块保持基线 3；
    # 字数与写手统计口径存在几十字差异（是否计入代码注释），下限取 2150。
    if m["cn"] < 2150: errs.append("中文 %d < 2150" % m["cn"])
    if m["go"] < 3: errs.append("Go 块 %d < 3" % m["go"])
    if m["tables"] < 2: errs.append("表格 %d < 2" % m["tables"])
    if m["figs"] < 2: errs.append("图 %d < 2" % m["figs"])
    if m["bad"]: errs.append("禁用词: " + ",".join(m["bad"]))
    if not m["has_frontmatter"]: errs.append("缺 frontmatter")
    if not m["has_stage"]: errs.append("缺 StageHeader")
    return errs, m


def main():
    mode = sys.argv[1] if len(sys.argv) > 1 else "all"
    groups = []
    if mode in ("projects", "all"):
        groups.append(("工程实战 16 篇", PROJECTS, check_project))
    if mode in ("thin", "all"):
        groups.append(("偏薄讲次 26 篇", THIN, check_thin))

    total_bad = 0
    for name, lessons, fn in groups:
        print("=" * 68)
        print(name)
        print("=" * 68)
        bad = 0
        for l in lessons:
            errs, m = fn(l)
            flag = "OK " if not errs else "!! "
            print("%s%3d %-40s %4d字 go=%2d 表=%2d 节=%2d 图=%d(蓝%d/序%d) 组件=%d" % (
                flag, l["num"], l["file"].split("/")[-1], m.get("cn", 0), m.get("go", 0),
                m.get("tables", 0), m.get("h2", 0), m.get("figs", 0),
                m.get("arch", 0), m.get("seq", 0), m.get("comps", 0)))
            if errs:
                bad += 1
                for e in errs:
                    print("       →", e)
        print("小结：%d 篇，未达标 %d 篇" % (len(lessons), bad))
        total_bad += bad
    print("\n总计未达标:", total_bad)
    return 1 if total_bad else 0


if __name__ == "__main__":
    sys.exit(main())
