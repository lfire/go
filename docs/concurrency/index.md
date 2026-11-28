---
title: 阶段四 · 并发编程 · 阶段导览
description: 掌握 CSP 与 GMP，能写出正确、可诊断的并发程序
---

<StageHeader stage="L4 · 并发编程" level="★★ → ★★★★★" time="约 510 分钟" goal="掌握 CSP 与 GMP，能写出正确、可诊断的并发程序" prereq="核心机制" />

# 阶段四 · 并发编程

> Go 最吸引人的地方在这里，最容易写出隐蔽 bug 的地方也在这里。我们把 CSP 思想、GMP 调度、channel 底层、同步原语、context 与常见并发模式串成一条线，最后用 race detector 把「我以为是安全的」变成「我能证明是安全的」。

## 并发工具怎么选：一张决策表

学到 042–049 讲时最容易卡住的，不是「每个 API 怎么用」，而是「这个需求到底该用哪个」。下面这张表把选择依据一次列清，写真实代码或调故障时回来查即可。

| 你的需求 | 用什么 | 关键约束 | 什么时候别用它 |
| --- | --- | --- | --- |
| 把数据／所有权交给另一个 goroutine | channel | 交出指针后发送方不要再改；关闭只由发送方做 | 只是保护一个共享变量（Mutex 更简单）；要向多个 goroutine 广播状态（用 `close(done)` 或 context） |
| 多个 goroutine 读写同一份状态 | `sync.Mutex` / `RWMutex` | 临界区内不做阻塞 I/O；按不变式划分锁粒度 | 只是单个计数器（atomic 更轻）；状态本来可以做成不可变值交接 |
| 单个数值的并发加减／读 | `sync/atomic` | 只适合简单值；复合操作仍要锁 | 需要「先检查再使用」的复合逻辑（那会退化成 TOCTOU，必须用锁） |
| 等一批任务跑完 | `sync.WaitGroup` | `Add` 在 `go` 之前、`Done` 用 `defer`、`Wait` 只调一次 | 需要取消或超时（改用 context，并让 goroutine 监听 `Done()`） |
| 传取消、超时与请求作用域的值 | `context.Context` | 只放请求级数据；父子取更早的 deadline | 想长期保存状态（context 随请求结束） |
| 多路复用、超时、非阻塞探测 | `select` | 每个阻塞路径都要有退出口；`default` 会忙等 | 只有一个 channel（直接收发更清楚） |
| 复用临时对象减少分配 | `sync.Pool` | GC 可能随时清空；`Put` 之后不再持有 | 存连接或长生命周期对象（用显式池／连接池） |
| 判断「有没有竞态」 | `go test -race` | 只报无同步的冲突访问，抓不到逻辑竞态 | 想证明业务正确性（要靠并发测试与不变式审查） |

### 三条通用的判断顺序

1. **先问能不能不共享**：把状态做成值、用 channel 交接，通常比加锁简单，也更容易推理。
2. **再问共享的是什么**：一个数值 → atomic；一段复合不变式 → Mutex；一批任务的生命周期 → WaitGroup + context。
3. **最后问怎么证明它对**：`-race` 只排掉一类错误，还要写并发测试（`-race -count=20`）、逐条检查每个阻塞路径都有退出信号。

<Callout type="tip" title="这张表怎么用" text="它是 042–049 讲的索引：第 042/043 讲 channel、044 select、045 sync、046 atomic/Pool、047 context、048 并发模式、049 竞态判据。写代码前扫一眼表格，学完某一讲回来核对「什么时候别用它」那一列，比记 API 签名更能提升判断力。" />

## 这一阶段学完你能做什么

<CheckList id="goal-L4" title="阶段目标" :items='["能画出 GMP 模型并解释一次调度循环","能选对 channel / Mutex / atomic 并说明取舍","能用 context 统一取消一整棵调用树","能用 -race 定位并修复数据竞争"]' />

<ConceptDiagram type="gmp" title="阶段四 · 并发编程 · 一张图先看全貌" />

## 讲次安排

本阶段共 **12 讲**（第 038–049 讲），合计约 510 分钟，难度 2–5 级。

