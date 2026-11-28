# -*- coding: utf-8 -*-
"""Go 零基础通关 · 课程唯一数据源与骨架生成器。

一次定稿的课程结构全部在这里。运行后生成：
  docs/.vitepress/config.mts        全量侧栏 / 导航
  docs/.vitepress/utils.ts          全量可打卡页面清单
  docs/.vitepress/components/PathMap.vue        阶段路线图
  docs/.vitepress/components/ScenarioMatrix.vue 工程场景矩阵
  docs/guide/curriculum.md          课程总目录
  .workbuddy/course-spec.json       供正文撰写使用的数据
  .workbuddy/writing-guide.txt      正文撰写规范（组件 API / 模板）
后期精修正文时不需要再动结构；若要加讲次，只在此文件追加一条并重新运行。
"""
import json
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
VP = ROOT / "docs" / ".vitepress"
DOCS = ROOT / "docs"

STAGES = [
    dict(id="L0", dir="guide",        short="导学",       label="导学 · 建立地图",   color="#868e96",
         goal="先看见整张地图：Go 是什么、怎么跑起来、这套教程怎么用",
         desc="环境、第一行代码与工具链，建立全局认知"),
    dict(id="L1", dir="foundation",   short="编程地基",   label="阶段一 · 编程地基", color="#2b8a3e",
         goal="不假设任何编程基础，补齐值、类型、内存、函数、包这些地基",
         desc="变量与类型、字符串、指针与值语义、函数与包"),
    dict(id="L2", dir="basics",       short="语法核心",   label="阶段二 · 语法核心", color="#1c7ed6",
         goal="用 Go 写出结构完整、能处理错误的小程序",
         desc="切片、map、结构体、方法、接口、错误、泛型、反射与序列化"),
    dict(id="L3", dir="core",         short="核心机制",   label="阶段三 · 核心机制", color="#7048e8",
         goal="从「会用」到「知道为什么」：底层数据结构、内存与运行时",
         desc="逃逸分析、切片/map/interface 底层、分配器、GC、编译链接、unsafe"),
    dict(id="L4", dir="concurrency",  short="并发编程",   label="阶段四 · 并发编程", color="#e8590c",
         goal="掌握 CSP 与 GMP，能写出正确、可诊断的并发程序",
         desc="goroutine、GMP、channel、select、sync、atomic、context、并发模式与 race"),
    dict(id="L5", dir="engineering",  short="工程化",     label="阶段五 · 工程化与质量", color="#0ca678",
         goal="把代码变成可维护、可测试、可发布、可诊断的工程",
         desc="项目结构、规范、单测与 mock、日志配置、错误设计、pprof、CI/CD"),
    dict(id="L6", dir="server",       short="服务端与数据", label="阶段六 · 服务端与数据", color="#1c7ed6",
         goal="独立交付一个生产可用的后端服务与数据访问层",
         desc="net/http、框架、REST、WebSocket、SQL/ORM、Redis、MQ、搜索、认证、对象存储"),
    dict(id="L7", dir="microservice", short="RPC 与微服务", label="阶段七 · RPC 与微服务", color="#7048e8",
         goal="理解并自建微服务基础设施，而不是只会调框架 API",
         desc="RPC、gRPC、注册发现、负载均衡、配置中心、网关、熔断、追踪、监控、自研框架"),
    dict(id="L8", dir="distributed",  short="分布式云原生", label="阶段八 · 分布式与云原生", color="#c92a2a",
         goal="从单机思维升级到分布式与云原生思维，能担责稳定性",
         desc="CAP、锁与幂等、分布式事务、ID、分片、Raft、高可用、Docker、K8s、GitOps、SRE"),
    dict(id="L9", dir="advanced",     short="资深进阶",   label="阶段九 · 资深进阶与源码", color="#495057",
         goal="具备源码级理解、极致性能调优与架构演进能力",
         desc="runtime 启动与调度源码、GC 源码、编译器 SSA、内存模型、性能案例、架构与成长"),
    dict(id="L10", dir="projects",    short="工程实战",   label="阶段十 · 工程实战", color="#c92a2a",
         goal="把前十个阶段的知识在 8 类真实场景中反复用熟",
         desc="CLI、网络、数据、并发、存储、微服务、云原生、跨语言、AI、安全治理，含 KV 贯穿线"),
]

