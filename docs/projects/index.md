---
title: 阶段十 · 工程实战 · 阶段导览
description: 把前十个阶段的知识在 10 类真实场景中反复用熟
---

<StageHeader stage="L10 · 工程实战" level="★ → ★★★★★" time="约 1070 分钟" goal="把前十个阶段的知识在 10 类真实场景中反复用熟" prereq="资深进阶" />

# 阶段十 · 工程实战

> 知识不用就会忘。这一阶段把前十个阶段的能力放进 10 类真实工程场景里反复使用：从 CLI 与代码生成器，到网络服务、数据管道、并发系统、存储中间件、微服务、云原生与 AI 工程。难度按 ★ 到 ★★★★★ 递进，其中 KV Server 是一条贯穿 4 讲的演进线，同一个系统从内存版一路长到分片复制与 Raft。

## 这一阶段学完你能做什么

<CheckList id="goal-L10" title="阶段目标" :items='["能独立完成从需求、设计、编码到压测的完整项目","能对比同一问题的多种架构并说明取舍","能把并发、错误、可观测性等能力组合使用","能形成可展示、可复盘的作品集"]' />

<ConceptDiagram type="architecture-layer" title="阶段十 · 工程实战 · 一张图先看全貌" />

## 讲次安排

本阶段共 **16 讲**（第 103–118 讲），合计约 1070 分钟，难度 1–5 级。

| 讲次 | 标题 | 难度 | 时长 | 核心要点 |
| --- | --- | --- | --- | --- |
| 103 | [实战 01 · 待办清单 CLI](/projects/cli-todo) | ★★☆☆☆ | 90 分钟 | cobra 命令树 · JSON 持久化 · 错误与退出码 |
| 104 | [实战 02 · protoc 插件与代码生成器](/projects/cli-codegen) | ★★★☆☆ | 60 分钟 | protoreflect · text/template · go/ast 解析 |
| 105 | [实战 03 · 短链服务](/projects/net-shortlink) | ★★☆☆☆ | 55 分钟 | 发号与 Base62 · 缓存与 301/302 · 防刷与过期 |
| 106 | [实战 04 · 图片服务与对象存储](/projects/net-image-server) | ★★★☆☆ | 60 分钟 | multipart 与流式读 · 图片处理 · ETag 与缓存 |
| 107 | [实战 05 · 日志分析 ETL 管道](/projects/data-log-etl) | ★★★☆☆ | 60 分钟 | 逐行读取与解析 · 扇出扇入聚合 · 错误与重试 |
| 108 | [实战 06 · CSV / SQL 查询工具](/projects/data-sql-tool) | ★★☆☆☆ | 55 分钟 | 表达式与 AST · 执行计划 · 多数据源适配 |
| 109 | [实战 07 · 并发爬虫：单机 → 并发 → 分布式](/projects/concurrent-crawler) | ★★★★☆ | 70 分钟 | 单线程版 · worker pool 并发版 · 去重与限速 |
| 110 | [实战 08 · 分布式任务调度系统](/projects/concurrent-scheduler) | ★★★★☆ | 70 分钟 | 任务模型与 cron · etcd 选主 · 租约与故障转移 |
| 111 | [实战 09 · KV 贯穿线 ① 内存版与接口抽象](/projects/kv-1-memory) | ★★☆☆☆ | 55 分钟 | Command 与 Storage 接口 · 内存实现 · 错误模型 |
| 112 | [实战 10 · KV 贯穿线 ② TCP 协议帧与网络层](/projects/kv-2-network) | ★★★☆☆ | 60 分钟 | 协议帧设计 · 粘包与编解码 · 连接管理 |
| 113 | [实战 11 · KV 贯穿线 ③ WAL、持久化与并发控制](/projects/kv-3-async) | ★★★★☆ | 70 分钟 | WAL 追加写 · 崩溃恢复 · 锁分片 |
| 114 | [实战 12 · KV 贯穿线 ④ 分片、复制与 Raft](/projects/kv-4-distributed) | ★★★★★ | 90 分钟 | 分片路由 · 副本复制 · Raft 集成 |
| 115 | [实战 13 · 电商微服务系统](/projects/micro-ecommerce) | ★★★★☆ | 90 分钟 | 服务拆分与契约 · 用户/商品/订单/库存 · gRPC + HTTP 网关 |
| 116 | [实战 14 · 秒杀与高并发库存](/projects/micro-seckill) | ★★★★★ | 80 分钟 | 流量削峰 · 预扣减与最终一致 · 限流与排队 |
| 117 | [实战 15 · Kubernetes Operator 与可观测平台](/projects/cloud-operator) | ★★★★☆ | 75 分钟 | CRD 与控制器 · Reconcile 循环 · 指标与日志聚合 |
| 118 | [实战 16 · LLM 网关与流式推理管道](/projects/ai-gateway) | ★★★★☆ | 70 分钟 | 多供应商适配 · SSE 流式转发 · 令牌与限流 |