| 讲次 | 标题 | 难度 | 时长 | 核心要点 |
| --- | --- | --- | --- | --- |
| 038 | [并发与并行：CSP 思想](/concurrency/concurrency-intro) | ★★☆☆☆ | 30 分钟 | 并发≠并行 · CSP 与共享内存 · Go 的取舍 |
| 039 | [goroutine：创建、栈与生命周期](/concurrency/goroutine) | ★★☆☆☆ | 35 分钟 | go 关键字 · 初始栈与增长 · 调度单位 |
| 040 | [GMP 调度模型全景](/concurrency/gmp) | ★★★★☆ | 50 分钟 | G/M/P 各自职责 · 全局与本地队列 · P 的数量 |
| 041 | [调度循环：抢占、窃取与 handoff](/concurrency/scheduler) | ★★★★★ | 50 分钟 | schedule 循环 · work stealing · 系统调用与 handoff |
| 042 | [channel：语义、缓冲与关闭](/concurrency/channel) | ★★★☆☆ | 40 分钟 | 无缓冲/缓冲 · 发送接收阻塞规则 · 关闭与遍历 |
| 043 | [channel 底层 hchan 与收发队列](/concurrency/hchan) | ★★★★★ | 45 分钟 | hchan 结构 · sendq/recvq · 缓冲区环形队列 |
| 044 | [select、超时与多路复用](/concurrency/select) | ★★★☆☆ | 40 分钟 | select 随机选择 · default 非阻塞 · time.After 与 timer 泄漏 |
| 045 | [sync：Mutex / RWMutex / WaitGroup / Once / Cond](/concurrency/sync-primitives) | ★★★☆☆ | 45 分钟 | 互斥锁与互斥粒度 · 读写锁 · WaitGroup |
| 046 | [atomic 与 sync.Pool](/concurrency/atomic-pool) | ★★★★☆ | 40 分钟 | 原子操作与 CAS · atomic.Value · sync.Pool 生命周期 |
| 047 | [context：取消、超时、值传递](/concurrency/context) | ★★★☆☆ | 40 分钟 | Context 接口 · WithCancel/Timeout/Deadline · 取消传播 |
| 048 | [并发模式：pipeline / fan-out / worker pool](/concurrency/patterns) | ★★★★☆ | 50 分钟 | 管道与阶段 · 扇出扇入 · worker pool |
| 049 | [数据竞争、内存模型与 race detector](/concurrency/race) | ★★★★☆ | 45 分钟 | happens-before · 竞态典型样例 · -race 原理与开销 |

## 怎么学这一阶段

务必打开交互实验台逐语句走一遍 slice 扩容之外的两个场景：GMP 调度与 channel 收发。并发的直觉靠静态文字很难建立。

<Callout type="tip" title="本阶段跟做约定（先读一遍，少踩很多坑）" text="本阶段的 `go test -race -run=TestXxx`、`go test -bench` 命令要在配套示例工程 `examples/l4-concurrency` 目录下执行，测试代码在那里按 `case-NN/` 拆好；在空目录直接跑会得到 `matched no packages`。`SHOW_RACE=1` 是示例工程自定义的环境开关，开启后跑出 FAIL / DATA RACE 报告正是实验目的，不是环境坏了。`GODEBUG=schedtrace`、`go tool pprof -mutex` 等观察命令可选，初学先看主线结论即可。" />

<Callout type="warn" title="最容易踩的坑" text="不确定是否该用 channel 时，先问「是在传递数据，还是在传递信号，还是只是要互斥」。多数同步需求用 sync 包更直白。" />

## 阶段前测（不记分，先猜再看解析）

<Predict no="L4-pre" q="无缓冲 channel 的发送操作在什么时刻返回？" :options='["把值放进缓冲区就返回","创建 goroutine 后立即返回","有接收者把值接走时才返回","永远不会返回"]' answer="2" explain="无缓冲 channel 是同步交接：发送方会阻塞到接收方就绪，两者在运行时直接配对拷贝。" />

## 全站学习进度

<ProgressTracker />

[← 上一阶段：阶段三 · 核心机制](/core/) · [第 038 讲开始 →](/concurrency/concurrency-intro) · [下一阶段：阶段五 · 工程化与质量](/engineering/)