# (编号, slug, 标题, stage, 难度1-5, 分钟, 一句话目标, 要点以 | 分隔)
LESSONS = [
    (1, "opening", "开篇：Go 是什么，为什么值得学", "L0", 1, 20,
     "建立 Go 的语言观与学习动机", "Go 的诞生与设计哲学|静态类型与编译型|适用边界与典型雇主场景|与其他语言的取舍"),
    (2, "setup", "装好环境：工具链、工作区与 Modules", "L0", 1, 25,
     "在本机跑通安装、模块初始化与 IDE 调试", "安装与版本管理|GOPATH 到 Go Modules|go env 与代理|VS Code/GoLand 与 Delve 调试"),
    (3, "hello", "第一行 Go 代码：从源码到可执行文件", "L0", 1, 25,
     "彻底看懂一个最小 Go 程序的每一行", "package main 与 import|func main 入口|fmt.Println|go run 与 go build 的差别"),
    (4, "toolchain", "工具链全景：build / test / fmt / vet / mod", "L0", 2, 30,
     "掌握日常开发最常用的命令与排查手段", "常用命令地图|gofmt 与 goimports|go vet 与静态检查|go mod tidy|go generate 与交叉编译"),
    (5, "concepts", "程序、数据、值与类型", "L1", 1, 25,
     "用零基础也能懂的方式建立类型直觉", "程序=数据+处理|值与变量的区别|静态类型意味着什么|类型系统的价值"),
    (6, "variables", "变量、常量、iota 与作用域", "L1", 1, 30,
     "写对声明、推断、常量与可见性", "var 与 :=|零值|const 与 iota 枚举|包级/函数级作用域|导出与命名"),
    (7, "numeric", "数值、布尔、字符与类型转换", "L1", 1, 30,
     "避开数值溢出与隐式转换的坑", "整型与平台相关类型|浮点与精度|byte/rune|显式转换|math 与 strconv"),
    (8, "strings", "字符串、rune 与高效拼接", "L1", 2, 30,
     "理解 UTF-8 并写出不乱码、不慢的字符串代码", "string 不可变|byte 与 rune|range 遍历|strings.Builder|拼接性能对比"),
    (9, "memory", "栈、堆、值语义与指针", "L1", 2, 35,
     "建立内存模型直觉，知道变量住在哪里", "栈帧与堆|值传递|指针与取址|nil|什么时候该用指针"),
    (10, "callables", "函数、多返回值、变参与闭包", "L1", 2, 35,
     "写出符合 Go 风格的函数与回调", "多返回值与命名返回|变参|函数作为值|闭包与捕获|defer 初识"),
    (11, "packages", "包、模块与依赖管理", "L1", 2, 30,
     "会组织代码、会加依赖、会处理版本", "package 与 import|internal 可见性|go.mod/go.sum|语义化版本与 replace|init 与导入副作用"),
    (12, "capstone", "阶段综合：CLI 单位换算器", "L1", 2, 40,
     "把地基知识串成一个能用的命令行程序", "flag 解析|输入校验与错误返回|表格驱动测试|分层的小项目结构"),
    (13, "arrays-slices", "数组与切片：定义与操作", "L2", 2, 35,
     "熟练使用 Go 最常用的序列结构", "数组是值|切片创建与 make|len/cap|append 与 copy|切片表达式"),
    (14, "control-flow", "控制流：if / for / switch / goto", "L2", 1, 30,
     "掌握 Go 精简而独特的控制结构", "if 初始化语句|唯一的 for|switch 自动 break 与 fallthrough|type switch|goto 的合理用法"),
    (15, "range-pitfalls", "for range 与闭包捕获陷阱", "L2", 3, 30,
     "避开 Go 面试与生产中最经典的坑", "range 的副本语义|循环变量捕获|Go 1.22 的变化|指针切片与 map 遍历|实战排查"),
    (16, "maps", "map：哈希、遍历与 Set 技巧", "L2", 2, 30,
     "会用 map 并知道它的边界", "创建与 CRUD|comma-ok|遍历无序|map[string]struct{} 实现 Set|并发不安全"),
    (17, "structs", "结构体、标签与内存对齐", "L2", 2, 35,
     "设计合理的数据模型", "定义与字面量|匿名字段与嵌入|json tag|内存对齐与字段顺序|空结构体"),
    (18, "methods", "方法与接收者：值还是指针", "L2", 2, 30,
     "理解方法集，写出不踩坑的接收者", "方法定义|值/指针接收者差别|方法集与接口实现|nil 接收者|何时用指针"),
    (19, "interfaces", "接口：隐式实现与组合", "L2", 3, 40,
     "建立 Go 独有的抽象方式", "隐式实现|小接口原则|接口组合|空接口与 any|类型断言与 type switch|接受接口返回结构体"),
    (20, "errors", "错误处理：error、包装与错误链", "L2", 3, 40,
     "写出可诊断、可判定的错误处理", "error 是值|fmt.Errorf %w|errors.Is/As|自定义错误类型|哨兵错误|错误码的边界"),
    (21, "defer-panic", "defer / panic / recover", "L2", 3, 35,
     "正确做资源清理与异常兜底", "defer LIFO 与参数求值|返回值陷阱|panic 传播|recover 只在 defer 有效|该不该用 panic"),
    (22, "generics", "泛型：类型参数与约束", "L2", 3, 40,
     "用泛型消除重复而不过度设计", "类型参数语法|constraints 与 comparable|泛型函数与类型|类型推断|适用场景与代价"),
    (23, "reflect", "反射 reflect 与 go generate", "L2", 4, 40,
     "理解框架背后的元编程能力", "Type 与 Value|可设置性与 CanSet|标签读取|反射三定律|go generate 与代码生成"),
    (24, "json", "JSON、序列化与常见坑", "L2", 2, 35,
     "写出稳定兼容的 API 数据契约", "encoding/json 编解码|tag 与 omitempty|时间/数字精度|未知字段与兼容|流式编解码"),
    (25, "capstone", "阶段综合：内存版 KV 存储", "L2", 3, 50,
     "用接口、错误、结构体搭一个可扩展的小系统", "接口抽象 Storage|CRUD 与错误设计|并发保护|命令解析|为后续贯穿线埋点"),
    (26, "value-semantics", "值语义深潜：赋值、传参、拷贝成本", "L3", 3, 35,
     "从机器视角理解 Go 的默认行为", "一切皆值|结构体拷贝|数组与切片传参差别|大对象传递成本|编译器优化"),
    (27, "escape-analysis", "逃逸分析与编译器决策", "L3", 4, 40,
     "看懂 -gcflags -m 并写出少分配的代码", "栈分配与逃逸|常见逃逸场景|查看逃逸分析|指针返回|减少堆分配的实践"),
    (28, "slice-internals", "切片底层：三元组、扩容与共享陷阱", "L3", 4, 45,
     "彻底掌握 slice 的内存行为", "SliceHeader|共享底层数组|扩容策略与版本差异|append 别名陷阱|full slice expression"),
    (29, "map-internals", "map 底层：hmap、桶与渐进扩容", "L3", 4, 45,
     "理解哈希表的实现与性能特征", "hmap/bmap 结构|哈希与桶定位|溢出桶|等量/翻倍扩容|迁移与遍历"),
    (30, "interface-internals", "interface 底层：iface / eface 与 nil 陷阱", "L3", 4, 45,
     "解释接口为何有成本以及经典 nil 问题", "iface 与 eface|itab 与方法表|动态派发成本|typed nil|断言与反射"),
    (31, "string-internals", "字符串底层与零拷贝转换", "L3", 4, 35,
     "知道字符串转换的代价与安全边界", "string 头部结构|不可变与共享|[]byte 转换拷贝|unsafe 零拷贝|适用与风险"),
    (32, "allocator", "内存分配器：mcache / mcentral / mheap", "L3", 4, 45,
     "建立 Go 内存分配全景", "size class|span 与 object|三级缓存|tiny allocator|大对象路径"),
    (33, "gc", "垃圾回收：三色标记、屏障与 GOGC", "L3", 4, 50,
     "理解 GC 触发、停顿与调优", "三色标记|写屏障与混合屏障|STW 与并发标记|GOGC 与 MemoryLimit|GC 友好代码"),
    (34, "defer-internals", "defer 实现与 open-coded 优化", "L3", 4, 35,
     "知道 defer 为何从慢变快", "堆分配 defer|栈上 defer|开放编码|性能对比|仍需注意的场景"),
    (35, "startup", "程序启动、init 顺序与包初始化", "L3", 4, 40,
     "搞清楚 main 之前发生了什么", "依赖图与初始化顺序|init 的使用边界|runtime 初始化|全局变量的代价|启动耗时分析"),
    (36, "compiler", "编译、链接、SSA 与内联", "L3", 4, 45,
     "看懂 Go 编译产物与优化决策", "编译流程|SSA 中间表示|内联与预算|逃逸分析输出|go tool objdump 与 nm"),
    (37, "unsafe-cgo", "unsafe、cgo 与跨边界成本", "L3", 5, 45,
     "在必要时安全地使用底层能力", "unsafe.Pointer 规则|uintptr 陷阱|cgo 调用开销|内存所有权|WASM/插件替代方案"),
    (38, "concurrency-intro", "并发与并行：CSP 思想", "L4", 2, 30,
     "建立正确的并发世界观", "并发≠并行|CSP 与共享内存|Go 的取舍|串行/并发/并行图示|何时不该并发"),
    (39, "goroutine", "goroutine：创建、栈与生命周期", "L4", 2, 35,
     "知道协程轻在哪里、会怎么泄漏", "go 关键字|初始栈与增长|调度单位|泄漏与排查|GOMAXPROCS"),
    (40, "gmp", "GMP 调度模型全景", "L4", 4, 50,
     "画出 G、M、P 的关系图", "G/M/P 各自职责|全局与本地队列|P 的数量|调度上下文|一张图记住模型"),
    (41, "scheduler", "调度循环：抢占、窃取与 handoff", "L4", 5, 50,
     "理解调度器如何保持 CPU 忙碌", "schedule 循环|work stealing|系统调用与 handoff|异步抢占|sysmon 职责"),
    (42, "channel", "channel：语义、缓冲与关闭", "L4", 3, 40,
     "用 channel 正确传递数据与信号", "无缓冲/缓冲|发送接收阻塞规则|关闭与遍历|只发送/只接收|nil channel"),
    (43, "hchan", "channel 底层 hchan 与收发队列", "L4", 5, 45,
     "解释 channel 的行为为何如此", "hchan 结构|sendq/recvq|缓冲区环形队列|突然唤醒与直接拷贝|select 实现基础"),
    (44, "select", "select、超时与多路复用", "L4", 3, 40,
     "写出不会卡死的并发控制", "select 随机选择|default 非阻塞|time.After 与 timer 泄漏|done channel|优先级技巧"),
    (45, "sync-primitives", "sync：Mutex / RWMutex / WaitGroup / Once / Cond", "L4", 3, 45,
     "在共享内存场景选对原语", "互斥锁与互斥粒度|读写锁|WaitGroup|Once 与单例|Cond 与广播|常见死锁"),
    (46, "atomic-pool", "atomic 与 sync.Pool", "L4", 4, 40,
     "理解无锁与对象复用的收益和代价", "原子操作与 CAS|atomic.Value|sync.Pool 生命周期|GC 清空|适用与误用"),
    (47, "context", "context：取消、超时、值传递", "L4", 3, 40,
     "让并发任务可被统一叫停", "Context 接口|WithCancel/Timeout/Deadline|取消传播|context.Value 克制使用|服务端标准用法"),
    (48, "patterns", "并发模式：pipeline / fan-out / worker pool", "L4", 4, 50,
     "把常见并发结构写成可复用套路", "管道与阶段|扇出扇入|worker pool|errgroup|singleflight|限速与背压"),
    (49, "race", "数据竞争、内存模型与 race detector", "L4", 4, 45,
     "能发现并修复隐蔽的并发 bug", "happens-before|竞态典型样例|-race 原理与开销|误报与漏报|修复策略对比"),
    (50, "project-layout", "项目结构与分层设计", "L5", 3, 40,
     "搭出能被团队接手的项目骨架", "cmd/internal/pkg/api|按领域还是按层|依赖方向|DO/DTO/VO|避免过度设计"),
    (51, "code-style", "代码规范、gofmt、vet 与 golangci-lint", "L5", 2, 35,
     "让代码风格由工具保证", "Effective Go 要点|命名与注释|gofmt/goimports|go vet|lint 规则集与 CI 接入"),
    (52, "unit-test", "单元测试与表驱动测试", "L5", 3, 40,
     "写出稳定、可读、可维护的测试", "testing 基础|表驱动|t.Run 子测试|t.Helper|断言库取舍|可测试性设计"),
    (53, "mock-test", "Mock：gomock / sqlmock / httptest", "L5", 4, 45,
     "隔离外部依赖，测真正的逻辑", "依赖倒置与接口|gomock 生成|sqlmock|httptest|gomock/gomonkey 边界"),
    (54, "bench-fuzz", "基准测试、模糊测试与覆盖率", "L5", 3, 40,
     "用数据而不是感觉谈性能与质量", "Benchmark 写法|benchstat 对比|内存分配指标|fuzz test|覆盖率与误区"),
    (55, "logging", "日志：slog / zap 与结构化采样", "L5", 3, 40,
     "让线上问题可从日志还原", "结构化日志|级别与上下文|trace_id 关联|性能与采样|日志与隐私"),
    (56, "config", "配置：flag / env / viper / 配置中心", "L5", 3, 40,
     "做到同一份镜像跑多套环境", "十二要素与配置外置|flag 与环境变量|viper|配置校验|热加载与灰度"),
    (57, "error-design", "错误码、错误栈与统一响应", "L5", 4, 45,
     "设计前后端都能用的错误契约", "错误分类与错误码|错误栈封装|内部错误到 HTTP/gRPC 状态|不泄露细节|可观测性"),
    (58, "patterns-design", "设计模式与 Functional Options / wire", "L5", 4, 45,
     "用 Go 的方式做解耦与装配", "Functional Options|工厂与单例|策略与中间件|依赖注入与 wire|避免 Java 式套壳"),
    (59, "profiling", "性能剖析：pprof / trace / 火焰图", "L5", 4, 50,
     "建立可复现的性能诊断流程", "CPU/Mem/Block/Mutex profile|火焰图读法|trace 与调度延迟|线上安全采集|优化闭环"),
    (60, "cicd", "CI/CD、Makefile、代码生成与发布", "L5", 3, 45,
     "让构建、检查、测试、发布自动化", "Makefile 与脚本|GitHub Actions|go generate 与代码生成|版本与 changelog|制品与回滚"),
    (61, "net-http", "net/http 深入：Handler、ServeMux 与中间件链", "L6", 3, 45,
     "不依赖框架也能写清楚 HTTP 服务", "Handler 接口|ServeMux 路由|Request/ResponseWriter|中间件洋葱模型|超时与优雅退出"),
    (62, "web-framework", "路由与框架：Gin / Echo / Chi", "L6", 3, 40,
     "按场景选框架而不是凭习惯", "路由树与分组|绑定与校验|中间件生态|三者对比|性能不是唯一指标"),
    (63, "rest-api", "REST API 设计、校验与 OpenAPI", "L6", 3, 45,
     "设计出稳定、可演进的接口", "资源与状态码|幂等性|分页与过滤|参数校验|OpenAPI 与文档生成|版本策略"),
    (64, "websocket", "WebSocket / SSE 与实时推送", "L6", 4, 45,
     "实现长连接场景与连接治理", "协议握手|gorilla/websocket|心跳与断线重连|SSE 取舍|广播与连接管理"),
    (65, "database-sql", "database/sql、连接池与事务", "L6", 3, 45,
     "写出不漏连接、不误用事务的数据层", "驱动与 DSN|连接池参数|Query/Exec 选择|事务与隔离级别|NULL 与扫描"),
    (66, "orm", "GORM / sqlx / sqlc 与迁移", "L6", 3, 45,
     "在 ORM 与原生 SQL 之间做理性选择", "三者对比|模型与关联|预加载与 N+1|迁移工具|SQL 可观测性"),
    (67, "redis", "Redis 缓存：穿透 / 击穿 / 雪崩与一致性", "L6", 4, 50,
     "把缓存用对而不是用多", "缓存模式|三大经典问题|TTL 抖动|双写一致|分布式锁初探|热 key"),
    (68, "mq", "消息队列：Kafka / NATS / 可靠投递", "L6", 4, 50,
     "用消息解耦并保证不丢不重", "队列与发布订阅|分区与顺序|确认与重试|幂等消费|事务消息|选型对比"),
    (69, "search", "Elasticsearch 与倒排索引", "L6", 4, 45,
     "理解搜索为何快以及何时该用", "倒排索引|分词与 mapping|查询 DSL|写入与刷新|数据同步与异构"),
    (70, "auth", "认证授权：Session / JWT / OAuth2 / RBAC", "L6", 4, 50,
     "设计安全且可演进的身份体系", "认证与授权分离|Session 与 JWT|令牌刷新与吊销|OAuth2 流程|RBAC 与权限模型|常见漏洞"),
    (71, "file-storage", "文件、对象存储与断点续传", "L6", 3, 45,
     "处理大文件上传与存储可靠性", "io.Reader/Writer|分块与秒传|对象存储直传|校验与重试|临时文件清理"),
    (72, "rpc-basics", "RPC 原理与自研最小 RPC", "L7", 4, 50,
     "从 HTTP 一步步推导出 RPC 要解决什么", "远程调用的本质|协议与序列化| stub 与编解码|超时与错误|最小可用实现"),
    (73, "protobuf", "Protobuf 与 gRPC 四种流", "L7", 3, 45,
     "写出契约优先的服务接口", "proto 语法与默认值|代码生成|一元与三种流|兼容性规则|版本演进"),
    (74, "grpc-advanced", "gRPC 拦截器、metadata、错误与超时", "L7", 4, 50,
     "把横切能力统一收进拦截器", "Unary/Stream 拦截器|metadata 透传|status 错误码|Deadline 传播|认证与日志"),
    (75, "discovery", "服务注册发现与健康检查", "L7", 4, 45,
     "让服务实例变化对调用方透明", "注册与发现模型|心跳与摘除|Consul/etcd/Nacos|健康检查|客户端与服务端发现"),
    (76, "load-balance", "负载均衡与 resolver 源码", "L7", 4, 45,
     "理解并定制 gRPC 的负载均衡", "resolver/balancer 接口|pick_first 与 round_robin|策略对比|自定义实现|一致性哈希"),
    (77, "config-center", "配置中心与动态配置", "L7", 3, 40,
     "做到配置变更不重启", "配置模型与命名空间|长轮询/监听|热更新与回滚|灰度与审计|客户端容错"),
    (78, "gateway", "API 网关、鉴权与限流", "L7", 4, 50,
     "设计统一入口并守住边界", "网关职责|路由与协议转换|统一鉴权|限流算法|Kong/APISIX 对比|自研轻量网关"),
    (79, "resilience", "熔断、降级、重试与雪崩防护", "L7", 4, 50,
     "让局部故障不演变成全站故障", "超时与重试预算|熔断器状态机|降级与兜底|隔离与舱壁|雪崩推演"),
    (80, "tracing", "OpenTelemetry 链路追踪", "L7", 4, 50,
     "把一次请求跨服务完整串起来", "Trace/Span/Context|注入与提取|采样策略|gRPC/HTTP 集成|与日志关联"),
    (81, "metrics", "Prometheus / Grafana 与 RED 指标", "L7", 3, 45,
     "让系统状态可量化、可告警", "Counter/Gauge/Histogram|RED/USE 方法|PromQL 入门|自定义指标|告警规则"),
    (82, "framework", "自研微服务框架：从 0 到 1", "L7", 5, 60,
     "把注册、配置、拦截、可观测收成一套框架", "框架边界与需求|Options 装配|服务生命周期|统一错误与日志|可观测内建|与 kratos/go-zero 对照"),
    (83, "cap-base", "CAP / BASE 与一致性模型", "L8", 4, 45,
     "建立分布式系统的判断框架", "CAP 的准确含义|一致性强弱谱系|BASE 与最终一致|分区与容错|设计取舍案例"),
    (84, "distributed-lock", "分布式锁、幂等与去重", "L8", 4, 50,
     "在并发下守住数据正确性", "SETNX 与租约|看门狗与续期|Redlock 争议|幂等键设计|去重表与状态机"),
    (85, "distributed-tx", "分布式事务：2PC / TCC / Saga / 消息最终一致", "L8", 5, 60,
     "按业务选对一致性方案", "本地事务与 ACID|2PC 与 XA|TCC 三阶段|Saga 补偿|可靠消息与本地消息表|DTM/Seata"),
    (86, "distributed-id", "分布式 ID、时钟与雪花算法", "L8", 3, 40,
     "生成全局唯一且有序的 ID", "UUID 与自增局限|Snowflake 结构|时钟回拨|号段与 Leaf|趋势递增与索引"),
    (87, "sharding", "一致性哈希、分片与路由", "L8", 4, 45,
     "让数据分布可扩展、可迁移", "取模分片的问题|一致性哈希与虚拟节点|分片键选择|扩容与再平衡|热点与倾斜"),
    (88, "raft", "Raft 共识与 etcd 实践", "L8", 5, 55,
     "理解强一致系统如何达成共识", "Leader 选举|日志复制|安全性与脑裂|成员变更|etcd 读写与 watch|选主实战"),
    (89, "high-availability", "高可用：多活、容灾与混沌工程", "L8", 4, 50,
     "面向故障设计而不是祈祷不故障", "冗余与故障域|多活架构|容量与限流|演练与注入|恢复预案与复盘"),
    (90, "docker", "容器化：多阶段构建与镜像瘦身", "L8", 3, 45,
     "交付一个小而可复现的 Go 镜像", "静态编译与 CGO_ENABLED|多阶段 Dockerfile|distroless/scratch|层缓存|非 root 与安全"),
    (91, "kubernetes", "Kubernetes 部署与服务暴露", "L8", 4, 55,
     "把 Go 服务稳定跑在 K8s 上", "Pod/Deployment/Service|ConfigMap/Secret|探针与优雅退出|资源配额|Ingress 与 HPA"),
    (92, "gitops", "Helm / GitOps / 灰度发布", "L8", 4, 50,
     "做到可声明、可回滚的发布", "Helm Chart 结构|GitOps 与 Argo CD|滚动/蓝绿/金丝雀|配置与密钥管理|回滚演练"),
    (93, "sre", "SRE：SLO、告警、容量与稳定性治理", "L8", 4, 50,
     "用工程方法管理线上稳定性", "SLI/SLO/错误预算|告警降噪|容量规划|压测与预案|On-call 与复盘文化"),
    (94, "runtime-startup", "runtime 源码：进程启动与初始化", "L9", 5, 55,
     "读懂 rt0_go 到 main 的路径", "入口汇编|参数与栈初始化|schedinit|创建 main goroutine|mstart 与调度启动"),
    (95, "runtime-scheduler", "调度器源码：schedule / findRunnable / sysmon", "L9", 5, 60,
     "把 GMP 从概念落到代码", "schedule 主循环|findRunnable 顺序|窃取与全局队列|sysmon 与抢占|关键字段速查"),
    (96, "runtime-gc", "GC 源码与真实调优案例", "L9", 5, 60,
     "从 gcStart 到 gcMarkDone 看懂一次 GC", "触发条件|后台标记 worker|辅助标记与屏障|调步算法|GOGC/MemoryLimit 实战"),
    (97, "runtime-sync", "channel / mutex 源码与锁竞争", "L9", 5, 55,
     "解释高并发下的性能拐点", "chansend/chanrecv|selectgo|mutex 状态机|饥饿模式与自旋|锁竞争定位"),
    (98, "compiler-ssa", "编译器源码：SSA、逃逸与内联", "L9", 5, 55,
     "理解优化器替你做了什么", "编译前端与 IR|SSA 构造与优化 pass|内联预算|逃逸分析实现|查看与验证"),
    (99, "memory-model", "Go 内存模型与 happens-before 精解", "L9", 5, 50,
     "对并发正确性给出严格依据", "官方内存模型定义|同步原语的保证|数据竞争的形式化|错误示例剖析|与硬件内存序关系"),
    (100, "perf-case", "极致性能优化：从 pprof 到 30w QPS", "L9", 5, 60,
     "走一遍完整的性能优化闭环", "建立基线|定位 CPU/分配/锁|逐项优化与验证|GC 与内存换 CPU|防止回归"),
    (101, "architecture", "架构设计：模块拆分、演进与重构", "L9", 5, 55,
     "在变化中保持系统可演进", "识别变化方向|模块与边界|分层与依赖倒置|绞杀者重构|架构文档与决策记录"),
    (102, "senior-path", "资深能力图谱、技术选型与持续精进", "L9", 3, 40,
     "把知识变成可持续的职业能力", "能力四维模型|技术选型方法|影响力与协作|学习路径|开源与输出"),
    (103, "cli-todo", "实战 01 · 待办清单 CLI", "L10", 2, 90,
     "从零交付第一个完整命令行工具", "cobra 命令树|JSON 持久化|错误与退出码|单元测试|发布与安装"),
    (104, "cli-codegen", "实战 02 · protoc 插件与代码生成器", "L10", 3, 60,
     "用 AST 与模板消灭重复代码", "protoreflect|text/template|go/ast 解析|生成与格式化|错误码注册案例"),
    (105, "net-shortlink", "实战 03 · 短链服务", "L10", 2, 55,
     "设计高并发读、低延迟跳转的服务", "发号与 Base62|缓存与 301/302|防刷与过期|数据模型|压测"),
    (106, "net-image-server", "实战 04 · 图片服务与对象存储", "L10", 3, 60,
     "处理上传、缩略图、缓存与直传", "multipart 与流式读|图片处理|ETag 与缓存|对象存储直传|限流与清理"),
    (107, "data-log-etl", "实战 05 · 日志分析 ETL 管道", "L10", 3, 60,
     "用 pipeline 处理持续流入的数据", "逐行读取与解析|扇出扇入聚合|错误与重试|窗口统计|落库与背压"),
    (108, "data-sql-tool", "实战 06 · CSV / SQL 查询工具", "L10", 2, 55,
     "一套 AST 适配多种数据源", "表达式与 AST|执行计划|多数据源适配|流式结果|测试策略"),
    (109, "concurrent-crawler", "实战 07 · 并发爬虫：单机 → 并发 → 分布式", "L10", 4, 70,
     "同一业务三次架构演进", "单线程版|worker pool 并发版|去重与限速|队列化分布式版|演进对比"),
    (110, "concurrent-scheduler", "实战 08 · 分布式任务调度系统", "L10", 4, 70,
     "实现 Master-Worker 的高可用调度", "任务模型与 cron|etcd 选主|租约与故障转移|执行器与日志|分片与幂等"),
    (111, "kv-1-memory", "实战 09 · KV 贯穿线 ① 内存版与接口抽象", "L10", 2, 55,
     "定义可演进的存储抽象", "Command 与 Storage 接口|内存实现|错误模型|基准测试|可扩展点"),
    (112, "kv-2-network", "实战 10 · KV 贯穿线 ② TCP 协议帧与网络层", "L10", 3, 60,
     "把单机 KV 变成网络服务", "协议帧设计|粘包与编解码|连接管理|并发处理|客户端 SDK"),
    (113, "kv-3-async", "实战 11 · KV 贯穿线 ③ WAL、持久化与并发控制", "L10", 4, 70,
     "让数据落盘且并发安全", "WAL 追加写|崩溃恢复|锁分片|快照|一致性校验"),
    (114, "kv-4-distributed", "实战 12 · KV 贯穿线 ④ 分片、复制与 Raft", "L10", 5, 90,
     "把 KV 演进成分布式存储", "分片路由|副本复制|Raft 集成|读写一致性|成员变更与压测"),
    (115, "micro-ecommerce", "实战 13 · 电商微服务系统", "L10", 4, 90,
     "走完一个企业级系统的全流程", "服务拆分与契约|用户/商品/订单/库存|gRPC + HTTP 网关|分布式事务|搜索与联调"),
    (116, "micro-seckill", "实战 14 · 秒杀与高并发库存", "L10", 5, 80,
     "在极端流量下守住正确性", "流量削峰|预扣减与最终一致|限流与排队|热点账户|压测与预案"),
    (117, "cloud-operator", "实战 15 · Kubernetes Operator 与可观测平台", "L10", 4, 75,
     "用 Go 管理 Go 服务", "CRD 与控制器|Reconcile 循环|指标与日志聚合|告警规则|发布与运维"),
    (118, "ai-gateway", "实战 16 · LLM 网关与流式推理管道", "L10", 4, 70,
     "把 Go 的并发优势用在 AI 工程", "多供应商适配|SSE 流式转发|令牌与限流|超时与重试|成本与可观测"),
]

