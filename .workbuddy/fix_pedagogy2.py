# -*- coding: utf-8 -*-
"""教学设计审查第二批：硬错误订正 / 元数据对齐 / 体例统一 / 衔接补句。

只做局部正文级与元数据改动，不重排讲次、不改编号、不改内链目标。
精确字符串替换；未命中会报警。
"""
import json
import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parent.parent
SPEC_FILE = ROOT / ".workbuddy" / "course-spec.json"
SPEC = json.loads(SPEC_FILE.read_text(encoding="utf-8"))
BY = {l["num"]: l for l in SPEC["lessons"]}

FIXES = {
    # ---- 022：正文预告了 030/036 讲并不存在的内容（断链） ----
    "docs/basics/generics.md": [
        ("[第 030 讲](/core/interface-internals) 会讲接口的类型集与 `eface`，"
         "[第 036 讲](/core/compiler) 展开字典与 GCShape 模板、内联预算，"
         "把「泛型为什么有编译与体积代价」落到编译产物。",
         "[第 030 讲](/core/interface-internals) 会拆开 `iface`/`eface` 与 `itab`，"
         "[第 036 讲](/core/compiler) 讲 SSA、内联预算与编译产物；"
         "类型集与约束本讲已经展开，把「泛型为什么有编译与体积代价」落到编译产物即可。"),
    ],
    # ---- 117 / 118：项目计数与 16 讲矛盾 ----
    "docs/projects/cloud-operator.md": [
        ("> 前十一讲我们交付了 CLI、短链、图片服务、KV 存储、电商与秒杀系统，",
         "> 前面十四个项目（第 103–116 讲）交付了 CLI、短链、图片服务、KV 存储、电商与秒杀系统，"),
    ],
    "docs/projects/ai-gateway.md": [
        ("到这里，L10 工程实战的十二个项目全部走完：",
         "到这里，L10 工程实战的十六讲全部走完："),
    ],
    # ---- 086：开头回扣 085，把 ★5→★3 的回落变成有动机的换链 ----
    "docs/distributed/distributed-id.md": [
        ("> 订单号、消息 ID、 trace 标识、",
         "> 上一讲每个补偿步骤、每条消息都要一个能全局定位的身份，这一讲就来造这个身份："
         "订单号、消息 ID、 trace 标识、"),
    ],
    # ---- 110 / 103：小结补承上启下导语，与 L8 / L10 其它讲对齐 ----
    "docs/projects/concurrent-scheduler.md": [
        ("\n[下一讲：实战 09 · KV 贯穿线 ① 内存版与接口抽象](/projects/kv-1-memory)",
         "\n接下来换一条主线：把[第 025 讲](/basics/capstone)那个内存版 KV，"
         "用四讲一步步养成分布式存储。\n\n"
         "[下一讲：实战 09 · KV 贯穿线 ① 内存版与接口抽象](/projects/kv-1-memory)"),
    ],
    "docs/projects/cli-todo.md": [
        ("\n[下一讲：实战 02 · protoc 插件与代码生成器](/projects/cli-codegen)",
         "\n第一个工具已经能独立交付，接下来把「手写重复代码」这件事也交给程序自己生成。\n\n"
         "[下一讲：实战 02 · protoc 插件与代码生成器](/projects/cli-codegen)"),
    ],
    # ---- 094 / 100：L9 源码讲次补点名回顾（其余六讲已有） ----
    "docs/advanced/runtime-startup.md": [
        ("> 用户写的 main 从来不是进程执行的第一行代码。",
         "> 第 035 讲讲过 init 顺序，第 040/041 讲画过 GMP 与抢占，本讲把它们对回 "
         "`rt0_go` 到 `mstart` 的真实代码。用户写的 main 从来不是进程执行的第一行代码。"),
    ],
    "docs/advanced/perf-case.md": [
        ("> 性能优化最忌讳「感觉这里慢，改一下试试」。",
         "> 第 059 讲给过 pprof、第 054 讲给过基准测试，本讲把它们串成一次完整闭环。"
         "性能优化最忌讳「感觉这里慢，改一下试试」。"),
    ],
    # ---- 010：把 goroutine 当已知（039 才讲）改成不依赖该术语的表述 ----
    "docs/foundation/callables.md": [
        ("所以它既不是异步的，也不是在另一个 goroutine 里。",
         "所以它既不是异步的，也不会跑到另一条执行流上（Go 的并发执行单元叫 goroutine，"
         "[第 039 讲](/concurrency/goroutine)正式展开）。"),
        ("若 defer 真在另一个 goroutine 里，输出顺序就不可能这样稳定",
         "若 defer 真跑到另一条执行流上，输出顺序就不可能这样稳定"),
        ("| defer 是异步的，会在另一个 goroutine 里执行 | 它在当前 goroutine、当前函数返回前同步执行",
         "| defer 是异步的，会跑到另一条执行流上 | 它在当前函数所在的执行流上、函数返回前同步执行"),
    ],
    # ---- 008：反射（023 才讲）首次出现补归属 ----
    "docs/foundation/strings.md": [
        ("`fmt.Sprintf` 可读性好但会反射解析格式串、产生中间分配",
         "`fmt.Sprintf` 可读性好但会在运行期按类型解析格式串（即反射，"
         "[第 023 讲](/basics/reflect)展开）、产生中间分配"),
    ],
}


