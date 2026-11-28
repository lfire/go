# -*- coding: utf-8 -*-
"""零基础走查第二批：实测 L0 实验输出与书里 OutputBox 的偏差。

实测环境 go1.26.5 darwin/amd64：
  - 003 讲 §2 三段 package main 若同放一个目录 → main redeclared，书里未提醒；
  - 004 讲实验一 gofmt -l . 对合格代码输出为空，书里只给了「main.go」一种结果；
  - 004 讲实验二 vet 报错列号 7:24（书里 7:2），且无 ./ 前缀；
  - 004 讲实验三 dist list 前五行随 Go 版本变化，书里写死 darwin 两行。
"""
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent

FIXES = {
    "docs/guide/hello.md": [
        ("后面所有命令都在这个目录下执行。这个最小程序只有四行有效代码：",
         "后面所有命令都在这个目录下执行。这个最小程序只有四行有效代码。\n\n"
         "<Callout type=\"warn\" title=\"下面三段代码不要同时放在一个目录\" "
         "text=\"§2 里后面两段也都是 package main 加 func main 的完整程序。"
         "每次只把其中一段保存成 main.go（替换掉上一段的内容），或者给每段单独建一个目录；"
         "若把三段同时留在同一目录，编译器会因为出现多个 main 函数而报 main redeclared。\" />"),
    ],
    "docs/guide/toolchain.md": [
        ("`-l` 有输出就说明还有文件没按官方风格排版，此时才需要 `gofmt -w` 去改。",
         "输出为空说明当前目录的文件已经符合官方排版——这同样是实验成功；"
         "上面框里给出的 `main.go` 是「有文件不合格」时的样子。"
         "想亲手看到文件名，可以把某行缩进改成空格再跑一次 `gofmt -l .`，"
         "此时才需要 `gofmt -w` 去改。"),
        ('<OutputBox title="实验二：编译能过、运行会出错的可疑写法" output="./main.go:7:2: fmt.Printf format %d has arg name of wrong type string" />',
         '<OutputBox title="实验二：编译能过、运行会出错的可疑写法（行列号随保存的排版而变）" '
         'output="main.go:7:24: fmt.Printf format %d has arg name of wrong type string" />'),
        ("逐项看：`-l` 是 list，只打印文件名；", "逐项看：`-l` 是 list，只打印文件名；"),  # 占位
        ("每行是 `GOOS/GOARCH` 的一个受支持组合，写构建脚本前查一眼比凭记忆可靠。",
         "每行是 `GOOS/GOARCH` 的一个受支持组合，写构建脚本前查一眼比凭记忆可靠。"
         "框里是节选示意：前五行具体是哪些组合会随 Go 版本变化，"
         "你机器上看到的不必和它逐行相同，认准 `系统/架构` 这个格式即可。"),
    ],
}


def main():
    total, miss = 0, []
    for rel, pairs in FIXES.items():
        p = ROOT / rel
        s = p.read_text(encoding="utf-8")
        for old, new in pairs:
            if old == new:
                continue
            if old in s:
                s = s.replace(old, new, 1)
                total += 1
            elif new in s:
                pass
            else:
                miss.append((rel, old[:72]))
        p.write_text(s, encoding="utf-8")
    print("零基础走查第二批：%d 处完成" % total)
    for rel, old in miss:
        print("  ! 未命中 %s : %s" % (rel, old))


if __name__ == "__main__":
    main()
