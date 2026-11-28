# -*- coding: utf-8 -*-
"""零基础学生走查第五批（收拢）：把四路实走报告里的共性卡点
收敛成各阶段导览的「一处通用约定」，并修剩余实锤。

不逐讲打补丁：118 讲反复出现的「命令引用未创建文件 / 第三方工具未装 /
外部服务未起 / 源码级命令没标可选 / Go 版本差异」全部由导览约定统一交代。
"""
import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parent.parent

# 各阶段导览：插到「最容易踩的坑」Callout 之前
STAGE_NOTES = {
    "core": (
        "本阶段进阶段落的源码观察命令（`go tool objdump`、`go tool nm`、`-gcflags=-m`、"
        "`sed $(go env GOROOT)/...`）都是可选的加深材料，初学可先跳过，不影响后续学习。"
        "它们给出的行号、汇编指令与寄存器名跟 Go 版本和 CPU 架构绑定：正文以 Go 1.23.8 / arm64 为基线，"
        "你的机器若是别的版本或架构，请以符号名为准、忽略具体行号与指令拼写。"
        "命令里出现的 `conv.go`、`tmpbuf.go` 等文件名，指的是把紧邻的那段代码保存成这个名字；"
        "`TestXxx` / `BenchmarkXxx` 则在配套示例工程 `examples/l3-core` 下执行。"),
    "concurrency": (
        "本阶段的 `go test -race -run=TestXxx`、`go test -bench` 命令要在配套示例工程 "
        "`examples/l4-concurrency` 目录下执行，测试代码在那里按 `case-NN/` 拆好；"
        "在空目录直接跑会得到 `matched no packages`。`SHOW_RACE=1` 是示例工程自定义的环境开关，"
        "开启后跑出 FAIL / DATA RACE 报告正是实验目的，不是环境坏了。"
        "`GODEBUG=schedtrace`、`go tool pprof -mutex` 等观察命令可选，初学先看主线结论即可。"),
    "engineering": (
        "本阶段会用到几个需要单独安装的第三方工具：`benchstat`、`stringer`、`golangci-lint`、"
        "`mockgen`。正文首次给出安装命令前，直接执行这些名字会报 command not found；"
        "按各讲末尾的安装命令装好，并确认 `$(go env GOPATH)/bin` 在 PATH 里。"
        "另外 `go build -x -work` 输出的 `WORK=` 只是打印出来的临时目录，"
        "想在后续命令里用 `$WORK` 需要自己 `export WORK=那一串路径`；"
        "源码级实验与 `go tool trace` 同属可选加深内容。"),
    "server": (
        "本阶段的实验会用到外部组件（Redis、Kafka、Elasticsearch、数据库、Consul 等）。"
        "正文里 `redis-cli`、`kafka-consumer-groups`、`curl http://...` 这类命令需要对应服务已经启动，"
        "没有这些环境时**只读写在 OutputBox 里的输出与解释即可跳过**，不影响理解本讲原理；"
        "配套示例工程用内存实现替代了它们，可以直接 `go run` / `go test -vet=off ./...`。"
        "命令与配置里出现的 `example.com/...`、`order-svc:6060` 等是示意模块名与虚构内网域名，"
        "本机照敲连不上属正常，练习时换成 localhost。"),
    "microservice": (
        "`protoc` 需要再装 `protoc-gen-go` 与 `protoc-gen-go-grpc` 两个插件，"
        "`grpcurl` 也是独立工具，且要求服务端开启反射；本机没有这些工具时，"
        "只读 OutputBox 里的生成产物与调用结果即可，不必先搭完整链路。"
        "正文与 OutputBox 里的 `example.com/...`、`:50051` 是示意模块名与端口，"
        "以你自己 `go mod init` 的名字和未被占用的端口为准。"),
    "distributed": (
        "`kubectl`、`helm`、`argocd`、`vegeta`、`jq`、`etcdctl` 与 K8s 集群、etcd 集群、"
        "Prometheus 都是生产环境示意，本机默认没有；命令里的 `prometheus:9090` 等是虚构内网域名。"
        "没有这些环境时只读 OutputBox 与解释即可，配套示例工程用内存实现替代了外部依赖。"
        "`go tool pprof -http=:8080` 会启动一个不自动退出的 web 服务，用完按 Ctrl+C 停止，"
        "端口冲突时改用 `-http=127.0.0.1:0` 让系统随机分配。"),
    "advanced": (
        "本阶段所有源码级观察命令（`go tool objdump`、`go build -gcflags`、`GODEBUG`、"
        "`go tool trace`、`go tool nm`）都是**可选**的加深实验，初学可以直接看结论与推导，"
        "跳过不影响进入 L10 实战。正文以本机 Go 1.23.8 / arm64 的 GOROOT 源码为基线："
        "先用 `go env GOROOT` 找到自己的源码目录，版本或架构不同时，"
        "请以函数/符号名为准，忽略具体行号、汇编指令与内联预算数字。"
        "命令里的 `./cmd/startup` 一类路径若是正文示意，请改用配套示例工程 `demo-NN/` 里的真实目录。"),
    "projects": (
        "十六个项目的目录树是**生产工程结构示意**：练习时直接用每讲配套示例工程 "
        "`examples/l10-projects` 的共享 module 与 `demo-NN/` 单段运行，不必自己 `go mod init`；"
        "若要独立建工程，先 `go mod init` 再用 `go install .` 安装（`@latest` 只适用于已发布模块）。"
        "代码块里的 `// 文件：xxx.go` 只表示这段代码在真实工程里归属哪个包，"
        "练习时仍按「每段独立 `go run`」处理，不要照标注塞进子目录。"
        "外部服务与供应商密钥在示例里都用 `httptest` 假实现与内存替代，不需要真实 API key 或集群；"
        "`go tool pprof -http=:8080` 等会常驻的命令用完按 Ctrl+C 停止。"),
}

