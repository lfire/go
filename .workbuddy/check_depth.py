# -*- coding: utf-8 -*-
"""讲解补强验收：只增不删检查 + 每篇新增讲解量统计。

基线为 .workbuddy/pre-depth/（补强前、已插入示例工程链接的状态）。
"""
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
BASE = ROOT / ".workbuddy" / "pre-depth"
SPEC = json.loads((ROOT / ".workbuddy" / "course-spec.json").read_text(encoding="utf-8"))


def cn(s: str) -> int:
    return len(re.findall(r"[\u4e00-\u9fff]", re.sub(r"```.*?```", "", s, flags=re.S)))


def stats(s: str):
    return {
        "cn": cn(s),
        "go": len(re.findall(r"```go\s", s)),
        "tables": len(re.findall(r"^\|\s*---", s, re.M)),
        "cmds": len(re.findall(r"```(?:bash|sh|shell|text)\s", s)),
        "h3": len(re.findall(r"^###\s", s, re.M)),
        "callout": s.count("配套示例工程"),
    }


ALLOWED_FILE = ROOT / ".workbuddy" / "audit_allowed_edits.txt"


def allowed_edits() -> set:
    """全站审查中有意修正的旧行，不算内容删除。"""
    if not ALLOWED_FILE.exists():
        return set()
    return {x.strip() for x in ALLOWED_FILE.read_text(encoding="utf-8").splitlines()
            if x.strip() and not x.strip().startswith("#")}


def main():
    allowed = allowed_edits()
    lost_total = 0
    rows = []
    for l in SPEC["lessons"]:
        p = ROOT / l["file"]
        b = BASE / p.relative_to(ROOT / "docs")
        cur, old = p.read_text(encoding="utf-8"), b.read_text(encoding="utf-8")
        a, o = stats(cur), stats(old)
        old_lines = [x.strip() for x in old.splitlines() if len(x.strip()) > 24]
        # 题号调整与填空题答案修正（同义词分隔符 |→~、补齐空位）都属元数据变化
        def norm(t: str) -> str:
            t = re.sub(r'\s*\bno="[^"]*"', '', t)
            t = re.sub(r":answers='\[.*?\]'", ":answers='A'", t)
            # explains 是本轮新增属性：整段移除，才能与没有它的旧行对齐
            t = re.sub(r"\s*:explains='\[.*?\]'", '', t)
            # 讲次编号补齐 3 位（第 01 讲 → 第 001 讲、第 94–101 讲 → 第 094–101 讲）
            t = re.sub(r"第\s*\d{1,3}\s*[–-]\s*\d{1,3}\s*讲", "第 N–M 讲", t)
            t = re.sub(r"第\s*\d{1,3}\s*讲", "第 N 讲", t)
            # 下一讲 / 结课链接是导航元数据，本轮审查修正过 9 处
            t = re.sub(r"\[(?:下一讲|结课)：[^\]]*\]\([^)]*\)", "[NEXT]", t)
            # L10 实战编号统一（补 01–16 / 09–12→13–16）是标题元数据变化
            t = re.sub(r"实战 \d{2} · ", "", t)
            # 清理 Predict 里与答案重复的 output（组件属性元数据）
            t = re.sub(r'\s*output="[^"]*"', "", t)
            # prereq 显示文本统一为「第 NNN 讲 · 完整标题」属元数据变化
            return re.sub(r'\bprereq="[^"]*"', 'prereq="P"', t)
        new_lines = set(norm(x.strip()) for x in cur.splitlines())
        # 写手误留在正文里的内部自述（已清理），不算教学内容删除
        noise = re.compile(r"嗯，|让我修正|我会在写入时|实际上我|dummy|让我在最终内容里")
        lost = [x for x in old_lines
                if norm(x) not in new_lines and x not in allowed and not noise.search(x)]
        lost_total += len(lost)
        rows.append((l["num"], l["stage"], p.name,
                     a["cn"] - o["cn"], a["go"] - o["go"], a["tables"] - o["tables"],
                     a["cmds"] - o["cmds"], a["h3"] - o["h3"],
                     a["callout"], len(lost)))
    print("=" * 84)
    print("讲解补强验收（正文中文字数，不含代码块）")
    print("=" * 84)
    print("讲次  阶段  文件                                  新增字  Go  表  命令  三级  链接  丢失行")
    for r in rows:
        print("%3d  %-4s %-36s %+6d %+3d %+3d %+4d %+4d   %d    %d" % r)
    grew = sum(1 for r in rows if r[3] > 0)
    print()
    print("有新增讲解的讲次: %d / %d" % (grew, len(rows)))
    print("新增总字数: %+d | 新增 Go 块: %+d | 新增表格: %+d | 新增命令块: %+d" % (
        sum(r[3] for r in rows), sum(r[4] for r in rows),
        sum(r[5] for r in rows), sum(r[6] for r in rows)))
    print("原有长行丢失: %d（应为 0）" % lost_total)
    no_link = [r[0] for r in rows if r[8] != 1]
    print("示例工程 Callout 缺失/重复:", no_link if no_link else "无")
    return 1 if lost_total or no_link else 0


if __name__ == "__main__":
    sys.exit(main())