# 工程场景矩阵：分类 / 名称 / 说明 / 难度 / 前置 / 链接
SCENARIOS = [
    ("命令行与工具链", "待办清单 CLI", "flag/cobra、文件持久化、退出码与测试", 1, "L1 基础", "/projects/cli-todo"),
    ("命令行与工具链", "protoc 插件与代码生成器", "AST、模板、代码生成与错误码注册", 3, "L2 反射", "/projects/cli-codegen"),
    ("网络服务", "短链服务", "发号、缓存、301/302 与防刷", 2, "L6 net/http", "/projects/net-shortlink"),
    ("网络服务", "图片服务与对象存储", "上传、缩略图、ETag 与直传", 3, "L6 文件", "/projects/net-image-server"),
    ("网络服务", "实时推送与 WebSocket", "长连接、心跳、广播与断线重连", 3, "L6 WebSocket", "/server/websocket"),
    ("数据处理", "日志分析 ETL 管道", "pipeline、窗口聚合、背压与落库", 3, "L4 并发模式", "/projects/data-log-etl"),
    ("数据处理", "CSV / SQL 查询工具", "表达式 AST 与多数据源适配", 2, "L6 database/sql", "/projects/data-sql-tool"),
    ("数据处理", "搜索与倒排索引", "ES mapping、分词与异构同步", 4, "L6 搜索", "/server/search"),
    ("并发系统", "并发爬虫三级演进", "单机 → worker pool → 分布式", 4, "L4 全阶段", "/projects/concurrent-crawler"),
    ("并发系统", "分布式任务调度", "etcd 选主、租约与故障转移", 4, "L8 Raft", "/projects/concurrent-scheduler"),
    ("并发系统", "限流器与并发控制", "令牌桶、errgroup、singleflight", 3, "L4 并发模式", "/concurrency/patterns"),
    ("存储与中间件", "KV ① 内存版", "接口抽象、命令模型与基准测试", 2, "L2 综合", "/projects/kv-1-memory"),
    ("存储与中间件", "KV ② 网络协议帧", "TCP 粘包、编解码与客户端 SDK", 3, "KV ①", "/projects/kv-2-network"),
    ("存储与中间件", "KV ③ WAL 与并发", "追加写、崩溃恢复与锁分片", 4, "KV ②", "/projects/kv-3-async"),
    ("存储与中间件", "KV ④ 分片复制 Raft", "副本、一致性与成员变更", 5, "KV ③ + L8", "/projects/kv-4-distributed"),
    ("存储与中间件", "缓存与分布式锁", "穿透/击穿/雪崩、SETNX 与租约", 4, "L6 Redis", "/server/redis"),
    ("微服务架构", "电商微服务系统", "服务拆分、契约、事务与联调", 4, "L7 全阶段", "/projects/micro-ecommerce"),
    ("微服务架构", "秒杀与高并发库存", "削峰、预扣减、限流与压测", 5, "L7 + L8", "/projects/micro-seckill"),
    ("微服务架构", "自研微服务框架", "Options 装配、拦截器与可观测内建", 5, "L7 全阶段", "/microservice/framework"),
    ("微服务架构", "API 网关与熔断", "统一入口、鉴权、限流与降级", 4, "L7 网关", "/microservice/gateway"),
    ("云原生与 SRE", "Kubernetes Operator", "CRD、Reconcile 与平台工程", 4, "L8 K8s", "/projects/cloud-operator"),
    ("云原生与 SRE", "容器化与 GitOps 发布", "多阶段构建、Helm 与灰度", 3, "L8 Docker", "/distributed/gitops"),
    ("云原生与 SRE", "全链路可观测平台", "Trace、Metrics、Log 三支柱联动", 4, "L7 追踪监控", "/microservice/tracing"),
    ("云原生与 SRE", "稳定性与混沌工程", "SLO、故障注入、预案与复盘", 5, "L8 SRE", "/distributed/high-availability"),
    ("跨语言与底层", "cgo 与 unsafe 边界", "跨语言调用成本与内存所有权", 5, "L3 unsafe", "/core/unsafe-cgo"),
    ("跨语言与底层", "WASM 与插件系统", "浏览器/边缘宿主上的 Go", 4, "L3 编译链接", "/core/compiler"),
    ("数据与 AI 工程", "LLM 网关与流式推理", "多供应商适配、SSE 与成本控制", 4, "L6 WebSocket", "/projects/ai-gateway"),
    ("数据与 AI 工程", "向量检索服务", "高并发读、索引与近似检索", 4, "L6 搜索 + L4", "/server/search"),
    ("安全与治理", "认证授权与权限模型", "JWT、OAuth2、RBAC 与常见漏洞", 4, "L6 认证", "/server/auth"),
    ("安全与治理", "错误码与统一响应", "内部错误到 HTTP/gRPC 契约", 3, "L5 错误设计", "/engineering/error-design"),
]

