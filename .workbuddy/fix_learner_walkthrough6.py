# -*- coding: utf-8 -*-
"""零基础学生走查收尾：三处「命令块里混了非 shell 内容 / 缺 PATH 说明」。"""
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent

FIXES = {
    "docs/basics/reflect.md": [
        ("go install golang.org/x/tools/cmd/stringer@latest\ngo generate ./...",
         "go install golang.org/x/tools/cmd/stringer@latest\ngo generate ./...\n\n"
         "若第二步报 `exec: \"stringer\": executable file not found in $PATH`，"
         "说明 `$(go env GOPATH)/bin` 不在 PATH 里：把它加进 PATH 再执行一次即可。"),
    ],
    "docs/engineering/profiling.md": [
        ("go tool pprof cpu.pprof\n(pprof) top\n(pprof) list hot",
         "go tool pprof cpu.pprof\n"
         "# 上面这条会进入 (pprof) 交互提示符；top 与 list hot 是在该提示符里输入的"
         "子命令，不是 shell 命令，别直接粘到终端"),
        ("一组可以直接照抄的命令：",
         "一组可以直接照抄的命令（下面 `:6060` 的端点需要先启动带 `net/http/pprof` 的服务；"
         "`-http=:8081` 会打开一个不自动退出的网页，用完按 Ctrl+C 停止）："),
    ],
    "docs/advanced/runtime-startup.md": [
        ("init github.com/me/startup/internal/config @0.15 ms, 0.21 ms clock, 120 bytes, 3 allocs",
         "init github.com/me/startup/internal/config @0.15 ms, 0.21 ms clock, 120 bytes, 3 allocs"),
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

    # 094：说明 OutputBox 里的模块名是示意
    p = ROOT / "docs/advanced/runtime-startup.md"
    s = p.read_text(encoding="utf-8")
    if "模块名是示意" not in s:
        anchor = "```text\ninit github.com/me/startup/internal/config"
        hint = ("下面这段是 `GODEBUG=inittrace=1` 的**示意输出**："
                "`github.com/me/startup` 只是示例模块名，你机器上显示的是自己 `go.mod` 里的模块路径，"
                "包名、耗时与分配数也会随版本变化，读结构即可，不必逐字对上。\n\n")
        if anchor in s:
            p.write_text(s.replace(anchor, hint + anchor, 1), encoding="utf-8")
            total += 1
        else:
            miss.append(("runtime-startup.md", "示意输出块未命中"))

    print("收尾小修：%d 处完成" % total)
    for rel, old in miss:
        print("  ! 未命中 %s : %s" % (rel, old))


if __name__ == "__main__":
    main()
