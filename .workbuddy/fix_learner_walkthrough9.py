# -*- coding: utf-8 -*-
"""通读 061–080 后的订正：OutputBox 与代码实测不符 + 命令依赖缺失。

学习者用 httptest 实测复现：061 的 POST 因无方法兜底返回 404 而非 405；
070 在 HTTP 下 Cookie 没有 Secure、不带 Cookie 访问 /admin 是 401 而非 403。
"""
import json
import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parent.parent
SPEC = json.loads((ROOT / ".workbuddy" / "course-spec.json").read_text(encoding="utf-8"))
BY = {l["num"]: l for l in SPEC["lessons"]}

FIXES = {
    # --- 061：兜底不带方法会吃掉 405，改成 GET / 让教学示例成立 ---
    "docs/server/net-http.md": [
        ('\tmux.HandleFunc("/", func(w http.ResponseWriter, r *http.Request) {\n'
         '\t\thttp.NotFound(w, r)\n\t})',
         '\t// 兜底也要写上方法：不带方法的 "/" 会匹配任意方法，把 POST /hello/gopher\n'
         '\t// 一起吃掉、只回 404，就看不到 405 与 Allow 头了。\n'
         '\tmux.HandleFunc("GET /", func(w http.ResponseWriter, r *http.Request) {\n'
         '\t\thttp.NotFound(w, r)\n\t})'),
    ],
    # --- 070：HTTP 下 r.TLS==nil 无 Secure；不带 Cookie 的 /admin 是 401 ---
    "docs/server/auth.md": [
        ('output="POST /login → 204 No Content\\nSet-Cookie: sid=...; Path=/; HttpOnly; Secure; SameSite=Lax\\n'
         'GET /me 无 Cookie → 401 Unauthorized\\nGET /admin 普通角色 → 403 Forbidden" '
         'note="204 表示登录成功且无响应体；三个头各挡一类攻击"',
         'output="POST /login → 204 No Content\\nSet-Cookie: sid=...; Path=/; HttpOnly; SameSite=Lax\\n'
         'GET /me 无 Cookie → 401 Unauthorized\\n'
         'GET /admin 不带 Cookie → 401 Unauthorized（带普通用户 Cookie 才是 403）" '
         'note="示例走 HTTP，r.TLS 为 nil，所以 Set-Cookie 没有 Secure；生产 HTTPS 下才会有。'
         '401 是没带身份，403 是身份有效但角色不够"'),
        ("把 `Secure` 去掉再在 HTTP 下抓包，会看到 Cookie 以明文出现在链路上，这条属性的作用就无需记忆了。",
         "代码里写的是 `Secure: r.TLS != nil`：本讲实验走 HTTP，所以抓包看到的 Cookie 没有 Secure 属性；"
         "把服务换成 HTTPS（或临时把该字段改成 true）再抓包，才看得到它只在加密链路上发送。"
         "另外 `/admin` 不带 Cookie 时会被认证中间件先拦下返回 401，要先登录拿到 Cookie、"
         "再换普通角色的会话访问才会得到 403——这正是 401 与 403 不能互换的现场证据。"),
    ],
    # --- 064：101 与 CheckOrigin 白名单、/ws 与 /events 两个服务 ---
    "docs/server/websocket.md": [
        ('note="101 之后不再有 HTTP 头；SSE 以空行分隔事件，冒号行是心跳注释"',
         'note="这是两段独立示例的拼接示意：/ws 的 WebSocket 服务与 /events 的 SSE 服务是两个 package main、'
         '各自占用 8080，不能对同一进程同时发这两条 curl。另外 /ws 配了 CheckOrigin 白名单，'
         'curl 必须带 -H \'Origin: http://localhost:5173\' 才能握手成功，否则先得到 403。"'),
    ],
    # --- 062：Chi 尾斜杠 ---
    "docs/server/web-framework.md": [
        ('note="路由参数是字符串，转成业务类型时的错误必须自己处理，框架不会替你兜底"',
         'note="路由参数是字符串，转成业务类型时的错误必须自己处理，框架不会替你兜底。'
         '注意 r.Route 里的 r.Get(\\"/\\", ...) 对应的是带尾斜杠的路径；'
         '若你的框架没开尾斜杠自动重定向，请求 /v1/users（无斜杠）可能拿到 404，'
         '按本讲注册的路径写成 /v1/users/ 即可。"'),
    ],
    # --- 065：sqlite3 CLI 命令与 DSN / 表结构不符 ---
    "docs/server/database-sql.md": [
        ("**实验一：EXPLAIN QUERY PLAN 看索引与占位符。** 用第 2 节的 SQLite 库，对比加索引前后同一个查询的执行计划：",
         "**实验一：EXPLAIN QUERY PLAN 看索引与占位符。** 下面的命令需要本机另装 `sqlite3` 命令行工具"
         "（正文用的是纯 Go 驱动，`sql.Open` 本身不需要它）；没有 CLI 时直接读 OutputBox 与解释即可。"
         "库文件名要与正文第 3 节的 DSN 一致（那里 `users` 表才有 `email` 列），"
         "别用第 2 节的 `demo01.db`——它只有 id/name/age 三列，下面的 `email` 条件会报「no such column」："),
        ('sqlite3 app.db "EXPLAIN QUERY PLAN SELECT * FROM users WHERE email = \'a@b.com\';"\n'
         'sqlite3 app.db "CREATE INDEX IF NOT EXISTS idx_users_email ON users(email);"\n'
         'sqlite3 app.db "EXPLAIN QUERY PLAN SELECT * FROM users WHERE email = \'a@b.com\';"',
         'sqlite3 demo03.db "EXPLAIN QUERY PLAN SELECT * FROM users WHERE email = \'a@b.com\';"\n'
         'sqlite3 demo03.db "CREATE INDEX IF NOT EXISTS idx_users_email ON users(email);"\n'
         'sqlite3 demo03.db "EXPLAIN QUERY PLAN SELECT * FROM users WHERE email = \'a@b.com\';"'),
    ],
    # --- 067：主示例没 Redis 直接 log.Fatal，补安装/启动/没环境怎么办 ---
    "docs/server/redis.md": [
        ("\trdb = redis.NewClient(&redis.Options{Addr: \"127.0.0.1:6379\", DB: 0})",
         "\t// 这一段需要本机有 Redis 在 127.0.0.1:6379 运行：\n"
         "\t//   macOS: brew install redis && redis-server\n"
         "\t//   Ubuntu: sudo apt install redis-server && redis-server\n"
         "\t//   Docker: docker run -p 6379:6379 redis:7\n"
         "\t// 没有 Redis 时 Ping 会失败并 log.Fatal 退出；此时请跳过本段，\n"
         "\t// 直接看本讲第 2 节的「单飞重建」与实验二的纯 Go 测试（零外部依赖）。\n"
         "\trdb = redis.NewClient(&redis.Options{Addr: \"127.0.0.1:6379\", DB: 0})"),
    ],
    # --- 076：./greeter 二进制不存在 ---
    "docs/microservice/load-balance.md": [
        ("# 本地起 3 个实例\nfor p in 9001 9002 9003; do ./greeter -port \"$p\" & done",
         "# 这两个二进制需要先自己构建（examples 里没有现成的 ./greeter / ./client）：\n"
         "#   go build -o greeter ./lesson-076-load-balance/demo-01\n"
         "#   go build -o client  ./lesson-076-load-balance/demo-02\n"
         "# 本地起 3 个实例（需自备上面两个二进制）\n"
         "for p in 9001 9002 9003; do ./greeter -port \"$p\" & done"),
    ],
    # --- 066：gorm 的 CGO 驱动差异 ---
    "docs/server/orm.md": [
        ("先看 GORM 的写法", "先看 GORM 的写法"),
    ],
}