# 概念图（ConceptDiagram 的 type），正文只能引用这里列出的值
DIAGRAMS = [
    ("hello-flow", "源码到可执行文件的流程"), ("value-pointer", "值变量与指针变量"),
    ("stack-heap", "栈与堆"), ("slice-header", "切片三元组"), ("slice-grow", "切片扩容"),
    ("map-hmap", "map 的 hmap 与桶"), ("struct-align", "结构体内存对齐"),
    ("iface", "interface 的 iface/eface"), ("error-chain", "错误链 %w"),
    ("defer-stack", "defer 的 LIFO 栈"), ("escape", "逃逸到堆"),
    ("allocator", "三级内存分配器"), ("gc-tricolor", "三色标记 GC"),
    ("startup", "程序启动顺序"), ("compile-link", "编译与链接"),
    ("gmp", "GMP 调度模型"), ("scheduler-loop", "调度循环与窃取"),
    ("hchan", "channel 的 hchan 结构"), ("select", "select 多路复用"),
    ("context-tree", "context 取消树"), ("pipeline", "并发 pipeline"),
    ("layout", "项目分层与依赖方向"), ("test-pyramid", "测试金字塔"),
    ("http-chain", "HTTP 请求处理链"), ("middleware-onion", "中间件洋葱模型"),
    ("db-pool", "数据库连接池"), ("cache-aside", "Cache Aside 缓存"),
    ("mq-flow", "消息队列投递链路"), ("rpc-flow", "RPC 调用链"),
    ("discovery", "服务注册与发现"), ("gateway", "API 网关边界"),
    ("circuit-breaker", "熔断器状态机"), ("tracing", "Trace / Span 传播"),
    ("cap", "CAP 三角取舍"), ("saga", "Saga 补偿流程"),
    ("lock", "分布式锁租约"), ("snowflake", "Snowflake ID 结构"),
    ("hash-ring", "一致性哈希环"), ("raft", "Raft 日志复制"),
    ("docker-layer", "多阶段构建镜像"), ("k8s", "K8s 工作负载"),
    ("slo", "SLO 与错误预算"), ("runtime-startup", "runtime 启动链路"),
    ("ssa", "编译器 SSA 流程"), ("perf-loop", "性能优化闭环"),
    ("architecture-layer", "架构分层与演进"), ("placeholder", "通用占位示意"),
]

