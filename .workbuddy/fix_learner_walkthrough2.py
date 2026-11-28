# -*- coding: utf-8 -*-
"""零基础学生走查第二批：第一次遇到「常驻服务」的动手指引。

实测/核查发现：061、062、070、071 等讲的实验都写「启动…服务」后直接给 curl，
但全站没有一处告诉新手：
  - 服务会一直占住终端，不会回到命令提示符（不是卡死）；
  - 客户端命令要在另一个终端执行；
  - 用完按 Ctrl+C 停止，端口被占用怎么办。
服务端阶段导览、微服务/实战阶段导览也都没有相关说明。

修法：在 L6 阶段导览立一条通用约定（覆盖整个服务端及之后阶段），
在四讲第一次动手处补具体指引，并在 L7/L8/L10 导览放一句回指。
"""
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent

CONVENTION = (
    '<Callout type="tip" title="第一次跑常驻服务：请开两个终端" '
    'text="本阶段及之后的示例大多是会一直运行的 HTTP / RPC 服务。'
    '启动后当前终端会被占住、不再回到命令提示符，这是正常的，不是卡死；'
    '请另开一个终端执行 curl 或客户端命令，用完在服务端终端按 Ctrl+C 停止。'
    '若启动时报 address already in use，说明上次的服务没停或端口被别的程序占了，'
    '先停掉它，或把示例里的 :8080 与命令里的地址一起改成其它端口。'
    '配套示例工程里会常驻的 demo，也可以用 timeout 20 go run ./... 让它自动退出。" />'
)

REF_LINK = (
    "> 动手约定沿用[阶段六导览](/server/)里的「两个终端」："
    "服务启动后会占住当前终端，客户端命令请在另一个终端执行，用完按 Ctrl+C 停止。\n\n"
)

FIXES = {
    "docs/server/index.md": [
        ("先把 net/http 手写一遍再学框架，你会更容易看懂 Gin 的中间件与 Gin 之外的选择。数据层注意连接的生命周期。",
         "先把 net/http 手写一遍再学框架，你会更容易看懂 Gin 的中间件与 Gin 之外的选择。数据层注意连接的生命周期。\n\n"
         + CONVENTION),
    ],
    "docs/microservice/index.md": [
        ("## 怎么学这一阶段\n", "## 怎么学这一阶段\n\n" + REF_LINK),
    ],
    "docs/distributed/index.md": [
        ("## 怎么学这一阶段\n", "## 怎么学这一阶段\n\n" + REF_LINK),
    ],
    "docs/projects/index.md": [
        ("## 怎么学这一阶段\n", "## 怎么学这一阶段\n\n" + REF_LINK),
    ],
    # 四讲第一次动手处：明确指出要另开终端
    "docs/server/net-http.md": [
        ("启动第 4 节那个带超时的服务，把同一个 URL 写两次，curl 会在一条命令里串行发两个请求：",
         "把第 4 节那个带超时的服务保存成 `main.go`，在一个终端用 `go run main.go` 启动"
         "（它会一直占住终端，属正常现象），**另开一个终端**执行下面的 curl；"
         "它把同一个 URL 写两次，会在一条命令里串行发两个请求，用完在服务端终端按 Ctrl+C 停止："),
    ],
    "docs/server/web-framework.md": [
        ("启动第 2 节的 Chi 服务（或任一 Go 1.22 `ServeMux` 服务），分别发合法与非法方法的请求：",
         "在一个终端启动第 2 节的 Chi 服务（或任一 Go 1.22 `ServeMux` 服务），"
         "**另开一个终端**分别发合法与非法方法的请求（服务会占住终端，用完按 Ctrl+C 停止）："),
    ],
    "docs/server/auth.md": [
        ("启动第 2 节的 Session 服务，依次发三条请求：",
         "在一个终端启动第 2 节的 Session 服务，**另开一个终端**依次发三条请求"
         "（服务会占住终端，用完按 Ctrl+C 停止）："),
    ],
    "docs/server/file-storage.md": [
        ("启动第 2 节与第 3 节的服务，依次验证三条契约：",
         "在一个终端启动第 2 节与第 3 节的服务（两个服务注意别用同一个端口），"
         "**另开一个终端**依次验证三条契约（服务会占住终端，用完按 Ctrl+C 停止）："),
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
    print("常驻服务指引修复：%d 处完成" % total)
    for rel, old in miss:
        print("  ! 未命中 %s : %s" % (rel, old))


if __name__ == "__main__":
    main()