def main():
    total, miss = 0, []
    for rel, pairs in FIXES.items():
        p = ROOT / rel
        s = p.read_text(encoding="utf-8")
        for old, new in pairs:
            if old in s:
                s = s.replace(old, new, 1)
                total += 1
            elif new in s:
                pass
            else:
                miss.append((rel, old[:70]))
        p.write_text(s, encoding="utf-8")

    # ---- 6 讲 CheckList 标题统一（id 不动：它是 localStorage 打卡键） ----
    for title in ("本讲交付清单", "本讲交付目标", "本讲目标（评审前逐条打勾）"):
        for p in (ROOT / "docs" / "projects").glob("*.md"):
            s = p.read_text(encoding="utf-8")
            old = f'title="{title}"'
            if old in s:
                p.write_text(s.replace(old, 'title="本讲目标"', 1), encoding="utf-8")
                total += 1

    # ---- 086 / 090 prereq 指向真实上游（不再是机械的上一讲） ----
    prereq_fix = {
        86: (85, 83),  # Snowflake/时钟回拨 ← CAP/BASE，而非 2PC/Saga
        90: (89, 60),  # 镜像交付 ← CI/CD，而非混沌工程
    }
    for num, (old_n, new_n) in prereq_fix.items():
        p = ROOT / BY[num]["file"]
        s = p.read_text(encoding="utf-8")
        old = f"第 {old_n:03d} 讲 · {BY[old_n]['title']}"
        new = f"第 {new_n:03d} 讲 · {BY[new_n]['title']}"
        if old in s:
            p.write_text(s.replace(old, new, 1), encoding="utf-8")
            total += 1
        else:
            miss.append((p.name, "prereq " + old[:50]))

    # ---- 103 元数据对齐正文（StageHeader 已是 ★★ / 90 分钟） ----
    l103 = next(x for x in SPEC["lessons"] if x["num"] == 103)
    l103["level"], l103["minutes"] = 2, 90
    l103["goal"] = "从零交付一个能进脚本、抗崩溃、可发布的命令行工具"
    SPEC_FILE.write_text(json.dumps(SPEC, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    gp = ROOT / ".workbuddy" / "gen_course.py"
    gs = gp.read_text(encoding="utf-8")
    gs2 = gs.replace('(103, "cli-todo", "实战 01 · 待办清单 CLI", "L10", 1, 50,',
                     '(103, "cli-todo", "实战 01 · 待办清单 CLI", "L10", 2, 90,')
    if gs2 != gs:
        gp.write_text(gs2, encoding="utf-8")
        total += 1
    else:
        miss.append(("gen_course.py", "103 行未命中"))

    for rel in ("docs/guide/curriculum.md", "docs/projects/index.md"):
        p = ROOT / rel
        s = p.read_text(encoding="utf-8")
        new, n = re.subn(r"^(\| 103 \|[^\n]*?\| )★☆☆☆☆( \| )50 分钟",
                         r"\1★★☆☆☆\g<2>90 分钟", s, count=1, flags=re.M)
        if n:
            p.write_text(new, encoding="utf-8")
            total += 1
        else:
            miss.append((rel, "103 表格行未命中"))

    print("教学改进第二批：%d 处完成" % total)
    for rel, old in miss:
        print("  ! 未命中 %s : %s" % (rel, old))


if __name__ == "__main__":
    main()