STAGE_BY_ID = {s["id"]: s for s in STAGES}
LESSON_BY_NUM = {n: (s, slug, title) for (n, slug, title, s, *_rest) in LESSONS}


def lesson_path(item):
    num, slug, _title, stage = item[:4]
    return f"/{STAGE_BY_ID[stage]['dir']}/{slug}"


def lesson_title(item):
    return f"第 {item[0]:03d} 讲 · {item[2]}"


def build_sidebar():
    groups = []
    for st in STAGES:
        items = [{"text": f"阶段导览 · {st['short']}", "link": f"/{st['dir']}/"}]
        for it in [x for x in LESSONS if x[3] == st["id"]]:
            items.append({"text": f"{it[0]:03d} {it[2]}", "link": lesson_path(it)})
        groups.append((st["dir"], st["label"], items))
    return groups


def gen_config():
    sidebar_lines = []
    for d, label, items in build_sidebar():
        sidebar_lines.append(f"      '/{d}/': [")
        sidebar_lines.append(f"        {{ text: '{label}', collapsed: false, items: [")
        for it in items:
            sidebar_lines.append(f"          {{ text: '{it['text']}', link: '{it['link']}' }},")
        sidebar_lines.append("        ] },")
        sidebar_lines.append("      ],")
    # 附加栏目
    sidebar_lines.append("      '/practice/': [")
    sidebar_lines.append("        { text: '练习与速查', collapsed: false, items: [")
    for text, link in [
        ("综合自测", "/practice/"), ("语法速查表", "/practice/cheatsheet"),
        ("常见坑与反模式", "/practice/pitfalls"), ("零基础常见问题", "/practice/faq"),
        ("面试与能力自评", "/practice/interview"), ("Go 生态与选型地图", "/practice/ecosystem"),
    ]:
        sidebar_lines.append(f"          {{ text: '{text}', link: '{link}' }},")
    sidebar_lines.append("        ] },")
    sidebar_lines.append("      ],")
    sidebar_lines.append("      '/about/': [")
    sidebar_lines.append("        { text: '关于本站', collapsed: false, items: [")
    sidebar_lines.append("          { text: '关于与内容来源', link: '/about/' },")
    sidebar_lines.append("          { text: '本地运行与 Pages 部署', link: '/about/deploy' },")
    sidebar_lines.append("        ] },")
    sidebar_lines.append("      ],")

    nav = """    nav: [
      { text: '课程总目录', link: '/guide/curriculum' },
      { text: '学习路线', link: '/guide/' },
      {
        text: '阶段课程',
        items: [
          { text: '编程地基', link: '/foundation/' },
          { text: '语法核心', link: '/basics/' },
          { text: '核心机制', link: '/core/' },
          { text: '并发编程', link: '/concurrency/' },
          { text: '工程化与质量', link: '/engineering/' },
          { text: '服务端与数据', link: '/server/' },
          { text: 'RPC 与微服务', link: '/microservice/' },
          { text: '分布式与云原生', link: '/distributed/' },
          { text: '资深进阶与源码', link: '/advanced/' },
        ],
      },
      { text: '工程实战', link: '/projects/' },
      { text: '练习与速查', link: '/practice/' },
      { text: '关于', link: '/about/' },
    ],"""

    tpl = """// 由 .workbuddy/gen_course.py 生成，结构变更请改数据源后重新运行。
import { defineConfig } from 'vitepress'

// GitHub 项目页部署在子路径下，base 与仓库名一致。
// 改用自定义域名 / 用户主页仓库时，构建时传 VP_BASE=/ 即可。
const BASE = process.env.VP_BASE || '/go/'

export default defineConfig({
  lang: 'zh-CN',
  title: 'Go 零基础通关',
  description: '一套从零基础到资深的交互式 Go 教程：十一个递进阶段、118 讲、10 类工程场景与贯穿式实战。',
  base: BASE,
  outDir: '.vitepress/dist',
  cacheDir: '.vitepress/cache',
  lastUpdated: true,
  cleanUrls: true,
  ignoreDeadLinks: true,
  metaChunk: true,
  head: [
    ['link', { rel: 'icon', type: 'image/svg+xml', href: `${BASE}favicon.svg` }],
    ['meta', { name: 'theme-color', content: '#00add8' }],
    ['meta', { name: 'og:title', content: 'Go 零基础通关 · 从零到资深' }],
    ['meta', { name: 'og:description', content: '118 讲递进式课程，边读边练，覆盖语法、运行时、并发、工程化、微服务、分布式与源码。' }],
  ],
  vite: {
    build: {
      // 本地全文搜索索引懒加载；提高阈值避免构建时输出无害的体积提示。
      chunkSizeWarningLimit: 5000,
    },
  },
  markdown: {
    lineNumbers: true,
    container: {
      tipLabel: '小贴士',
      warningLabel: '注意',
      dangerLabel: '当心',
      infoLabel: '说明',
      detailsLabel: '展开查看详情',
    },
    // 允许组件属性里的 < 与 > 原样输出（组件用法讲解会用到）
    html: true,
  },
  themeConfig: {
    logo: '/favicon.svg',
    siteTitle: 'Go 零基础通关',
    outline: { level: [2, 3], label: '本页目录' },
    docFooter: { prev: '上一节', next: '下一节' },
    darkModeSwitchLabel: '外观',
    lightModeSwitchTitle: '切换到浅色模式',
    darkModeSwitchTitle: '切换到深色模式',
    sidebarMenuLabel: '课程目录',
    returnToTopLabel: '回到顶部',
    search: {
      provider: 'local',
      options: {
        translations: {
          button: { buttonText: '搜索课程', buttonAriaLabel: '搜索课程' },
          modal: {
            noResultsText: '没有找到相关内容',
            resetButtonTitle: '清除搜索',
            backButtonTitle: '返回',
            displayDetails: '展开详情',
            footer: { selectText: '选择', navigateText: '切换', closeText: '关闭' },
          },
        },
      },
    },
@@NAV@@
    sidebar: {
@@SIDEBAR@@
    },
    socialLinks: [{ icon: 'github', link: 'https://github.com/lfire/go' }],
    footer: {
      message: '为完全零基础的学习者而写 · 从第一行代码到源码级理解与工程架构',
      copyright: '© 2026 Go 零基础通关',
    },
  },
})
"""
    out = tpl.replace("@@NAV@@", nav).replace("@@SIDEBAR@@", "\n".join(sidebar_lines))
    (VP / "config.mts").write_text(out, encoding="utf-8")