# 实验命令是「生产示意、正文没给对应路由代码」的讲次，统一加说明
DEMO_HINT = {
    "docs/server/file-storage.md": ("另开一个终端依次验证三条契约：",
        "（下面的 curl 路由是生产接口示意，正文第 2/3 节给的是核心实现片段，"
        "完整可运行的 HTTP 装配见配套示例工程；没有现成服务时先读 OutputBox 即可。）另开一个终端依次验证三条契约："),
    "docs/microservice/config-center.md": ("curl -s 'http://localhost:8080/config?dataId=order&version=5' --max-time 30",
        "# 需先启动本讲第 2 节的长轮询服务（会占住终端，另开一个终端执行下面这条）\n"
        "curl -s 'http://localhost:8080/config?dataId=order&version=5' --max-time 30"),
    "docs/microservice/gateway.md": ("限流是否真的生效，用 curl 看状态码最直接。容量 3、每秒补 2 个令牌时连续快速请求：",
        "限流是否真的生效，用 curl 看状态码最直接（下面的循环针对一个已把令牌桶接进网关的服务，"
        "正文只给了令牌桶实现，完整装配需自己接上；没有现成服务时先看 OutputBox）："
        "容量 3、每秒补 2 个令牌时连续快速请求："),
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

    for rel, (old, new) in DEMO_HINT.items():
        p = ROOT / rel
        s = p.read_text(encoding="utf-8")
        if old in s:
            p.write_text(s.replace(old, new, 1), encoding="utf-8")
            total += 1
        elif new not in s:
            miss.append((rel, old[:60]))

    # 063/067/068/069 的实验前补「常驻服务」提示（L6 导览已有约定，逐讲再点一次）
    short = ("> 动手约定：服务启动后会占住当前终端，客户端命令请另开一个终端执行，"
             "用完按 Ctrl+C 停止；端口被占用时按[阶段六导览](/server/)里的办法改端口。\n\n")
    for num in (63, 67, 68, 69):
        f = ROOT / BY[num]["file"]
        s = f.read_text(encoding="utf-8")
        if "动手约定：服务启动后会占住当前终端" in s:
            continue
        m = re.search(r"^```bash$", s, re.M)
        if m:
            f.write_text(s[:m.start()] + short + s[m.start():], encoding="utf-8")
            total += 1
        else:
            miss.append((f.name, "未找到 bash 块"))

    print("061–080 订正：%d 处完成" % total)
    for rel, old in miss:
        print("  ! 未命中 %s : %s" % (rel, old))


if __name__ == "__main__":
    main()
