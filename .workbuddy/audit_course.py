# -*- coding: utf-8 -*-
"""全站审查：编号一致性 / 站内内链 / 上下串联逻辑。

只读诊断，输出分类问题清单；不修改任何文件。
用法：python3 .workbuddy/audit_course.py
"""
import json
import pathlib
import re
import sys
from collections import Counter, defaultdict

ROOT = pathlib.Path(__file__).resolve().parent.parent
DOCS = ROOT / "docs"
SPEC = json.loads((ROOT / ".workbuddy" / "course-spec.json").read_text(encoding="utf-8"))
LESSONS = SPEC["lessons"]
BY_NUM = {l["num"]: l for l in LESSONS}
BY_PATH = {l["path"]: l for l in LESSONS}

problems = defaultdict(list)


def add(cat, num, msg):
    problems[cat].append((num, msg))


def path_to_file(p: str):
    """VitePress 站内路径 → 本地 md 文件。"""
    p = p.split("#")[0].split("?")[0]
    if not p.startswith("/"):
        return None
    rel = p.lstrip("/")
    if rel == "":
        return DOCS / "index.md"
    if rel.endswith("/"):
        return DOCS / rel / "index.md"
    return DOCS / (rel + ".md")


# ---------------------------------------------------------------- A 编号
for l in LESSONS:
    num, f = l["num"], ROOT / l["file"]
    s = f.read_text(encoding="utf-8")
    want = f"第 {num:03d} 讲"

    fm = re.search(r"^title:\s*([^\n]+)", s, re.M)
    if not fm or want not in fm.group(1):
        add("编号", num, "frontmatter title 缺/错讲次号：" + (fm.group(1)[:40] if fm else "无 title"))
    h1 = re.search(r"^# (.+)$", s, re.M)
    if not h1 or want not in h1.group(1):
        add("编号", num, "H1 缺/错讲次号：" + (h1.group(1)[:40] if h1 else "无 H1"))
    if l.get("full_title", "").split(" · ")[0] != want:
        add("编号", num, "spec.full_title 讲次号不符：" + l.get("full_title", "")[:36])

    # 题号：讲次归属 + 从 1 连续
    nos = [m.group(1) for m in re.finditer(r'\bno="(\d+-\d+)"', s)]
    for i, n in enumerate(nos, 1):
        pre, seq = n.split("-")
        if pre != f"{num:03d}" or int(seq) != i:
            add("编号", num, f"题号异常 {n}，期望 {num:03d}-{i}")
    if not nos:
        add("编号", num, "没有随堂检测题号")

    # 二级标题数字序号连续性：普通讲次 1..N，L10 实战篇有意用 0..N-1
    h2nums = [int(m.group(1)) for m in re.finditer(r"^## (\d+)\. ", s, re.M)]
    seqs = (list(range(1, len(h2nums) + 1)), list(range(0, len(h2nums))))
    if h2nums and h2nums not in seqs:
        add("编号", num, f"二级标题序号不连续：{h2nums}")

    # 组件 id 是 localStorage 打卡键，2 位写法保留；只查末尾数字是否为本讲讲次
    for m in re.finditer(r'\bid="([^"]*?(\d{1,3}))"', s):
        if int(m.group(2)) != num:
            add("编号", num, f'组件 id 与讲次不符：{m.group(1)[:40]}')

    # 站内路径与 spec 一致
    if not path_to_file(l["path"]).exists():
        add("内链", num, "spec.path 对应文件不存在：" + l["path"])

# L10 工程实战：标题必须带连续的「实战 NN」，NN = 讲次 − 102
for l in LESSONS:
    if l["stage"] != "L10":
        continue
    m = re.match(r"实战 (\d{2}) · ", l["title"])
    if not m or int(m.group(1)) != l["num"] - 102:
        add("编号", l["num"], f'L10 实战编号缺失/错号：{l["title"][:44]}')

# ---------------------------------------------------------------- B 内链
link_re = re.compile(r"\[([^\]]*)\]\((/[^)]+)\)")
for p in DOCS.rglob("*.md"):
    rel = str(p.relative_to(ROOT))
    if "/dist/" in rel or "/cache/" in rel:
        continue
    s = p.read_text(encoding="utf-8")
    num = next((l["num"] for l in LESSONS if l["file"] == rel), 0)
    for m in link_re.finditer(s):
        text, href = m.group(1), m.group(2)
        target = path_to_file(href)
        if target is None or not target.exists():
            add("内链", num, f"死链 {href}（文本：{text[:26]}）")
            continue
        # 链接文本里的讲次号 vs 目标讲次
        tm = re.search(r"第\s*(\d{1,3})\s*讲", text)
        if tm:
            want = BY_PATH.get(href.split("#")[0].split("?")[0])
            if want and int(tm.group(1)) != want["num"]:
                add("内链", num, f'链接文本「{text[:30]}」讲次号 {tm.group(1)} 与目标 {want["num"]} 不符')
        sm = re.search(r"实战 (\d{2}) · ", text)
        if sm:
            want = BY_PATH.get(href.split("#")[0].split("?")[0])
            if want and want["stage"] == "L10" and int(sm.group(1)) != want["num"] - 102:
                add("内链", num, f'实战编号 {sm.group(1)} 与 {href} 不符（应 {want["num"] - 102:02d}）')