def gen_utils():
    lines = []
    # 导览页 + 正式讲次
    for st in STAGES:
        lines.append(f"  {{ path: '/{st['dir']}/', title: '阶段导览 · {st['short']}', stage: '{st['id']}' }},")
    for it in LESSONS:
        num, _slug, title, stage = it[:4]
        lines.append(f"  {{ path: '{lesson_path(it)}', title: '第 {num:03d} 讲 {title}', stage: '{stage}' }},")
    for text, link in [
        ("综合自测", "/practice/"), ("语法速查表", "/practice/cheatsheet"),
        ("常见坑与反模式", "/practice/pitfalls"), ("零基础常见问题", "/practice/faq"),
        ("面试与能力自评", "/practice/interview"), ("Go 生态与选型地图", "/practice/ecosystem"),
    ]:
        lines.append(f"  {{ path: '{link}', title: '{text}', stage: 'L0' }},")
    lines.append("  { path: '/guide/curriculum', title: '课程总目录（118 讲）', stage: 'L0' },")
    lessons = "\n".join(lines)

    stage_labels = ", ".join([f"{s['id']}: '{s['short']}'" for s in STAGES])
    stage_colors = ", ".join([f"{s['id']}: '{s['color']}'" for s in STAGES])

    tpl = """// 由 .workbuddy/gen_course.py 生成；进度相关的函数保持手写。
/** 学习进度：全部保存在浏览器本地，SSR 安全 */
import { withBase } from 'vitepress'

export type Stage = 'L0' | 'L1' | 'L2' | 'L3' | 'L4' | 'L5' | 'L6' | 'L7' | 'L8' | 'L9' | 'L10'

export interface Lesson { path: string; title: string; stage: Stage }

/**
 * 可打卡页面清单：11 个阶段导览 + 118 讲 + 附录页。
 * 新增一页时，在 .workbuddy/gen_course.py 的 LESSONS 里补一条并重新运行，
 * 侧栏、进度、路线图与总目录会一起更新，不会出现对不上的情况。
 */
export const LESSONS: Lesson[] = [
@@LESSONS@@
]

export const STAGE_LABEL: Record<Stage, string> = {
  @@LABELS@@,
}
export const STAGE_COLOR: Record<Stage, string> = {
  @@COLORS@@,
}

// 与同一域名下的其它教程站点共用 localStorage，键名必须区分，避免进度互相串数据。
const KEY = 'go-course-done-v1'
const CHECK_KEY = 'go-course-checks-v1'

/**
 * useRoute().path 会带部署 base（如 /go/guide/），而 LESSONS 里记的是 /guide/。
 * 统一归一化后再存储、比较，打卡才能正确计入进度。
 */
function basePrefix(): string {
  try {
    const b = withBase('/')
    return b === '/' ? '' : b.replace(/\\/$/, '')
  } catch { return '' }
}

export function normPath(path: string): string {
  let p = String(path || '').replace(/\\.html$/, '')
  const base = basePrefix()
  if (base && p.startsWith(base + '/')) p = p.slice(base.length)
  else if (base && p === base) p = '/'
  return p
}

export function readDone(): string[] {
  if (typeof window === 'undefined') return []
  try {
    const raw = JSON.parse(localStorage.getItem(KEY) || '[]')
    return (Array.isArray(raw) ? raw : []).map((p) => normPath(String(p)))
  } catch { return [] }
}

export function isDone(path: string) { return readDone().includes(normPath(path)) }

export function setDone(path: string, done: boolean) {
  if (typeof window === 'undefined') return
  const key = normPath(path)
  const cur = new Set(readDone())
  done ? cur.add(key) : cur.delete(key)
  localStorage.setItem(KEY, JSON.stringify([...cur]))
  window.dispatchEvent(new CustomEvent('go-progress-change'))
}

export function readChecks(id: string): boolean[] {
  if (typeof window === 'undefined') return []
  try {
    const all = JSON.parse(localStorage.getItem(CHECK_KEY) || '{}')
    return all[id] || []
  } catch { return [] }
}

export function setChecks(id: string, arr: boolean[]) {
  if (typeof window === 'undefined') return
  let all: Record<string, boolean[]> = {}
  try { all = JSON.parse(localStorage.getItem(CHECK_KEY) || '{}') } catch { /* ignore */ }
  all[id] = arr
  localStorage.setItem(CHECK_KEY, JSON.stringify(all))
}
"""
    out = (tpl.replace("@@LESSONS@@", lessons)
              .replace("@@LABELS@@", stage_labels)
              .replace("@@COLORS@@", stage_colors))
    (VP / "utils.ts").write_text(out, encoding="utf-8")


