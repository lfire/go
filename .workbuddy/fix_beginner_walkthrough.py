# -*- coding: utf-8 -*-
"""以零基础学生视角走一遍 L0 后的问题修复。

实测发现：
  - 003 讲 §1 的「立刻能跑」实验引用 §2 才有的 main.go，照抄直接报错；
  - 全篇没有一句「把代码保存成 main.go」，新手不知道文件从哪来；
  - `go run main.go -x` 的传参规则讲反了（实测 -x 会传给程序，-- 反而多传一个 "--"）；
  - 012 讲沿用了同一个错误说法；
  - 002 讲 §1 的体检命令在安装步骤之前，且「三个」实为四条；
  - 003 讲「本讲练习里用到 min/max」与练习内容不符；
  - 003 讲引言有病句。

只做正文级补句与订正，不动代码、编号与内链目标。
"""
import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parent.parent

# 通用提示：L0/L1 各讲的「立刻能跑」小节都放在 §2 之前，源码文件尚未给出
GENERIC_HINT = (
    "> 动手前：下面这些命令默认你已经按本讲 §2 建好工程或源码文件。"
    "第一次读可以先看结论，等把代码敲进文件后再回来亲手跑一遍；"
    "此刻直接执行若报「找不到文件」，属正常现象，不是环境坏了。\n\n"
)

FIXES = {
    "docs/guide/setup.md": [
        ("### 三个立刻能跑的体检命令\n",
         "### 四条立刻能跑的体检命令\n\n"
         "> 动手前：下面四条命令都假设 Go 已经装好。如果工具链还没装，"
         "先跳到本讲 §2「语法与规则」按自己的系统安装，再回来依次执行；"
         "`go version` 能打印版本号就说明可以继续。\n\n"),
        ('<OutputBox title="实验二：看清三个路径各自管什么"',
         '<OutputBox title="实验二：看清三个路径各自管什么（示例值随机器而异）"'),
    ],
    "docs/guide/hello.md": [
        ("把源码想成菜谱，编译器是想成厨师，可执行文件是做好的菜。",
         "把源码想成菜谱，把编译器想成厨师，可执行文件是做好的菜。"),
        ("### 三个能立刻跑的小实验\n",
         "### 三个能立刻跑的小实验\n\n"
         "> 动手前：这三组命令都要用到本讲 §2 才会给出的 `main.go`。"
         "第一次读可以先看结论，等按 §2 的说明把代码保存成 `main.go` 再回来亲手跑一遍；"
         "此刻直接执行会报「找不到 main.go」，属正常现象。\n\n"),
        ("## 2. 语法与规则\n\n先看这个最小程序，它只有四行有效代码：",
         "## 2. 语法与规则\n\n先把下面这段代码**保存成 `main.go`**："
         "在第 002 讲建的 `hello-go` 目录里新建一个文本文件，粘贴代码、保存为 `main.go`。"
         "后面所有命令都在这个目录下执行。这个最小程序只有四行有效代码："),
        ("把第三段代码里用到 `math.Pi` 的那行删掉、却保留 `import math`，再执行 `go build`",
         "把 §2 第三段代码里用到 `math.Pi` 的那行删掉、却保留 `import math`，再执行 `go build`"),
        ("| Go 1.21 | 内置 `min`、`max`，本讲练习里用到 | 版本低于 1.21 时需自己实现 |",
         "| Go 1.21 | 内置 `min`、`max`；本讲的四行程序与动手练习都未用到 | "
         "版本低于 1.21 也能完成本讲；后面用到内建函数时再自查版本 |"),
        ("| 给程序传参 | `go run main.go -x` 里的 `-x` 会被当成 go 命令自己的参数 | "
         "写成 `go run main.go -- -x`，双横线之后才交给程序 |",
         "| 给程序传参 | `go run main.go -x` 里的 `-x` 位于文件名之后，会原样传给程序 | "
         "只有写在文件名**之前**的参数才归 go 命令，如 `go run -x main.go`；不必额外加 `--` |"),
        ("最后两行是新手最常撞上的两处：`go run` 传参要加 `--`，"
         "以及升级工具链后 `gofmt` 结果变化并不代表代码被改坏了。",
         "最后两行是新手最常撞上的两处：`go run` 的构建参数要写在文件名之前、"
         "程序参数写在之后（顺序反了才会被 go 命令吃掉），"
         "以及升级工具链后 `gofmt` 结果变化并不代表代码被改坏了。"),
        ("且格式串里的换行由末尾的 n 转义提供。",
         "且格式串里的换行由末尾的 `\\n` 转义提供。"),
    ],
    "docs/foundation/capstone.md": [
        ("这与 [第 003 讲](/guide/hello) 里 `go run main.go -- -x` 要用双横线隔开是同一个道理："
         "命令行最前面那一段归 go 工具，后面的才交给你的程序。",
         "这与 [第 003 讲](/guide/hello) 里 `go run` 的参数顺序是同一个道理："
         "写在文件名之前的归 go 工具（如 `go run -x main.go`），"
         "写在文件名之后的才交给你的程序（如 `go run main.go -x`）。"),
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

    # 其余 L0/L1 的「立刻能跑」小节补统一提示（已有「动手前」的跳过）
    hinted = 0
    for p in sorted((ROOT / "docs").rglob("*.md")):
        rel = str(p.relative_to(ROOT))
        if ".vitepress" in rel or not (rel.startswith("docs/guide/") or rel.startswith("docs/foundation/")):
            continue
        s = p.read_text(encoding="utf-8")
        m = re.search(r"^(### [^\n]*立刻跑[^\n]*)$", s, re.M)
        if not m:
            continue
        tail = s[m.end():m.end() + 200]
        if "动手前" in tail:
            continue
        s = s[:m.end()] + "\n\n" + GENERIC_HINT.rstrip("\n") + "\n" + s[m.end():]
        p.write_text(s, encoding="utf-8")
        hinted += 1

    print("零基础走查修复：精确替换 %d 处 | 通用动手提示 %d 处" % (total, hinted))
    for rel, old in miss:
        print("  ! 未命中 %s : %s" % (rel, old))


if __name__ == "__main__":
    main()