# ---------------------------------------------------------------- C 串联
for l in LESSONS:
    num, s = l["num"], (ROOT / l["file"]).read_text(encoding="utf-8")

    # 下一讲链接
    nxt = BY_NUM.get(num + 1)
    nl = re.search(r"\[下一讲：([^\]]*)\]\(([^)]+)\)", s)
    if nxt:
        if not nl:
            add("串联", num, "缺少下一讲链接")
        else:
            if nl.group(2) != nxt["path"]:
                add("串联", num, f"下一讲链接错：{nl.group(2)}，应为 {nxt['path']}")
            if nxt["title"] not in nl.group(1):
                add("串联", num, f"下一讲标题不符：{nl.group(1)[:34]}，应为 {nxt['title'][:34]}")
    elif nl and not any(k in nl.group(1) for k in ("结课", "综合练习", "附录")):
        add("串联", num, "最后一讲仍带下一讲链接")

    # StageHeader prereq 中的讲次号
    pr = re.search(r'<StageHeader\b([^>]*?)\bprereq="([^"]*)"', s, re.S)
    if pr:
        for m in re.finditer(r"第\s*(\d{1,3})\s*讲", pr.group(2)):
            n = int(m.group(1))
            if not (1 <= n <= 118):
                add("串联", num, f"prereq 引用越界讲次 {n}")
            elif n >= num:
                add("串联", num, f"prereq 引用了非前序讲次 {n:03d}（本讲 {num:03d}）")
    else:
        add("串联", num, "缺少 StageHeader prereq")

    # 正文「第 NNN 讲」引用是否落在有效范围
    for m in re.finditer(r"第\s*(\d{1,3})\s*讲", s):
        n = int(m.group(1))
        if not (1 <= n <= 118):
            add("串联", num, f"正文引用越界讲次 {n}")

# 阶段首页范围 vs spec
for st in SPEC["stages"]:
    nums = [l["num"] for l in LESSONS if l["stage"] == st["id"]]
    if not nums:
        continue
    idx = DOCS / st["dir"] / "index.md"
    if idx.exists():
        txt = idx.read_text(encoding="utf-8")
        r = re.search(r"第\s*(\d{3})\s*[–-]\s*(\d{3})\s*讲", txt)
        if r and (int(r.group(1)), int(r.group(2))) != (min(nums), max(nums)):
            add("串联", 0, f'{st["id"]} 首页范围 {r.group(1)}–{r.group(2)}，实际 {min(nums):03d}–{max(nums):03d}')

# ---------------------------------------------------------------- D 目录一致性
def check_table(path):
    if not path.exists():
        add("目录", 0, f"目录文件缺失：{path}")
        return
    txt = path.read_text(encoding="utf-8")
    for m in re.finditer(r"^\| (\d{3}) \| \[([^\]]+)\]\((/[^)]+)\)", txt, re.M):
        n, title, href = int(m.group(1)), m.group(2), m.group(3)
        l = BY_NUM.get(n)
        if not l:
            add("目录", 0, f"{path.name} 表格讲次 {n:03d} 不存在")
        else:
            if href != l["path"]:
                add("目录", n, f"{path.name} 链接 {href} 应为 {l['path']}")
            if title != l["title"]:
                add("目录", n, f'{path.name} 标题「{title[:22]}」应为「{l["title"][:22]}」')


check_table(DOCS / "guide" / "curriculum.md")
for st in SPEC["stages"]:
    check_table(DOCS / st["dir"] / "index.md")

cfg = (DOCS / ".vitepress" / "config.mts").read_text(encoding="utf-8")
for m in re.finditer(r"text: '(\d{3}) ([^']+)', link: '(/[^']+)'", cfg):
    n, title, href = int(m.group(1)), m.group(2), m.group(3)
    l = BY_NUM.get(n)
    if l and (href != l["path"] or title != l["title"]):
        add("目录", n, f"侧栏不一致：{href} / {title[:20]}")

ut = (DOCS / ".vitepress" / "utils.ts").read_text(encoding="utf-8")
for m in re.finditer(r"path: '(/[^']+)', title: '第 (\d{3}) 讲 ([^']+)'", ut):
    href, n, title = m.group(1), int(m.group(2)), m.group(3)
    l = BY_NUM.get(n)
    if l and (href != l["path"] or title != l["title"]):
        add("目录", n, f"utils.ts 不一致：{href} / {title[:20]}")

# ---------------------------------------------------------------- E/F 结构与示例目录
for l in LESSONS:
    s = (ROOT / l["file"]).read_text(encoding="utf-8")
    for sec in ("## 随堂检测", "## 动手练一练", "## 一页纸速记", "## 小结与下一讲"):
        if sec not in s:
            add("结构", l["num"], "缺少区块 " + sec)

for d in (ROOT / "examples").glob("*/lesson-*"):
    m = re.match(r"lesson-(\d{3})-", d.name)
    if m and int(m.group(1)) not in BY_NUM:
        add("结构", int(m.group(1)), "示例工程目录讲次不存在：" + d.name)

# ---------------------------------------------------------------- 输出
print("=" * 76)
print("全站审查：编号 / 内链 / 上下串联 / 目录 / 结构")
print("=" * 76)
total = 0
for cat in ("编号", "内链", "串联", "目录", "结构"):
    items = problems[cat]
    total += len(items)
    print(f"\n【{cat}】问题 {len(items)} 条")
    for num, msg in items[:25]:
        print(f"  讲{num:03d}  {msg}")
    if len(items) > 25:
        print(f"  ... 还有 {len(items) - 25} 条")
print("\n合计问题:", total)
sys.exit(1 if total else 0)