def gen_pathmap():
    cards = []
    for st in STAGES:
        count = len([x for x in LESSONS if x[3] == st["id"]])
        cards.append(
            "  { lv: '%s · %s', name: '%s', desc: '%s', link: '/%s/', color: '%s', meta: '%d 讲' }," % (
                st["id"], st["short"], st["short"], st["desc"].replace("'", "\\'"),
                st["dir"], st["color"], count))
    tpl = """<script setup lang="ts">
import { withBase } from 'vitepress'

/** 由 .workbuddy/gen_course.py 生成，与 config.mts / utils.ts 同源。 */
const stages = [
@@CARDS@@
]
</script>

<template>
  <div class="go-path">
    <a v-for="(s, i) in stages" :key="i" class="go-path-card" :href="withBase(s.link)" :style="{borderTop:'3px solid '+s.color}">
      <div class="lv" :style="{color:s.color}">{{ s.lv }} <span style="color:var(--go-muted);font-weight:600">· {{ s.meta }}</span></div>
      <div class="nm">{{ s.name }}</div>
      <div class="ds">{{ s.desc }}</div>
      <div style="margin-top:.7rem;font-size:12px;font-weight:700" :style="{color:s.color}">进入阶段 →</div>
    </a>
  </div>
</template>
"""
    (VP / "components" / "PathMap.vue").write_text(
        tpl.replace("@@CARDS@@", "\n".join(cards)), encoding="utf-8")


def gen_matrix():
    rows = []
    for cat, name, desc, level, prereq, link in SCENARIOS:
        rows.append(
            "  { cat: '%s', name: '%s', desc: '%s', level: %d, prereq: '%s', link: '%s' }," % (
                cat, name, desc, level, prereq, link))
    cats = []
    for c in dict.fromkeys([s[0] for s in SCENARIOS]):
        cats.append("  '%s'," % c)
    tpl = """<script setup lang="ts">
import { computed, ref } from 'vue'
import { withBase } from 'vitepress'

/** 由 .workbuddy/gen_course.py 生成：10 大类工程场景，覆盖课程与实战讲次。 */
interface Row { cat: string; name: string; desc: string; level: number; prereq: string; link: string }
const rows: Row[] = [
@@ROWS@@
]
const cats = [
  '全部',
@@CATS@@
]
const active = ref('全部')
const shown = computed(() => active.value === '全部' ? rows : rows.filter(r => r.cat === active.value))
function badge(l: number) { return 'l' + Math.min(5, Math.max(1, l)) }
function stars(l: number) { return '★'.repeat(l) + '☆'.repeat(5 - l) }
</script>

<template>
  <div>
    <div style="display:flex;gap:.35rem;flex-wrap:wrap;margin-bottom:1rem">
      <button v-for="c in cats" :key="c" class="go-btn ghost"
        :style="{fontSize:'12px',padding:'5px 11px',borderColor: active===c ? 'var(--go-brand)':'var(--go-line)', color: active===c ? 'var(--go-brand)':'var(--go-ink)', background: active===c ? 'var(--go-brand-soft)':'transparent'}"
        @click="active = c">{{ c }}</button>
    </div>
    <div style="overflow:hidden;border:1px solid var(--go-line);border-radius:12px;box-shadow:var(--go-shadow)">
      <table class="go-matrix" style="margin:0;width:100%">
        <colgroup>
          <col style="width:14%" /><col style="width:20%" /><col style="width:40%" />
          <col style="width:11%" /><col style="width:15%" />
        </colgroup>
        <thead><tr><th>场景分类</th><th>项目</th><th>你会练到什么</th><th>难度</th><th>建议前置</th></tr></thead>
        <tbody>
          <tr v-for="(r, i) in shown" :key="i">
            <td><span class="go-badge" :class="badge(r.level)">{{ r.cat }}</span></td>
            <td><a :href="withBase(r.link)" style="font-weight:700;text-decoration:none">{{ r.name }}</a></td>
            <td style="color:var(--go-muted);line-height:1.65">{{ r.desc }}</td>
            <td class="go-stars">{{ stars(r.level) }}</td>
            <td style="color:var(--go-muted);font-size:12px">{{ r.prereq }}</td>
          </tr>
        </tbody>
      </table>
    </div>
    <div class="go-sub" style="margin-top:.6rem">
      组织逻辑：<b>先按工程场景归类</b>（10 大类），<b>类内按难度从 ★ 到 ★★★★★ 递进</b>；
      KV Server 是一条贯穿 4 讲的演进线，把接口抽象、协议、持久化、并发与分布式串成完整历史。
    </div>
  </div>
</template>
"""
    (VP / "components" / "ScenarioMatrix.vue").write_text(
        tpl.replace("@@ROWS@@", "\n".join(rows)).replace("@@CATS@@", "\n".join(cats)),
        encoding="utf-8")


def gen_curriculum():
    lines = [
        "---",
        "title: 课程总目录 · 118 讲",
        "description: 从零基础到资深的完整 Go 学习路线，11 个阶段、118 讲、10 类工程场景。",
        "---",
        "",
        "<StageHeader stage=\"全站导览\" level=\"★~★★★★★\" time=\"全程约 120 小时\" goal=\"按阶段递进，随时能看到自己走到哪\" prereq=\"无\" />",
        "",
        "# 课程总目录 · 118 讲",
        "",
        "> 十一个阶段按「先建直觉 → 再学语法 → 再拆底层 → 再做工程 → 最后做架构与源码」排列。"
        "每一讲都带可运行示例、图示、随堂检测与动手练习。",
        "",
        "<PathMap />",
        "",
        "<Callout type=\"idea\" title=\"怎么用这份目录\" text=\"按顺序走最省脑力；已有经验的人可以直接跳到对应阶段。"
        "每讲末尾都能打卡，首页会汇总各阶段完成度，进度只存在你自己的浏览器里。\" />",
        "",
    ]
    for st in STAGES:
        lines.append(f"## {st['label']}")
        lines.append("")
        lines.append(f"**阶段目标**：{st['goal']}")
        lines.append("")
        lines.append("| 讲次 | 标题 | 难度 | 建议时长 | 核心要点 |")
        lines.append("| --- | --- | --- | --- | --- |")
        lines.append(f"| 导览 | [{st['short']}阶段导览](/{st['dir']}/) | ★ | 10 分钟 | 阶段地图与前置说明 |")
        for it in [x for x in LESSONS if x[3] == st["id"]]:
            num, slug, title, _s, level, minutes, _goal, topics = it
            stars = "★" * level + "☆" * (5 - level)
            lines.append(
                f"| {num:03d} | [{title}]({lesson_path(it)}) | {stars} | {minutes} 分钟 | "
                f"{topics.replace('|', ' · ')} |")
        lines.append("")
    lines.append("## 练习与速查")
    lines.append("")
    lines.append("| 页面 | 用途 |")
    lines.append("| --- | --- |")
    for text, desc, link in [
        ("综合自测", "跨阶段混合题，检验是否真的串起来了", "/practice/"),
        ("语法速查表", "一页纸查语法、内建函数与标准库", "/practice/cheatsheet"),
        ("常见坑与反模式", "高频踩坑清单与修正写法", "/practice/pitfalls"),
        ("零基础常见问题", "环境、报错、概念困惑速查", "/practice/faq"),
        ("面试与能力自评", "按能力维度自评 + 常见考点", "/practice/interview"),
        ("Go 生态与选型地图", "框架、库、工具的分类与选型建议", "/practice/ecosystem"),
    ]:
        lines.append(f"| [{text}]({link}) | {desc} |")
    lines.append("")
    lines.append("<ProgressTracker />")
    lines.append("")
    (DOCS / "guide" / "curriculum.md").write_text("\n".join(lines), encoding="utf-8")


