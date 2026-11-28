# -*- coding: utf-8 -*-
"""统一 L10 工程实战的「实战 NN」编号（01–16 连续）。

原先 103–110 是实战 01–08、115–118 是实战 09–12，而 111–114 用
「KV 贯穿线 ①–④」没有实战编号。本脚本：
  - 111–114 补上实战 09–12（保留 KV 贯穿线 ①–④ 作为系列标识）；
  - 115–118 顺延为实战 13–16；
  - 所有引用位置（frontmatter/H1/总目录/阶段首页/侧栏/进度清单/正文链接/
    course-spec.json/gen_course.py 的 LESSONS 常量）一起同步，避免重跑回退。
幂等：可重复运行。
"""
import json
import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parent.parent
SPEC_FILE = ROOT / ".workbuddy" / "course-spec.json"
SPEC = json.loads(SPEC_FILE.read_text(encoding="utf-8"))

# 路径 → 应有的实战序号（103→01 … 118→16）
NEW_SEQ = {l["path"]: l["num"] - 102 for l in SPEC["lessons"] if l["stage"] == "L10"}

# 旧标题 → 新标题（只用完整标题精确替换，避免误伤正文叙述）
RENAMES = {
    # 111–114：补实战编号，KV 贯穿线子系列标识保留
    "KV 贯穿线 ① 内存版与接口抽象": "实战 09 · KV 贯穿线 ① 内存版与接口抽象",
    "KV 贯穿线 ② TCP 协议帧与网络层": "实战 10 · KV 贯穿线 ② TCP 协议帧与网络层",
    "KV 贯穿线 ③ WAL、持久化与并发控制": "实战 11 · KV 贯穿线 ③ WAL、持久化与并发控制",
    "KV 贯穿线 ④ 分片、复制与 Raft": "实战 12 · KV 贯穿线 ④ 分片、复制与 Raft",
    # 115–118：顺延
    "实战 09 · 电商微服务系统": "实战 13 · 电商微服务系统",
    "实战 10 · 秒杀与高并发库存": "实战 14 · 秒杀与高并发库存",
    "实战 11 · Kubernetes Operator 与可观测平台": "实战 15 · Kubernetes Operator 与可观测平台",
    "实战 12 · LLM 网关与流式推理管道": "实战 16 · LLM 网关与流式推理管道",
}

# 链接文本里带「实战 NN · …」的（含缩写，如「实战 11 · Kubernetes Operator」）
LINK = re.compile(r"\[实战 (\d{2}) · ([^\]]+)\]\((/projects/[^)]+)\)")


def fix_links(s: str) -> str:
    def repl(m: re.Match) -> str:
        p = m.group(3)
        if p in NEW_SEQ:
            return f"[实战 {NEW_SEQ[p]:02d} · {m.group(2)}]({p})"
        return m.group(0)
    return LINK.sub(repl, s)


def main():
    targets = []
    for p in (ROOT / "docs").rglob("*"):
        if not p.is_file() or p.suffix not in (".md", ".ts", ".mts"):
            continue
        rel = str(p.relative_to(ROOT))
        if "/dist/" in rel or "/cache/" in rel:
            continue
        targets.append(p)
    targets += [SPEC_FILE, ROOT / ".workbuddy" / "gen_course.py"]

    changed = 0
    for p in targets:
        s = p.read_text(encoding="utf-8")
        new = s
        for old, want in RENAMES.items():
            new = new.replace(old, want)
        new = fix_links(new)
        if new != s:
            p.write_text(new, encoding="utf-8")
            changed += 1

    # 同步 spec 内的 title / full_title（若上一步未覆盖，兜底）
    spec = json.loads(SPEC_FILE.read_text(encoding="utf-8"))
    for l in spec["lessons"]:
        if l["stage"] != "L10":
            continue
        m = re.match(r"实战 (\d{2}) · (.*)", l["title"])
        if not m or int(m.group(1)) != l["num"] - 102:
            raise SystemExit(f"spec 标题编号异常：{l['num']} {l['title']}")
        l["full_title"] = f"第 {l['num']:03d} 讲 · {l['title']}"
    SPEC_FILE.write_text(json.dumps(spec, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print("L10 实战编号统一：处理 %d 个文件，16 讲编号 01–16 连续" % changed)


if __name__ == "__main__":
    main()
