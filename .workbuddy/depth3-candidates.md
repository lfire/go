# 第三版推导补强 · 候选清单（来自第二版写手的「仍未展开」）

方向不变：L3 写「源码符号 → 状态/字段迁移 → 分支条件 → 可观察输出」的完整因果链 + 可代入算式 + 新观察角度实验；
L5 把工程做法追溯到 Go 工具链 / 编译器 / 运行时 / OS 层机制，推到可证伪对照。
**不重复前两版，不注水，只插入不删改。**

## L3 核心机制（12 讲）

| 讲 | 文件 | 本轮候选 |
| --- | --- | --- |
| 26 | value-semantics.md | 浮点/接口参数的寄存器分配；Go 1.17 前栈 ABI 与寄存器 ABI 的调用约定差异 |
| 27 | escape-analysis.md | `derefs` 间接赋值建模与 `leaking param content` 完整判定；PGO 翻转逃逸决策的实测 |
| 28 | slice-internals.md | 含指针元素扩容时写屏障辅助搬移路径（`typedmemmove` / `memmove` 分流） |
| 29 | map-internals.md | Go 1.24 Swiss Table 的 ctrl 分组、扩展哈希与探测序列（与现行 hmap 对照） |
| 30 | interface-internals.md | `itabTable` 哈希布局、`getitab` 缓存命中与去虚拟化的量化 |
| 31 | string-internals.md | `concatstrings` 多操作数拼接与字符串比较的拷贝省略模式 |
| 32 | allocator.md | `mcentral` partial 清扫代分组；`mheap.grow` / mmap 页分配的状态迁移 |
| 33 | gc.md | `assistWorkPerByte` 辅助标记公式；`MemoryLimit` 与 GC 调步交互的量化 |
| 34 | defer-internals.md | `runOpenDeferFrame` 异常路径还原；`freedefer` 池复用的汇编层细节 |
| 35 | startup.md | `rt0_go` → `schedinit` 启动路径与 runtime 自身耗时（与第 94 讲衔接） |
| 36 | compiler.md | SSA 各 pass 改写顺序；PGO `BudgetExpansion` 放大系数与实测 |
| 37 | unsafe-cgo.md | `cgocallback`（C 调 Go）反向边界；`cgocheck2` 的检查代价 |

## L5 工程化与质量（11 讲）

| 讲 | 文件 | 本轮候选 |
| --- | --- | --- |
| 50 | project-layout.md | 跨模块依赖图；`go list -json` 的 `DepsErrors`；`-coverpkg` 跨包计数 |
| 51 | code-style.md | `go/analysis` facts 跨包传递；`-vettool` 接入；SSA 型分析器 |
| 52 | unit-test.md | `M.Run` 子测试调度与 `t.Parallel` 信号量；`TestMain` 与覆盖率插桩交互 |
| 53 | mock-test.md | itab/iface 内存布局对 mock 的约束（呼应第 30 讲）；gomonkey 机器码改写与平台相关风险 |
| 54 | bench-fuzz.md | fuzz coordinator/worker 进程模型与语料 minimize；`-coverpkg` 跨包插桩；benchstat 统计模型 |
| 55 | logging.md | `WithAttrs`/`WithGroup`/`ReplaceAttr`；zap `CheckedEntry` 池化；`io.Writer` → `write(2)` 与 `O_APPEND` 原子追加 |
| 56 | config.md | `atomic.Pointer[T]` / CAS 循环；`sync.Map` 与整份替换的适用边界 |
| 57 | error-design.md | 自定义 `Is(error) bool` 优先级；多 `%w` 的 `wrapErrors` 结构；错误链成环与 `errors.Join` |
| 58 | patterns-design.md | `doSlow` 完整源码；wire provider 图解析；Option 闭包逃逸的 SSA 视角 |
| 59 | profiling.md | `runtime/trace` 事件格式与 `go tool trace` 视图；`GODEBUG=memprofilerate` 实测；eBPF/perf OS 层采样 |
| 60 | cicd.md | `go generate` 环境变量与 `-run` 过滤；`-X` 与 `-s -w` 符号裁剪；`dep`/`vcs` buildinfo 字段；可复现构建与 SLSA |

## 交付要求

1. 每讲按上表选 1–2 个候选写成**新的 `###` 子节**，必须是推导而非结论罗列；
   能算的给算式与代入值，能验的给命令 + 输出形态 + 逐字段解释。
2. 实验角度不得与前两版重复（前两版已用过：`-gcflags=-m/-S`、`GODEBUG=gctrace/inittrace/schedtrace`、
   `go tool compile -S`、`nm -size`、`unsafe.Sizeof`、`runtime/metrics`、`go test -x`、
   `go tool cover -func`、`go tool pprof -raw`、`go version -m`、`go mod download` 等）。
3. 只插入、不删改；不新增 `##` 二级标题；不动 frontmatter / StageHeader / 原有代码组件 /
   「配套示例工程」Callout / 下一讲链接。
4. 报告里必须列出**本轮补完后仍未展开的点**，作为再下一版候选。