def gen_spec():
    spec = {
        "site": "Go 零基础通关",
        "total_lessons": len(LESSONS),
        "stages": STAGES,
        "lessons": [
            dict(num=n, path=lesson_path(it), file=f"docs{lesson_path(it)}.md",
                 title=title, full_title=lesson_title(it), stage=stage, level=level,
                 minutes=minutes, goal=goal, topics=topics.split("|"))
            for it in LESSONS
            for n, slug, title, stage, level, minutes, goal, topics in [it]
        ],
        "diagram_types": [d[0] for d in DIAGRAMS],
        "scenario_categories": list(dict.fromkeys([s[0] for s in SCENARIOS])),
    }
    (ROOT / ".workbuddy" / "course-spec.json").write_text(
        json.dumps(spec, ensure_ascii=False, indent=2), encoding="utf-8")


GUIDE = """Go 零基础通关 · 正文撰写规范（所有讲次必须严格遵守）
=====================================================

一、总要求
- 文件位置：docs/<阶段目录>/<slug>.md，路径以 course-spec.json 的 file 字段为准。
- 语言：简体中文，正式、清晰、不啰嗦；面向零基础但不幼稚。
- 每讲 900~1600 字；必须写完整内容，禁止出现「待编写」「占位」「TODO」「略」等字样。
- 每讲必须包含：至少 3 段可独立编译的 ```go 代码块（带中文注释，package main 或明确包名）；
  至少 1 张图（<ConceptDiagram type="..." />，type 只能取 course-spec.json 的 diagram_types 列表中与本讲相关的项）；
  至少 3 个不同的交互组件；至少 1 个表格；至少 1 个「工程实践 / 真实场景」小节。
- 示例代码必须正确：不要写伪代码，不要省略 import，不要用不存在的 API；
  涉及并发、错误、接口的地方尤其要检查。用 go 1.21+ 语法。
- 站外链接不写；站内引用写 /目录/页面（不带 .md，不带 base）。

二、固定模板（严格遵守章节顺序，标题可按内容微调）
---
title: 第 NN 讲 · 标题
description: 一句话说明
---

<StageHeader stage="L2 · 语法核心" level="★★☆☆☆" time="35 分钟" goal="本讲目标" prereq="前置讲次" />

# 第 NN 讲 · 标题

> 一段导言：为什么需要这个知识，学完能解决什么问题。

## 这一讲你会得到什么
<CheckList id="唯一id" title="本讲目标" :items='["目标1","目标2","目标3"]' />

## 1. 先建立直觉
（类比 + 生活化解释 + 至少一张图）
<ConceptDiagram type="相关图" title="..." />

## 2. 语法与规则
（代码块 + 输出 + 逐行讲解，至少 2 段代码）
<OutputBox title="运行结果" output="..." />
<LineByLine code="..." :notes='["第1行讲什么","第2行讲什么"]' />

## 3. 深入一步
（原理、边界、为什么这样设计；至少一个表格）
<Term word="术语" text="一句话解释" />
<Callout type="warn" title="易错点" text="..." />

## 4. 工程实践
（真实场景、性能/可维护性/坑、最佳实践）
<Compare :panels='[{"label":"写法 A","code":"...","note":"..."},{"label":"写法 B","code":"...","note":"..."}]' />

## 动手练一练
<Exercise title="..." task="..." :hints='["提示1","提示2"]' solution="..." explain="..." />

## 随堂检测
<Quiz no="NN-1" q="..." :options='["A","B","C","D"]' answer="0" explain="..." />
<Predict no="NN-2" q="..." :options='["输出1","输出2","输出3"]' answer="1" output="真实输出" explain="..." />

## 一页纸速记
<KnowledgeCard :points='["要点1","要点2","要点3"]' :pitfalls='["坑1","坑2"]' summary="一句话" />

## 小结与下一讲
（3 条要点 + 下一讲链接）

三、组件 API（全局注册，Markdown 里直接写标签，属性一律用 :xxx='[...]' 或字符串）
- <StageHeader stage level time goal prereq />：页面头部信息与打卡按钮。
- <CheckList id title :items='[...]' />：可勾选清单，id 必须全站唯一（建议用讲次号）。
- <ConceptDiagram type title labels caption />：可放大 SVG 概念图；type 必须来自 diagram_types。
- <Callout type="tip|warn|idea|note" title text />：提示框；也可以写插槽 <Callout type="tip">正文</Callout>。
- <Term word text />：术语悬浮解释。
- <Compare :panels='[{"label":"...","code":"...","note":"..."}]' title note />：多栏代码/方案对照。
- <CodeTabs :tabs='[{"label":"...","code":"...","note":"..."}]' title />：代码切换卡。
- <Quiz no q :options='[...]' answer="0" explain multi />：选择题，answer 是正确项下标（0 起），多选时用 "0,2"。
- <Predict no q :options='[...]' answer="1" output explain />：先猜运行结果再揭晓。
- <FillBlank no tpl="含 ___ 占位的文本" :answers='["答案1","答案2"]' hint explain />：填空，答案可用 ~ 分隔可接受写法。
- <Exercise title task :hints='[...]' solution explain />：折叠式编程练习，solution 里用 \\n 换行。
- <StepBox title :steps='[{"title":"第1步","body":"说明","tip":"提示"}]' startLabel />：分步演示。
- <StepLab scene="..." />：逐语句状态演示台（scene 可选 slice-grow / gmp-schedule / channel-flow）。
- <FlowTimeline :steps='[{"title":"步骤","desc":"说明","tone":"blue"}]' direction="horizontal|vertical" />：流程/时间线。
- <OutputBox title output note />：终端风格运行结果（可折叠「先猜输出」）。
- <LineByLine code="多行代码" :notes='["每行一条讲解"]' title />：逐行代码讲解，notes 数量与代码行数一致。
- <KnowledgeCard :points='[...]' :pitfalls='[...]' summary />：一页纸速记卡。
- <RichText text /> 一般不用；<PathMap /> <ScenarioMatrix /> <ProgressTracker /> <HomePage /> 只在特定页面使用。

四、格式硬约束
- 组件属性中的 JSON 数组/对象用单引号包裹，内部字符串用双引号；属性值里不要出现裸 < >。
- 代码块语言标记：Go 用 ```go，输出/文本用 ```text，命令用 ```bash，配置用 ```yaml / ```json。
- 表格用标准 Markdown；中英文之间留空格。
- 不要在正文里写 frontmatter 以外的 YAML；不要重复写 # 一级标题。
- 每讲结尾用 [下一讲：标题](/路径) 指向 course-spec.json 里编号 +1 的讲次；最后一讲指向 /practice/。

五、内容质量要求
- 讲「为什么」优先于讲「是什么」；每个结论给出可验证的依据（代码输出、命令、源码路径或设计取舍）。
- 主动指出易错点、版本差异（如 Go 1.22 循环变量变化）与工程边界。
- 难度必须贴合 course-spec.json 的 level：1-2 级多图示多类比，3-4 级加原理，5 级加源码与权衡。
- 各讲之间不重复的知识点：按 topics 字段写，不要越界抢别的讲次的内容。
"""


def main():
    gen_config()
    gen_utils()
    gen_pathmap()
    gen_matrix()
    gen_curriculum()
    gen_spec()
    (ROOT / ".workbuddy" / "writing-guide.txt").write_text(GUIDE, encoding="utf-8")
    print("lessons:", len(LESSONS))
    print("stages:", len(STAGES))
    print("scenarios:", len(SCENARIOS))
    print("diagrams:", len(DIAGRAMS))
    print("generated: config.mts / utils.ts / PathMap.vue / ScenarioMatrix.vue / curriculum.md / course-spec.json / writing-guide.txt")


if __name__ == "__main__":
    main()