# guide 页扩充已有的「进阶实验四个前提」
GUIDE_EXTRA = (
    "⑤ 正文出现的 `TestXxx` / `BenchmarkXxx` 与 `SHOW_RACE=1` 来自配套示例工程，"
    "要在 `examples/<阶段目录>` 下执行；⑥ 带 `go tool`、`-gcflags`、`GODEBUG` 的源码级观察命令"
    "都是可选加深材料，初学可跳过；⑦ 正文源码行号与汇编指令以 Go 1.23.8 / arm64 为基线，"
    "版本或架构不同时以符号名为准、忽略行号。"
)

FIXES = {
    "docs/engineering/bench-fuzz.md": [
        ("go tool benchstat old.txt new.txt",
         "benchstat old.txt new.txt"),
        ("**版本前提**：本机 Go 1.23.8（darwin/arm64），benchstat 以 `golang.org/x/perf` 的实现为准",
         "> 说明：`benchstat` 需要先用本节末尾的 `go install golang.org/x/perf/cmd/benchstat@latest` 安装。"
         "Go 1.24 起也支持把它写进 `go.mod` 的 `tool` 指令后用 `go tool benchstat` 调用，"
         "但**必须先注册**，否则会报 `no such tool \"benchstat\"`。\n\n"
         "**版本前提**：正文以 Go 1.23.8（darwin/arm64）为基线，benchstat 以 `golang.org/x/perf` 的实现为准"),
    ],
    "docs/engineering/code-style.md": [
        ("myvet -flags          # 协议探测：返回 JSON 开关列表",
         "./myvet -flags         # 协议探测：返回 JSON 开关列表（当前目录，不是 PATH 里的命令）"),
    ],
    "docs/foundation/capstone.md": [
        ("// 真实项目里 unitFactor 在 convert.go；这里放进同一段，方便整段直接运行",
         "// 真实项目里 unitFactor 在 convert.go；这里放进同一段，方便整段直接运行。"
         "// 注意：这段测试自带一份 unitFactor 定义，别和 §2 的 convert.go 同时放一个目录，"
         "// 否则会报 unitFactor redeclared；单独建个目录跑这段即可。"),
    ],
    "docs/microservice/protobuf.md": [
        ("### 3.5 可验证实验：protoc、decode_raw 与 grpcurl",
         "### 3.5 可验证实验：protoc、decode_raw 与 grpcurl\n\n"
         "> 动手前：`protoc` 需另装 `protoc-gen-go` / `protoc-gen-go-grpc` 两个插件，"
         "`grpcurl` 也是独立工具，且要求服务端开启反射。把前面的 `.proto` 保存成 `greeter.proto` 再执行；"
         "本机没有这些工具时，只读下面的 OutputBox 与逐字段解释即可，不必先搭完整链路。"),
    ],
    "docs/guide/index.md": [
        ("④ `go install` 装出来的可执行文件放在 `$(go env GOPATH)/bin`，"
         "若提示 command not found，把该目录加进 PATH。\" />",
         "④ `go install` 装出来的可执行文件放在 `$(go env GOPATH)/bin`，"
         "若提示 command not found，把该目录加进 PATH。" + GUIDE_EXTRA + "\" />"),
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

    # 各阶段导览插通用约定
    for d, text in STAGE_NOTES.items():
        p = ROOT / "docs" / d / "index.md"
        s = p.read_text(encoding="utf-8")
        if "跟做约定" in s:
            continue
        marker = '<Callout type="warn" title="最容易踩的坑"'
        if marker not in s:
            miss.append((d, "未找到最容易踩的坑 Callout"))
            continue
        callout = (
            '<Callout type="tip" title="本阶段跟做约定（先读一遍，少踩很多坑）" '
            'text="' + text + '" />\n\n')
        p.write_text(s.replace(marker, callout + marker, 1), encoding="utf-8")
        total += 1

    # 032 / 034 补进阶选读标注（其余 L3 讲次已有）
    advanced = (
        '<Callout type="note" title="进阶选读 · 首次学习可跳过" '
        'text="本段沿运行时/编译器源码做推导，属于加深理解的可选层。'
        '第一次学建议先掌握本讲主线与可运行结论，遇到尚未讲过的源码术语不必停下，'
        '学完对应讲次再回看，不影响后续理解。" />')
    for name in ("allocator.md", "defer-internals.md"):
        p = ROOT / "docs/core" / name
        s = p.read_text(encoding="utf-8")
        if "进阶选读" in s:
            continue
        m = re.search(r"^(### 推导链：[^\n]+)$", s, re.M)
        if m:
            p.write_text(s[:m.end()] + "\n\n" + advanced + s[m.end():], encoding="utf-8")
            total += 1
        else:
            miss.append((name, "未找到推导链标题"))

    print("通用约定与剩余实锤：%d 处完成" % total)
    for rel, old in miss:
        print("  ! 未命中 %s : %s" % (rel, old))


if __name__ == "__main__":
    main()
