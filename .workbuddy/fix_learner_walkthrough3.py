# -*- coding: utf-8 -*-
"""零基础学生走查第三批：README 命令必失败、交叉编译命令在 macOS 报错。

实测：
  - stage/lesson/总 README 的 `go test ./...` 会被刻意错误示范的 vet 告警打断
    （`go test -vet=off ./...` 才通过），但命令块里写的是不带 -vet=off 的版本；
  - lesson README 的「运行」只列 demos[:4]，实际有 5–9 个 demo（45 个讲次受影响）；
  - 007 讲 `GOARCH=386 go build` 在 darwin 上报 unsupported GOOS/GOARCH pair darwin/386，
    需补 `GOOS=linux`；且正文没说把代码保存成 `size.go`。

改生成模板一次覆盖全站 README；另在导学首页补两条通用约定与进阶实验前提。
"""
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent

FIXES = {
    ".workbuddy/gen_examples.py": [
        ('"```bash", f"cd examples/{sd}", "go build ./...", "go test ./...", "```", "",',
         '"```bash", f"cd examples/{sd}", "go build ./...", "go test -vet=off ./...", "```", "",\n'
         '            "> 少数 `demo-NN/` 是章节里刻意演示错误写法的教学片段，`go vet` 会告警；'
         '批量验证请用 `-vet=off`，单个 demo 仍可直接 `go run`。", "",'),
        ("for _, name in demos[:4]:", "for _, name in demos:"),
        ('lines.append(f"go test ./{ld}/...")', 'lines.append(f"go test -vet=off ./{ld}/...")'),
        ('"cd go/examples/<阶段目录>", "go build ./...", "go test ./...",',
         '"cd go/examples/<阶段目录>", "go build ./...", "go test -vet=off ./...",'),
    ],
    "docs/foundation/numeric.md": [
        ("```bash\nGOARCH=386 go build -o demo-386 size.go\nGOARCH=amd64 go build -o demo-64 size.go\nls -l demo-386 demo-64\n```",
         "先把本讲第一段代码保存成 `size.go`。注意 `darwin` 不支持 386 目标，"
         "两条命令都要显式带上 `GOOS=linux`；这样两个产物只差 `GOARCH`，对比才干净：\n\n"
         "```bash\nGOOS=linux GOARCH=386 go build -o demo-386 size.go\n"
         "GOOS=linux GOARCH=amd64 go build -o demo-64 size.go\nls -l demo-386 demo-64\n```"),
        ("两个文件都能生成、体积却不同，原因是 `GOARCH` 改变了生成的机器指令，也改变了 `int` 的宽度。",
         "两个文件都能生成、体积却不同，原因是 `GOARCH` 改变了生成的机器指令，也改变了 `int` 的宽度。"
         "（这两个是 Linux 二进制，在本机只看体积、不执行；若你在 Linux 上学习，"
         "可以直接运行它们对比 `strconv.IntSize` 的输出。）"),
    ],
    "docs/guide/index.md": [
        ("<Callout type=\"tip\" title=\"一讲里出现好几段代码，怎么保存？\"",
         "<Callout type=\"tip\" title=\"命令里的 xxx.go 从哪来？\" "
         "text=\"正文命令中出现 `main.go`、`size.go`、`race_test.go` 这类文件名时，"
         "指的是把紧邻的那段代码保存成这个名字的文件；若正文没有特别指定文件名，"
         "就统一保存成 `main.go`。每讲末尾的配套示例工程已经按段拆好目录，"
         "照它的结构跑最不容易出错。\" />\n\n"
         "<Callout type=\"warn\" title=\"进阶实验的四个前提（初学可先看结论）\" "
         "text=\"① 交叉编译的 `GOOS` 与 `GOARCH` 要成对设置，某些组合不存在（如 darwin/386），"
         "遇到 unsupported pair 就换一个受支持的 GOOS；② `GOTOOLCHAIN=go1.xx` 可能联网下载工具链，"
         "离线环境不要照抄；③ `grep`、`sed`、`head`、`python3` 是 shell 工具，不是 Go 命令，"
         "Windows 下需要对应的替代写法；④ `go install` 装出来的可执行文件放在 `$(go env GOPATH)/bin`，"
         "若提示 command not found，把该目录加进 PATH。\" />\n\n"
         "<Callout type=\"tip\" title=\"一讲里出现好几段代码，怎么保存？\""),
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
    print("README/交叉编译修复：%d 处完成" % total)
    for rel, old in miss:
        print("  ! 未命中 %s : %s" % (rel, old))


if __name__ == "__main__":
    main()
