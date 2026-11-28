# -*- coding: utf-8 -*-
"""第二版推导补强验收：对比 pre-depth2，只看 L3/L5 的推导密度增量。"""
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
# 可传入基线目录名：check_depth2.py pre-depth3
BASE = ROOT / ".workbuddy" / (sys.argv[1] if len(sys.argv) > 1 else "pre-depth2")
SPEC = json.loads((ROOT / ".workbuddy" / "course-spec.json").read_text(encoding="utf-8"))

NOISE = re.compile(r"嗯，|让我修正|我会在写入时|实际上我|dummy|让我在最终内容里")
SRC = re.compile(r"runtime/|cmd/compile/|cmd/cover|cmd/go/|go_mem\.html|sync/|go/ast|go/types|RFC\s?\d|语言规范|链接器|插桩|AST|采样信号")


def cn(s: str) -> int:
    return len(re.findall(r"[\u4e00-\u9fff]", re.sub(r"```.*?```", "", s, flags=re.S)))


def m(s: str):
    return {
        "cn": cn(s),
        "h3": len(re.findall(r"^###\s", s, re.M)),
        "exp": len(re.findall(r"```(?:bash|sh|shell|text)\s", s)),
        "go": len(re.findall(r"```go\s", s)),
        "tables": len(re.findall(r"^\|\s*---", s, re.M)),
        "src": len(SRC.findall(s)),
        "link": s.count("配套示例工程"),
    }


ALLOWED_FILE = ROOT / ".workbuddy" / "audit_allowed_edits.txt"


def allowed_edits() -> set:
    if not ALLOWED_FILE.exists():
        return set()
    return {x.strip() for x in ALLOWED_FILE.read_text(encoding="utf-8").splitlines()
            if x.strip() and not x.strip().startswith("#")}


def main():
    allowed = allowed_edits()
    print("=" * 92)
    print("第二版推导补强验收（L3 / L5）")
    print("=" * 92)
    print("讲次 阶段 文件                              新增字  ###  实验  Go  表  机制引用  链接  丢失行")
    tot = dict(cn=0, h3=0, exp=0, go=0, tables=0, src=0)
    lost_all = 0
    bad_link = []
    for l in SPEC["lessons"]:
        if l["stage"] not in ("L3", "L5"):
            continue
        p = ROOT / l["file"]
        b = BASE / p.relative_to(ROOT / "docs")
        cur, old = p.read_text(encoding="utf-8"), b.read_text(encoding="utf-8")
        a, o = m(cur), m(old)
        old_lines = [x.strip() for x in old.splitlines() if len(x.strip()) > 24]
        # 题号调整与填空题答案修正都属元数据变化，不算内容删除
        def norm(t: str) -> str:
            t = re.sub(r'\s*\bno="[^"]*"', '', t)
            t = re.sub(r":answers='\[.*?\]'", ":answers='A'", t)
            # explains 是本轮新增属性：整段移除，才能与没有它的旧行对齐
            t = re.sub(r"\s*:explains='\[.*?\]'", '', t)
            # 讲次编号补齐 3 位（第 01 讲 → 第 001 讲、第 94–101 讲 → 第 094–101 讲）
            t = re.sub(r"第\s*\d{1,3}\s*[–-]\s*\d{1,3}\s*讲", "第 N–M 讲", t)
            t = re.sub(r"第\s*\d{1,3}\s*讲", "第 N 讲", t)
            # 下一讲 / 结课链接是导航元数据
            t = re.sub(r"\[(?:下一讲|结课)：[^\]]*\]\([^)]*\)", "[NEXT]", t)
            # L10 实战编号统一是标题元数据变化
            t = re.sub(r"实战 \d{2} · ", "", t)
            # 清理 Predict 里与答案重复的 output
            t = re.sub(r'\s*output="[^"]*"', "", t)
            # prereq 显示文本统一属元数据变化
            return re.sub(r'\bprereq="[^"]*"', 'prereq="P"', t)
        new_lines = set(norm(x.strip()) for x in cur.splitlines())
        lost = [x for x in old_lines
                if norm(x) not in new_lines and x not in allowed and not NOISE.search(x)]
        lost_all += len(lost)
        if a["link"] != 1:
            bad_link.append(l["num"])
        d = {k: a[k] - o[k] for k in tot}
        for k in tot:
            tot[k] += d[k]
        print("%3d %-4s %-34s %+6d %+4d %+4d %+3d %+3d %+8d   %d   %d" % (
            l["num"], l["stage"], p.name, d["cn"], d["h3"], d["exp"], d["go"],
            d["tables"], d["src"], a["link"], len(lost)))
    print()
    print("合计：新增 %+d 字 | %+d 个 ### 子节 | %+d 个实验块 | %+d 段 Go | %+d 张表 | %+d 处机制引用" % (
        tot["cn"], tot["h3"], tot["exp"], tot["go"], tot["tables"], tot["src"]))
    print("原有长行丢失: %d（应为 0） | 示例工程链接异常: %s" % (lost_all, bad_link or "无"))
    return 1 if lost_all or bad_link else 0


if __name__ == "__main__":
    raise SystemExit(main())
