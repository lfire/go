# -*- coding: utf-8 -*-
"""零基础走查第三批：第 001 讲（全教程第一讲）就要求未安装的工具链。

- 001 讲 §1 的三个 go 命令需要第 002 讲才装的工具链，且标题写「导学阶段就能做」；
- 001 讲实验二的 GOOS/GOARCH 示例值未标注随机器而异；
- 007 讲（numeric.md）标题说三个实验，实际有实验一~四。
"""
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent

FIXES = {
    "docs/guide/opening.md": [
        ("导学阶段就能做的三个实验，都是零输入、立刻有输出，"
         "用来把\"编译型工具链\"从概念变成手上的体感。",
         "> 动手前：下面三条命令需要 Go 工具链，而按教程顺序你要到"
         "[第 002 讲](/guide/setup)才装。作为第一讲，现在只读结论完全不影响理解；"
         "等环境装好再回来亲手跑一遍即可。\n\n"
         "装好之后，这三个实验都是零输入、立刻有输出，"
         "用来把\"编译型工具链\"从概念变成手上的体感。"),
        ('<OutputBox title="实验二：读出决定产物形态的三个变量"',
         '<OutputBox title="实验二：读出决定产物形态的三个变量（值随机器而异）"'),
        ("后两项拼起来，正好说明了\"编译产物是绑定平台的机器码\"，而不是一个到处能跑的脚本。",
         "后两项拼起来，正好说明了\"编译产物是绑定平台的机器码\"，而不是一个到处能跑的脚本。"
         "框里是 darwin/arm64 的示例，你的机器可能是 amd64、linux 或 windows，"
         "三个值的读法不变。"),
    ],
    "docs/foundation/numeric.md": [
        ("### 三个能立刻跑的小实验", "### 四个能立刻跑的小实验"),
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
                miss.append((rel, old[:72]))
        p.write_text(s, encoding="utf-8")
    print("零基础走查第三批：%d 处完成" % total)
    for rel, old in miss:
        print("  ! 未命中 %s : %s" % (rel, old))


if __name__ == "__main__":
    main()
