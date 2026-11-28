---
title: 阶段六 · 服务端与数据 · 阶段导览
description: 独立交付一个生产可用的后端服务与数据访问层
---

<StageHeader stage="L6 · 服务端与数据" level="★★★ → ★★★★" time="约 505 分钟" goal="独立交付一个生产可用的后端服务与数据访问层" prereq="工程化" />

# 阶段六 · 服务端与数据

> 进入真正的服务端开发。从 net/http 的 Handler 抽象出发，把路由、中间件、REST、长连接、数据库、缓存、消息队列、搜索、认证与文件存储逐一接上，最后你能独立交付一个生产可用的后端服务与数据访问层。

## 这一阶段学完你能做什么

<CheckList id="goal-L6" title="阶段目标" :items='["不依赖框架也能写清 HTTP 服务与中间件链","能正确配置连接池、事务与 ORM","能识别并解决缓存三大经典问题","能设计 JWT / OAuth2 / RBAC 身份体系"]' />

<ConceptDiagram type="http-chain" title="阶段六 · 服务端与数据 · 一张图先看全貌" />

## 讲次安排

本阶段共 **11 讲**（第 061–071 讲），合计约 505 分钟，难度 3–4 级。

| 讲次 | 标题 | 难度 | 时长 | 核心要点 |
| --- | --- | --- | --- | --- |
| 061 | [net/http 深入：Handler、ServeMux 与中间件链](/server/net-http) | ★★★☆☆ | 45 分钟 | Handler 接口 · ServeMux 路由 · Request/ResponseWriter |
| 062 | [路由与框架：Gin / Echo / Chi](/server/web-framework) | ★★★☆☆ | 40 分钟 | 路由树与分组 · 绑定与校验 · 中间件生态 |
| 063 | [REST API 设计、校验与 OpenAPI](/server/rest-api) | ★★★☆☆ | 45 分钟 | 资源与状态码 · 幂等性 · 分页与过滤 |
| 064 | [WebSocket / SSE 与实时推送](/server/websocket) | ★★★★☆ | 45 分钟 | 协议握手 · gorilla/websocket · 心跳与断线重连 |
| 065 | [database/sql、连接池与事务](/server/database-sql) | ★★★☆☆ | 45 分钟 | 驱动与 DSN · 连接池参数 · Query/Exec 选择 |
| 066 | [GORM / sqlx / sqlc 与迁移](/server/orm) | ★★★☆☆ | 45 分钟 | 三者对比 · 模型与关联 · 预加载与 N+1 |
| 067 | [Redis 缓存：穿透 / 击穿 / 雪崩与一致性](/server/redis) | ★★★★☆ | 50 分钟 | 缓存模式 · 三大经典问题 · TTL 抖动 |
| 068 | [消息队列：Kafka / NATS / 可靠投递](/server/mq) | ★★★★☆ | 50 分钟 | 队列与发布订阅 · 分区与顺序 · 确认与重试 |
| 069 | [Elasticsearch 与倒排索引](/server/search) | ★★★★☆ | 45 分钟 | 倒排索引 · 分词与 mapping · 查询 DSL |
| 070 | [认证授权：Session / JWT / OAuth2 / RBAC](/server/auth) | ★★★★☆ | 50 分钟 | 认证与授权分离 · Session 与 JWT · 令牌刷新与吊销 |
| 071 | [文件、对象存储与断点续传](/server/file-storage) | ★★★☆☆ | 45 分钟 | io.Reader/Writer · 分块与秒传 · 对象存储直传 |

## 阶段综合：把本阶段的关键讲次装成一个能跑的服务

061–071 讲每讲都有可独立运行的 demo，但「每段能跑」不等于「能交付」。学完本阶段后必须用**一个工程**把它们装起来——这是毕业验收第 3 级到第 4 级之间必须跨过的一步，也是检验你有没有真的学会分层的地方。

### 目标目录

```text
myshop/
├── go.mod                  # 写 go 1.22（061 讲：带方法路由受 go 指令控制）
├── cmd/server/main.go      # 只做装配与优雅退出
├── internal/http/          # 061/062/063：路由、中间件、REST 与状态码
├── internal/store/         # 065/066：sql.DB 单例、事务、迁移
├── internal/cache/         # 067：空值缓存、TTL 抖动（无 Redis 时用内存替身）
├── internal/auth/          # 070：认证与授权分离、Cookie 属性
├── internal/metrics/       # 本阶段自己写的 /metrics 端点
└── internal/**/*_test.go   # 表驱动测试 + httptest
```

