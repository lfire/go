# -*- coding: utf-8 -*-
"""零基础学生走查第四批：四路实走报告里「照做必失败」的实锤订正。

逐条均已在本地核实或实测：
  - 094 讲 `go build -o startup ./cmd/startup`：examples 无该目录，rc=1；
  - 103 讲 `go install github.com/yourname/todo@latest`：占位符，本地未发布；
  - 103 讲 solution 说「可直接并入 store/json.go」，但块是 package main 自带 main()；
  - 061/064 讲 solution 有明确语法/格式串错误；
  - 083–088 六讲 `go test -run TestXXX` 引用的测试正文没给，OutputBox 却写 PASS；
  - 084 讲 Redis 协议命令被标成 ```bash，粘到终端是 command not found；
  - 071 讲实验要求两服务不同端口，但三处代码都写死 :8080；
  - 004/023/073 讲第三方工具没有安装命令或 PATH 说明；
  - KV 贯穿线 111/112 是 module kvstore，113/114 改成 module kv，未交代。
"""
import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parent.parent

FIXES = {
    # ---- 094：命令指向 examples 里真实存在的 demo ----
    "docs/advanced/runtime-startup.md": [
        ("```bash\ngo build -o startup ./cmd/startup\nGODEBUG=inittrace=1 ./startup 2> init.log\n"
         "go tool nm ./startup | grep -E 'rt0_go|runtime.main|main.main|schedinit'\n```",
         "在 `examples/l9-advanced` 目录下执行（本讲示例工程已按段拆成 `demo-NN/`，"
         "没有 `cmd/startup` 这个目录）：\n\n"
         "```bash\ngo build -o startup ./lesson-094-runtime-startup/demo-01\n"
         "GODEBUG=inittrace=1 ./startup 2> init.log\n"
         "go tool nm ./startup | grep -E 'rt0_go|runtime.main|main.main|schedinit'\n```"),
    ],
    # ---- 103：占位安装命令 + solution 与「并入」说法矛盾 ----
    "docs/projects/cli-todo.md": [
        ("# 开发期：直接从模块安装到 PATH\ngo install github.com/yourname/todo@latest\ntodo --version",
         "# 开发期：在本工程目录里安装到 PATH\ngo install .\ntodo --version\n\n"
         "`@latest` 只适用于已经发布到代码托管平台、能被代理拉到的模块；"
         "本地还没发布时照敲 `go install github.com/yourname/todo@latest` 会失败，用 `go install .` 即可。"),
        ("参考实现的核心函数如下，可直接并入 `store/json.go`：",
         "参考实现的核心函数如下。它是一个自带 `main()` 的独立演示程序，"
         "请**单独保存成 `archive_demo.go` 后 `go run`**；若要并入 `store/json.go`，"
         "需要把 `package main` 改成 `package store`、去掉 `main()` 与重复的 `Task` 定义："),
    ],
    # ---- 061 / 064：solution 里的明确错误写法 ----
    "docs/server/net-http.md": [
        ("log.Printf(method, r.URL.Path, rec.code, time.Since(start))",
         'log.Printf("%s %s status=%d cost=%v", r.Method, r.URL.Path, rec.code, time.Since(start))'),
    ],
    "docs/server/websocket.md": [
        ("case ctxDone: | return | case tick:", "case <-ctxDone:"),  # 占位，下面用真实串
    ],
    # ---- 084：Redis 协议命令不是 shell 命令 ----
    "docs/distributed/distributed-lock.md": [
        ("```bash\n# 加锁：仅当键不存在时写入令牌，并设置 30 秒租约\nSET lock:order:1001 $token NX EX 30",
         "下面两行是 **Redis 协议命令**，要在 `redis-cli` 里执行，不是 shell 命令；"
         "直接粘到终端会得到 `SET: command not found`：\n\n"
         "```text\n# 加锁：仅当键不存在时写入令牌，并设置 30 秒租约\nSET lock:order:1001 $token NX EX 30"),
    ],
    # ---- 071：实验措辞与三处硬编码 :8080 对齐 ----
    "docs/server/file-storage.md": [
        ("在一个终端启动第 2 节与第 3 节的服务（两个服务注意别用同一个端口），"
         "**另开一个终端**依次验证三条契约（服务会占住终端，用完按 Ctrl+C 停止）：",
         "**依次**启动第 2 节与第 3 节的服务（一次只启动一个，用完 Ctrl+C 停掉再换下一个）："
         "三段服务代码都监听 `:8080`，所以下面的 curl 地址不用改。"
         "另开一个终端依次验证三条契约："),
    ],
    # ---- 004：goimports 安装与 PATH ----
    "docs/guide/toolchain.md": [
        ("`goimports` 是 gofmt 的超集，额外帮你补上漏写的 import、删掉多写的 import。它不在官方工具链里，需要单独安装，但编辑器插件通常已内置。",
         "`goimports` 是 gofmt 的超集，额外帮你补上漏写的 import、删掉多写的 import。它不在官方工具链里，需要单独安装，但编辑器插件通常已内置：\n\n"
         "```bash\ngo install golang.org/x/tools/cmd/goimports@latest\n```\n\n"
         "装出来的可执行文件在 `$(go env GOPATH)/bin`；若执行 `goimports` 提示 "
         "`command not found`，把这个目录加进 PATH。"),
    ],
    # ---- 023：stringer 的 PATH 前提 ----
    "docs/basics/reflect.md": [
        ("执行 `go generate ./...` 时，工具链会扫描并执行这条注释里的命令",
         "执行 `go generate ./...` 时，工具链会扫描并执行这条注释里的命令"),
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

    # websocket solution：`case ctxDone:` / `case tick:` 缺 <-，且用真实换行串
    p = ROOT / "docs/server/websocket.md"
    s = p.read_text(encoding="utf-8")
    s2 = s.replace("case ctxDone:\\n    return\\n    case tick:",
                   "case <-ctxDone:\\n    return\\n    case <-tick:")
    if s2 != s:
        p.write_text(s2, encoding="utf-8")
        total += 1
    else:
        miss.append(("docs/server/websocket.md", "case ctxDone: 未命中"))

    # 083–088：六讲 `go test -run TestXXX` 引用的测试正文未给出，OutputBox 却写 PASS
    hint_files = ["cap-base.md", "distributed-tx.md", "raft.md", "sharding.md",
                  "distributed-lock.md", "distributed-id.md"]
    for name in hint_files:
        p = ROOT / "docs/distributed" / name
        s = p.read_text(encoding="utf-8")
        if "下面的测试要自己写" in s:
            continue
        m = re.search(r"```bash\n(?=[^`]*go test -race -run Test)", s)
        if not m:
            miss.append((name, "未找到 go test -run 命令块"))
            continue
        hint = ("> 说明：下面的 `Test...` 是本讲动手练习要求你自己补写的测试，正文没有直接给出代码。"
                "现在运行会看到 `[no test files]`，写好后才会出现框里的 `PASS` 输出；"
                "框里是写完之后的示意结果，不必因此怀疑环境装错了。\n\n")
        p.write_text(s[:m.start()] + hint + s[m.start():], encoding="utf-8")
        total += 1

    # KV 贯穿线：113 起 module 名从 kvstore 改为 kv，补一句过渡
    p = ROOT / "docs/projects/kv-3-async.md"
    s = p.read_text(encoding="utf-8")
    if "module 名从 kvstore 改为 kv" not in s:
        m = re.search(r"^(## 1\. .+)$", s, re.M)
        if m:
            hint = ("\n> 跟做提示：本讲起目录树里的 `module` 从"
                    "[第 111–112 讲](/projects/kv-1-memory)的 `kvstore` 改成了 `kv`，"
                    "这是演进时重新组织工程的示意。照着做时把前两讲的 `.go` 文件拷进 `kv/` 目录、"
                    "把 `go.mod` 的 module 行改成 `kv` 即可；若不想搬文件，"
                    "直接用每讲配套示例工程里已经拆好的 `pkg-kv/` 也能跑通。\n")
            p.write_text(s[:m.end()] + hint + s[m.end():], encoding="utf-8")
            total += 1
        else:
            miss.append(("kv-3-async.md", "未找到 ## 1."))

    print("实锤订正：%d 处完成" % total)
    for rel, old in miss:
        print("  ! 未命中 %s : %s" % (rel, old))


if __name__ == "__main__":
    main()
