# -*- coding: utf-8 -*-
"""把全站讲次编号统一补齐为 3 位（001–118）。

课程共 118 讲，原先 1~99 讲用 2 位（第 01 讲 / no="1-1" / | 01 | / '01 开篇'），
100 讲以后自然变成 3 位，长短不一。本脚本幂等地把所有讲次号补齐为 3 位。

覆盖：
  1. 题号徽章      no="1-1"          → no="001-1"
  2. 范围引用      第 01–04 讲        → 第 001–004 讲
  3. 单个讲次      第 8 讲 / 第 01 讲 → 第 008 讲 / 第 001 讲
  4. 侧栏文本      text: '01 开篇…'  → text: '001 开篇…'
  5. 目录表格行    | 01 | [标题](...)  → | 001 | [标题](...)
     （必须带站内链接，避免误伤正文里普通的序号表格，如 size class 表 | 9 | 16 B |）

已经是 3 位的（第 117 讲 / no="117-1" / | 117 |）不会被匹配，不会重复补零。
"""
import json
import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parent.parent

RANGE = re.compile(r"第\s*(\d{1,2})\s*[–-]\s*(\d{1,3})\s*讲")
SINGLE = re.compile(r"第\s*(\d{1,2})\s*讲")
QNO = re.compile(r'\bno="(\d{1,2})-(\d+)"')
SIDEBAR = re.compile(r"text: '(\d{1,2}) ")
TABLEROW = re.compile(r"^\| (\d{1,2}) \| \[", re.M)


def fix(s: str) -> str:
    # 顺序有讲究：先范围再单个，避免把「第 01–04 讲」的前半截单独替换
    s = RANGE.sub(lambda m: f"第 {int(m.group(1)):03d}–{int(m.group(2)):03d} 讲", s)
    s = SINGLE.sub(lambda m: f"第 {int(m.group(1)):03d} 讲", s)
    s = QNO.sub(lambda m: f'no="{int(m.group(1)):03d}-{m.group(2)}"', s)
    s = SIDEBAR.sub(lambda m: f"text: '{int(m.group(1)):03d} ", s)
    s = TABLEROW.sub(lambda m: f"| {int(m.group(1)):03d} | [", s)
    return s


def main():
    targets = []
    for p in ROOT.joinpath("docs").rglob("*"):
        if not p.is_file() or p.suffix not in (".md", ".ts", ".mts", ".vue"):
            continue
        rel = str(p.relative_to(ROOT))
        if "/dist/" in rel or "/cache/" in rel:
            continue
        targets.append(p)
    spec = ROOT / ".workbuddy" / "course-spec.json"
    targets.append(spec)

    changed = 0
    for p in targets:
        old = p.read_text(encoding="utf-8")
        new = fix(old)
        if new != old:
            p.write_text(new, encoding="utf-8")
            changed += 1
    # 同步 spec 内存对象（仅用于校验，文件已写）
    json.loads(spec.read_text(encoding="utf-8"))
    print("讲次编号补齐 3 位：处理 %d 个文件" % changed)


if __name__ == "__main__":
    main()