仓库里没有现成的 `myshop/` 骨架，请按上面的目录自己建；每讲结尾的「配套示例工程」按 `demo-NN` 分段，是为了让你看清每一段；装配时按上面的包边界重新组织，**契约保持不变**（这正是本阶段反复强调的原则）。

### 装配顺序（每步都要能跑）

1. 把 061 的路由与四类超时搬进 `cmd/server`：`go run ./cmd/server` 起服务，`curl /health` 返回 ok。
2. 接 065 的 `sql.DB`：进程级单例、启动时 `PingContext` 做探针、`/users` 能读写；`go test -vet=off ./...` 通过。
3. 接 067 的缓存层：没有 Redis 就用内存替身、接口签名不变；连发两次 `curl` 观察命中率变化。
4. 接 070 的认证：确认 401（没带身份）与 403（权限不够）不混用；HTTP 下 Cookie 不会有 `Secure`。
5. 接本阶段自己写的 `/metrics` 指标端点与优雅退出：`SIGTERM` 后在途请求能收尾，`curl /metrics` 能看到刚才的请求。
6. 收尾：`go vet ./...` 无输出、`go test -race -count=20 ./...` 无报告。

### 验收判据

不是「能编译」，而是：能说清**依赖方向单向**（cmd → http → store/cache/auth，反过来不行）、能在不改上层代码的前提下把内存缓存换成 Redis、能给出一条 `-race` 与一次 `curl` 全链路的证据。做到这三点，才算把 061–071 讲学成了一个服务，而不是三十个 demo。

<Callout type="tip" title="再往上走" text="装好这个工程后，按[从 demo 到生产](/projects/)把内存替身换成真组件并演练灰度与回滚，就接上了[毕业验收五台阶](/practice/interview)的第 4、5 级。" />

## 怎么学这一阶段

先把 net/http 手写一遍再学框架，你会更容易看懂 Gin 的中间件与 Gin 之外的选择。数据层注意连接的生命周期。

<Callout type="tip" title="第一次跑常驻服务：请开两个终端" text="本阶段及之后的示例大多是会一直运行的 HTTP / RPC 服务。启动后当前终端会被占住、不再回到命令提示符，这是正常的，不是卡死；请另开一个终端执行 curl 或客户端命令，用完在服务端终端按 Ctrl+C 停止。若启动时报 address already in use，说明上次的服务没停或端口被别的程序占了，先停掉它，或把示例里的 :8080 与命令里的地址一起改成其它端口。配套示例工程里会常驻的 demo，也可以用 timeout 20 go run ./... 让它自动退出。" />

<Callout type="tip" title="本阶段跟做约定（先读一遍，少踩很多坑）" text="本阶段的实验会用到外部组件（Redis、Kafka、Elasticsearch、数据库、Consul 等）。正文里 `redis-cli`、`kafka-consumer-groups`、`curl http://...` 这类命令需要对应服务已经启动，没有这些环境时**只读写在 OutputBox 里的输出与解释即可跳过**，不影响理解本讲原理；配套各讲 README 已把**零依赖**的 demo 排在前面；直连 Redis / Kafka / Elasticsearch 的少数 demo 被单独列在「需起服务」区，没起服务时请跳过（内容仍可读，不影响本讲主线）。命令与配置里出现的 `example.com/...`、`order-svc:6060` 等是示意模块名与虚构内网域名，本机照敲连不上属正常，练习时换成 localhost。" />

<Callout type="warn" title="最容易踩的坑" text="缓存一致性没有银弹：先明确业务能接受多长的不一致窗口，再决定是删除缓存、延迟双删还是订阅 binlog。" />

## 阶段前测（不记分，先猜再看解析）

<Predict no="L6-pre" q="sql.DB 是什么？" :options='["一个数据库连接","一个线程安全的连接池","一个 ORM 实例","一个事务对象"]' answer="1" explain="sql.DB 管理的是连接池，应当作为长生命周期对象复用，而不是每次查询都 Open。" />

## 全站学习进度

<ProgressTracker />

[← 上一阶段：阶段五 · 工程化与质量](/engineering/) · [第 061 讲开始 →](/server/net-http) · [下一阶段：阶段七 · RPC 与微服务](/microservice/)
