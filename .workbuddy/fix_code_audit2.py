# -*- coding: utf-8 -*-
"""全站代码审查第二批修复：L0–L3（4 处）+ L4–L7（5 处）语义问题。

精确字符串替换；未命中的条目会报警。
"""
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent

FIXES = {
    # ---- 028：cap512 实际是 2 次 growslice / 3 次分配，不是 2 次分配 ----
    "docs/core/slice-internals.md": [
        ('["仍是 1 次","约 2 次","仍是 12 次","降到 0 次"]',
         '["仍是 1 次","约 3 次","仍是 12 次","降到 0 次"]'),
        ('output="约 2 次：容量写满 512 时再扩容一次即可容纳 1024 个元素"',
         'output="约 3 次：512→848→1280 触发两次 growslice，加上初始 make 共 3 次分配"'),
        ("explain=\"预留 512 后写满时触发一次 growslice，分配次数从 12 降到 2；容量接近真实规模即可大幅减少拷贝。\"",
         "explain=\"预留 512 后写满时先扩到 848，仍装不下 1024，需再扩到 1280，共两次 growslice，分配次数从 12 降到 3；容量接近真实规模即可大幅减少拷贝。\""),
    ],
    # ---- 014：break 只结束最内层 switch，不会跳出外层 for ----
    "docs/basics/control-flow.md": [
        ("Go 的 case 自带隐式结束；多写一个 `break`，若 switch 嵌在 `for` 里，跳出的是循环而不是 switch。",
         "Go 的 case 自带隐式结束；多写一个 `break` 只是冗余——`break` 只结束最内层的 `switch`，**不会**跳出外层 `for`；想跳出循环必须写带标签的 `break Label`。"),
        ('"label":"错误：照搬 C 习惯"', '"label":"冗余：照搬 C 习惯"'),
        ('"note":"break 跳出最近的 for，循环被截断"', '"note":"break 只结束 switch，外层 for 照常跑完"'),
        ("`break` 作用于最近的 `for`/`switch`/`select`；不写才是 Go 想要的默认行为",
         "`break` 作用于最近的 `for`/`switch`/`select`，在 case 里最近的就是 `switch` 本身；不写才是 Go 想要的默认行为"),
        ("switch 自动 break，fallthrough 才继续", "case 自动结束（无需 break），fallthrough 才继续"),
    ],
    # ---- 036：LineByLine 把 add 的 //go:noinline 挪到了 double 上，与 notes 互斥 ----
    "docs/core/compiler.md": [
        ('code="//go:noinline\\nfunc double(x int) int { return x * 2 }\\nfmt.Println(double(21))"',
         'code="// 对照：add 带 //go:noinline，double 不带\\nfunc double(x int) int { return x * 2 }\\nfmt.Println(double(21))"'),
        ('"编译指令：强制保留该函数的独立栈帧"', '"对照：add 被 //go:noinline 禁用内联，double 没有该指令"'),
    ],
    # ---- 029：运行结果漏首行、含两种单桶 map 不可能出现的顺序 ----
    "docs/core/map-internals.md": [
        ('output="k3=3 k1=1 k4=4 k0=0 k2=2\\nk0=0 k2=2 k3=3 k1=1 k4=4\\nk4=4 k0=0 k1=1 k2=2 k3=3"',
         'output="map 变量大小(字节): 8\\nk0=0 k1=1 k2=2 k3=3 k4=4\\nk2=2 k3=3 k4=4 k0=0 k1=1\\nk4=4 k0=0 k1=1 k2=2 k3=3"'),
    ],
    # ---- 056：Load 的顺序是「默认值 → flag → 环境变量」，环境变量才是最终覆盖层 ----
    "docs/engineering/config.md": [
        ("优先级把覆盖关系写成确定规则——默认值最低，保证空环境也能启动；启动参数最高，让本地调试能临时覆盖而不去改部署平台的注入值。",
         "优先级把覆盖关系写成确定规则——默认值最低，保证空环境也能启动；`Load` 按「默认值 → flag → 环境变量」依次覆盖，因此环境变量是最终覆盖层，部署平台注入的值优先于启动参数。"),
        ('answer="0" explain="约定中启动参数处于最高优先级，便于本地调试临时覆盖，而又不影响部署平台用环境变量统一注入。"',
         'answer="1" explain="Load 中环境变量的覆盖发生在 flag.Parse 之后，因此环境变量是最终覆盖层，部署平台的注入优先于启动参数。"'),
    ],
    # ---- 065：两段 demo 共用 app.db 但 users 表结构不同，按 README 顺序跑会崩 ----
    "docs/server/database-sql.md": [
        ("file:app.db?_pragma=busy_timeout(5000)", "file:demo01.db?_pragma=busy_timeout(5000)", 1),
        ("file:app.db?_pragma=busy_timeout(5000)", "file:demo03.db?_pragma=busy_timeout(5000)", 1),
    ],
    # ---- 074：fmt.Printf %v 打印 nil 是 <nil>；recover 应在链最外层 ----
    "docs/microservice/grpc-advanced.md": [
        ("结果: hello, gopher 错误: nil", "结果: hello, gopher 错误: <nil>"),
        ("要点三：拦截器顺序是日志、recover、认证、透传、业务，越靠外越先做前置逻辑。",
         "要点三：拦截器顺序是 recover、日志、认证、透传、业务，越靠外越先做前置逻辑。"),
    ],
    # ---- 072：干扰项里的 nil 也统一成 <nil> ----
    "docs/microservice/rpc-basics.md": [
        ("正常打印 结果: 7, 错误: nil", "正常打印 结果: 7, 错误: <nil>"),
    ],
}


def main():
    total, miss = 0, []
    for rel, pairs in FIXES.items():
        p = ROOT / rel
        s = p.read_text(encoding="utf-8")
        for pair in pairs:
            old, new = pair[0], pair[1]
            count = pair[2] if len(pair) > 2 else 1
            if old in s:
                s = s.replace(old, new, count)
                total += 1
            elif new in s:
                pass
            else:
                miss.append((rel, old[:70]))
        p.write_text(s, encoding="utf-8")
    print("第二批代码审查修复：%d 处替换完成" % total)
    for rel, old in miss:
        print("  ! 未命中 %s : %s" % (rel, old))


if __name__ == "__main__":
    main()
