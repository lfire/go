# -*- coding: utf-8 -*-
"""修正阶段交界处的「下一讲」链接：文案是具体讲次标题，链接却指向阶段导览页。

同时把末讲的「下一讲」改成「结课」（目标是附录页，不是讲次）。
精确字符串替换，只动链接，不碰任何讲解内容。幂等。
"""
import json
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
SPEC = json.loads((ROOT / ".workbuddy" / "course-spec.json").read_text(encoding="utf-8"))
BY = {l["num"]: l for l in SPEC["lessons"]}

# (讲次, 旧的完整链接文本, 下一讲 num)；下一讲标题/path 由 spec 生成，避免手抄错
STAGE_EDGES = [25, 37, 49, 60, 71, 82, 93, 102]
OLD_LABEL = {
    25: "值语义深潜：赋值、传参、拷贝成本",
    37: "并发与并行：CSP 思想",
    49: "阶段五 · 工程化与质量",
    60: "net/http 深入：Handler、ServeMux 与中间件链",
    71: "阶段七 · RPC 与微服务",
    82: "CAP / BASE 与一致性模型",
    93: "资深进阶与源码",
    102: "实战 01 · 待办清单 CLI",
}
OLD_DIR = {
    25: "/core/", 37: "/concurrency/", 49: "/engineering/", 60: "/server/",
    71: "/microservice/", 82: "/distributed/", 93: "/advanced/", 102: "/projects/",
}


def main():
    fixed = 0
    for n in STAGE_EDGES:
        p = ROOT / BY[n]["file"]
        nx = BY[n + 1]
        old = f"[下一讲：{OLD_LABEL[n]}]({OLD_DIR[n]})"
        new = f"[下一讲：{nx['title']}]({nx['path']})"
        s = p.read_text(encoding="utf-8")
        if old in s:
            p.write_text(s.replace(old, new, 1), encoding="utf-8")
            fixed += 1
        elif new in s:
            pass  # 已修过
        else:
            print("  ! 未匹配 讲%03d: %s" % (n, old[:52]))

    # 末讲：目标是结课附录，不该叫「下一讲」
    p = ROOT / BY[118]["file"]
    s = p.read_text(encoding="utf-8")
    old = "[下一讲：动手实践 · 结课与综合练习](/practice/)"
    new = "[结课：动手实践 · 结课与综合练习](/practice/)"
    if old in s:
        p.write_text(s.replace(old, new, 1), encoding="utf-8")
        fixed += 1
    print("下一讲链接修正：%d 处" % fixed)


if __name__ == "__main__":
    main()