## 十六讲的四条主线（别把它们当成同一条直线）

L10 不是一条一路加难度的线，而是四条不同目的的线，看懂分组就不奇怪「为什么 115 讲忽然换主题」：

| 分组 | 讲次 | 目的 |
| --- | --- | --- |
| 独立工具与数据任务 | 103–110 | 每个项目练一类交付能力：CLI、代码生成、短链、图片服务、ETL、SQL 工具、爬虫、调度 |
| **KV 贯穿线** | 111–114 | 同一个 `Command` / `Storage` 契约，逐讲加网络层、WAL 与恢复、分片/副本/Raft，体会架构怎么被需求逼出来 |
| 业务系统 | 115–116 | 电商微服务（跨服务一致性）→ 秒杀（瞬时热点与削峰），后者是前者的压力延伸 |
| 平台与网关 | 117–118 | Operator（声明式控制面）与 LLM 网关（流式长连接），各自收束一类平台能力 |

**关于 KV 贯穿线的跟做**：正文目录树展示的是「从上一讲搬文件继续演进」的推演，但 `examples/l10-projects/lesson-111~114-*` 每一讲都自带**自洽可跑**的 `pkg-kv/` 工程。练习时不必真的手动拷文件、改 module 名；按每讲 README 里写全的目录名（例如 `go test -vet=off ./lesson-113-kv-3-async/...`）跑通即可——别用 `lesson-NNN-*` 这种通配符，zsh 下不会展开成多个目录，正文的目录树用来理解演进，不是必须照做的操作步骤。

## 从 demo 到生产：把 fake 换成真组件

十六个项目都能用内存实现、fake 服务与 `httptest` 跑通，这是刻意的教学选择：让你在没有集群、没有云账号、没有供应商密钥的条件下，先把**契约、失败路径与架构推演**学明白。但「跑通 demo」和「交付生产」之间还隔着一层装配。这一节就是那层桥——学完 118 讲后按它做一遍，才算把知识真正用起来。

### 替换清单

| 教程里的替身 | 生产对应 | 最小可复现的起法 | 换掉后必须重新验证什么 |
| --- | --- | --- | --- |
| 内存 map / `memStore` | Redis | `docker run -d -p 6379:6379 redis:7` | 连接池、超时、TTL 抖动、穿透/击穿/雪崩（067） |
| 本地 JSON 文件 / SQLite | PostgreSQL / MySQL | `docker run -d -e POSTGRES_PASSWORD=dev -p 5432:5432 postgres:16` | DSN、连接池四参数、事务隔离、迁移回滚（065/066） |
| 内存 Broker / channel | Kafka / NATS | 单节点 Redpanda 起在 `:9092` | 分区顺序、确认与重试、死信与重复投递（068） |
| `fakeCluster` / 内存 etcd | 真 etcd / K8s | `kind create cluster` 或 `minikube start`；`etcdctl endpoint status` | 选主、租约、脑裂、Controller 的 Reconcile 与 Finalizer（088/110/117） |
| `httptest` 假上游 | 真供应商 API | 密钥用环境变量注入，绝不写进代码或提交 | SSE 逐帧、双超时、流中途重试禁区、成本与 TTFT 对账（118） |
| 内存版令牌桶 | 网关限流 + Redis 计数 | 起两个网关实例共享一个 Redis | 多实例一致、突发与配额、限流返回码（079/116） |

命令里的端口、镜像版本与凭证都是**本地开发用示例**，照抄前先确认端口没被占用；生产环境请换成自己的配置中心与密钥管理，不要用 `dev` 这样的口令。

### 上线前演练清单（每条都有命令、预期结果与判据）

下面以你自己做的短链服务为例，把 `127.0.0.1:18081` 换成实际端口。**不要只读，逐条跑一遍**。

1. **失败路径复现**：断网/超时用 `curl --max-time 1 http://127.0.0.1:18081/health` 在下游停掉时验证；进程被杀就 `kill` 后立刻重启，再 `curl -i /x` 应仍返回 302（验证落盘）；重复请求连发两次同样的 POST，映射不应产生两条。**判据**：每条失败都有一条结构化日志 + 一个可判定的错误码，没有 panic、没有静默成功。
2. **压测并判定显著性**：`go test -run=^$ -bench=BenchmarkGet -benchtime=200x -benchmem ./... > old.txt` 取基线，只改一处实现后重跑 `> new.txt`，再 `benchstat old.txt new.txt`。**预期输出**：`ns/op`、`B/op`、`allocs/op` 三列加 p 值。**判据**：p 值显著且 delta 方向符合预期才能写「有收益」，否则结论必须写「无显著差异」。
3. **可观测闭环**：`curl /metrics` 里 `reads / cache_hits / writes` 随请求增长；发起一次请求后，指标、结构化日志、链路追踪三处都能用同一个 request id 找到它。**判据**：三处都能定位同一次请求，缺一处就回去补。
4. **灰度与回滚**：`cp app_old app_new` 备好新旧两套二进制，`STORE_PATH=... ./app_new &` 起新版并 `curl -s -o /dev/null -w '%{http_code}\n' 'http://127.0.0.1:18081/x'`，`kill "$PID" && wait "$PID"` 后换 `./app_old &` 再 curl 一次；两次都应 302。完整可复制命令与 `runbook.md` 见[毕业任务里程碑 5](/practice/interview)。**判据**：回滚不需要改数据结构、不需要迁移；双写校验一旦出现不一致就立即停止放量（101 讲）。
5. **故障演练与复盘**：kill 一个实例后 `curl` 仍能读；注入延迟或制造分区后观察是否按设计收敛。写下一页复盘：现象 / 判据 / 根因 / 修复 / 防复发——`POSTMORTEM.md` 的可复制模板见[毕业任务](/practice/interview)。**判据**：能说清「系统为什么按设计收敛」，而不只是「重启就好了」。

<Callout type="tip" title="哪些替身可以一直留着" text="单元测试里的 httptest、内存存储、fake 上游可以永久保留——它们让测试快且确定。真正需要换成真环境的只有三处：跨进程一致性（etcd/数据库）、多实例共享状态（Redis）、以及外部 API 的真实延迟与计费。先把这三处换掉并演练，就能覆盖绝大多数生产差异，不必一上来搭完整集群。" />

## 怎么学这一阶段

> 动手约定沿用[阶段六导览](/server/)里的「两个终端」：服务启动后会占住当前终端，客户端命令请在另一个终端执行，用完按 Ctrl+C 停止。


不要照抄代码。每个项目先自己写一版设计（接口、数据结构、失败路径），再对照教程里的实现找差异，收获最大。

<Callout type="tip" title="本阶段跟做约定（先读一遍，少踩很多坑）" text="十六个项目的目录树是**生产工程结构示意**：练习时直接用每讲配套示例工程 `examples/l10-projects` 的共享 module 与 `demo-NN/` 单段运行，不必自己 `go mod init`；若要独立建工程，先 `go mod init` 再用 `go install .` 安装（`@latest` 只适用于已发布模块）。代码块里的 `// 文件：xxx.go` 只表示这段代码在真实工程里归属哪个包，练习时仍按「每段独立 `go run`」处理，不要照标注塞进子目录。外部服务与供应商密钥在示例里都用 `httptest` 假实现与内存替代，不需要真实 API key 或集群；`go tool pprof -http=:8080` 等会常驻的命令用完按 Ctrl+C 停止。" />

<Callout type="warn" title="最容易踩的坑" text="项目页给的是架构蓝图与关键实现，真正的成长来自自己补全边界条件、写测试、做压测并复盘。" />

## 阶段前测（不记分，先猜再看解析）

<Predict no="L10-pre" q="把一个单机 KV 演进成分布式 KV，最先应该明确的是？" :options='["用哪个 Web 框架","一致性与可用性的目标，以及失败模型","日志用什么颜色","是否使用泛型"]' answer="1" explain="分布式系统的设计起点是失败模型与一致性目标，它决定了复制、分片、冲突处理等所有后续选择。" />

## 全站学习进度

<ProgressTracker />

[← 上一阶段：阶段九 · 资深进阶与源码](/advanced/) · [第 103 讲开始 →](/projects/cli-todo)

## 场景地图：分类 × 难度

<ScenarioMatrix />

## KV Server 贯穿线

同一套存储系统连着 4 讲逐步长大，用来体会「架构是被需求逼出来的」：

<FlowTimeline direction="vertical" :steps='[{"title":"① 内存版与接口抽象","desc":"先定义 Command 与 Storage，把可演进的点留出来","tone":"blue"},{"title":"② TCP 协议帧与网络层","desc":"设计帧格式、处理粘包、做连接管理与客户端 SDK","tone":"green"},{"title":"③ WAL、持久化与并发控制","desc":"追加写、崩溃恢复、锁分片与快照","tone":"orange"},{"title":"④ 分片、复制与 Raft","desc":"引入副本与共识，面对网络分区与成员变更","tone":"red"}]' />

<Callout type="idea" title="项目怎么用" text="先看架构蓝图，再自己写一版设计，最后对照关键实现找差异。把边界条件、测试和压测补齐，才算真正做完一个项目。" />
