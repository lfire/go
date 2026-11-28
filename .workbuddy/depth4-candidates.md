# 再下一版推导候选（第三版补完后「仍未展开」的点）

来源：L3 / L5 第三版写手逐讲列出的未展开点，两份合并。方向不变——
L3 继续往源码符号的下一层推，L5 继续往工具链 / 运行时 / OS 层推；
每条都要能落成「机制 → 可观察行为 → 可证伪实验」，不重复前三版。

## L3 核心机制（26–37）

| 讲 | 仍未展开的下一层 |
| --- | --- |
| 26 | `assignParam` 的 `RegAmounts` 溢出后 spill slot 与 `FrameOffset` 布局；`RegArgs.Ptrs`/`ReturnIsPtr` 位图在 `reflectcall` 的 `spillArgs`/`unspillArgs`、`symABIs.GenABIWrappers` 生成 `.abi0` 的条件；含浮点字段结构体递归切换两套寄存器堆的规则（`GOEXPERIMENT=regabiargs/regabiwrappers` 过渡史） |
| 27 | `escape/graph.go` 的 `location.attrs` 四类标签与 `solve.go` 的 `b.outlives(root,l)` 判定；跨包摘要 `paramEsc`/`funcTag` 编码、`//go:noescape`、`//go:uintptrescapes`、`batch`/`inMutualBatch` 闭包互递归；`devirtualize/pgo.go` 的 `candHotEdgeMap` 去虚拟化把 `moved to heap` 改写回栈的完整实测 |
| 28 | `mbitmap.go` 的 `typePointers.next`/`KindGCProg` 回退、`bulkBarrierPreWriteSrcOnly` 的 `doubleCheck` 与 `wbBufFlush`；`growslice` 的 `maxAlloc`/`overflow`、`roundupsize(capmem,noscan)`、`reflect_growslice`/`slices.Grow` 调用点差异；`memclrNoHeapPointers` 边界算式与 `mallocgc(...,needzero)` 代入 |
| 29 | `internal/runtime/maps/map.go` 的 `globalDepth`/`depthToShift=64-globalDepth`、`installTableSplit` 目录翻倍、`table.split` 的 `localDepthMask` 位分裂；`table.go` 的 `Iter.Next` 在分裂期用 `clearSeq`/`grownKeyElem` 保证不丢不重；`growToSmall`/`growToTable` 阈值、`ctrlDeleted` 墓碑清理、SIMD `ctrlGroupMatchH2` 与可移植实现的假阳性对照 |
| 30 | `iface.go` 的 `itabInit(m,true)` 方法集匹配、`TypeAssertionError` 构造、`canfail` 负缓存（`m.Fun[0]==0`）；`interfacetype.mhash`/`_type.Hash` 在 `reflectdata` 的编译期生成、`itab.Hash` 与 `itabHashFunc` 的区别；`assertE2I2`/`assertI2I` 汇编降级与 `convTstring`/`convTslice`/`convTnoptr` 分配分支 |
| 31 | `rawstringtmp`/`rawstring` 的 `tmpBuf` 判定本身与 `buf==nil` 退堆条件（前三版刻意避开 32 字节阈值）；`stringDataOnStack` 与 `count==1 && !stringDataOnStack(a[idx])` 省略例外；`runtime/memequal_*` 与 `internal/bytealg` 平台特化、常量比较展开的长度上限 |
| 32 | `mheap.sysAlloc` 的 `arenaHints` 地址选择、`heapArenaAlloc` 元数据与 `mheap_.arenas` 索引填充；`mpagealloc.go` 的 `pageAlloc.grow`/`pallocChunkPages`、scavenge 位图与 `heapReleased`/`heapFree`/`heapInUse` 记账；`mcentral.deductSweepCredit` 清扫信用与 `spanSet` 的 `spine`/`spanBudget=100` 来源 |
| 33 | `mgcpacer.endCycle` 的 `consMark` 估计、`triggerRatio` 迭代收敛与 `commit`/`gcPercentHeapGoal.Load()`；`gcCPULimiterState.limiting()`/`update` 与 `assistQueue`/`gcParkAssist` 唤醒；`mbarrier.go` 的 `wbBufFlush`、`gcWriteBarrier` 汇编与 `gcDrainN` 的 `heapScanWork` 换算 |
| 34 | `FUNCDATA_OpenCodedDeferInfo` 的 varint 编码、`ssagen` 的 `openDeferInfo` 布局与 `deferBitsOffset`/`slotsOffset`；`savedOpenDeferState` 在嵌套 panic / `Goexit` / `recovery()` 组合下的恢复（`p.goexit`、`unwindm`、`deferreturn:true`）；`nextDefer` 的 `d.rangefunc`/`deferconvert` 特判与 range-over-func 交互 |
| 35 | `runtime.main` 中 `doInit` 之后的 `gcenable()`、`mainStarted`、`exitHooks`、`forcegcperiod`/`sysmon` 注册；`moduledataverify`/`typelinksinit`/`itabsinit`/`stkobjinit` 各填充的字段（与第 30 讲 `itabsinit` 合流）；`procresize` 的 P/`allp` 与 `GOMAXPROCS` 分支、`osinit` 的 `ncpu`/`physPageSize` darwin 来源 |
| 36 | `prove` 的 `poset`、`cse` 的 value numbering、`regalloc` 线性扫描与寄存器合并（前三版只给 pass 顺序与耗时）；`cmd/link/internal/ld` 的重定位、`pclntab` 生成与死代码消除、`-d=ssa/all/dump=函数名` 逐轮 IR 对比；`interleaved.DevirtualizeAndInlinePackage`、`inlheur/scoring.go` 各启发式与 `-d=inlscoreadj` |
| 37 | `cgoCheckArg` 对 `KindGCProg`/接口/切片/数组的递归分支、`cgoCheckResult` 与 `cgoCheckPointerFail`/`cgoResultFail` 全部触发路径（本版只测 `cgoCheckPtrWrite`）；`_cgo_panic`/`crosscall2` 在 `runtime/cgo/asm_arm64.s` 的参数封送、SWIG 第四参数 `framesize` 兼容；`runtime.Pinner` 的 `isPinned`/`ref`、`cgocheck==1` 默认分支与 `_cgoCheckPointer` 生成条件 |

## L5 工程化与质量（50–60）

| 讲 | 仍未展开的下一层 |
| --- | --- |
| 50 | `-coverpkg` 跨包计数（部分已在 54 落地）；`go list -json` 的 `ImportMap`/`Standard`/`Module` 与 buildid 图；`go list -deps -test` 测试变体包；`go mod graph` 与 MVS 选择；`internal` 在跨 module 边界失效的机制 |
| 51 | `Analyzer.RunDespiteErrors` 与 `inspect.Analyzer`；facts 的 gob 编码与跨分析器版本兼容；`go vet -json` 结构化诊断；SSA 分析器（nilness/lostcancel）的 `buildssa` 数据流；`unitchecker.SucceedOnTypecheckFailure` 与 GOCACHE 中 `vetx` 缓存键 |
| 52 | `t.Cleanup` 的 LIFO 栈与 `tRunner` goroutine 模型；`-shuffle` 随机种子与注册表重排；`-count` 结果缓存 key 构成（呼应 50 讲 GOCACHE）；`t.Setenv` 与并行祖先的检查链；`t.Deadline`/`-timeout` 超时机制 |
| 53 | gomonkey 私有方法打桩（`creflect`）；`ApplyFuncVar`/`ApplyFuncSeq`；`-race`/`-cover` 插桩与 `.text` 覆写冲突的汇编证据；amd64 上真实 objdump 实测（本版桩字节取自源码）；`itabTable` 哈希与 `getitab`（呼应 30 讲） |
| 54 | fuzz mutator 具体算子与 `coverageSnapshot` 8 位计数器压缩；`-fuzzminimizetime`/`MinimizeLimit`；GOCACHE/fuzz 缓存目录与跨机器语料共享；benchstat 的 bootstrap 置信区间与多重比较校正；`-covermode=atomic` 跨包并发 |
| 55 | `slog.Record` 的 `front [5]Attr → back` 迁移与 `LogValuer` 惰性求值；`LevelVar` 动态级别；自定义 `Handle` 对空 group key 的内联规则；`CheckedEntry` 的 `CheckWriteAction`/`after` hook；`O_APPEND` 超过单次 write 上限的交错实测与 pipe 的 `PIPE_BUF`；轮转 rename 后 fd 行为 |
| 56 | `atomic.Pointer` 的 `Swap`/`CompareAndSwap` 内存序汇编；`sync.Map` 的 `expunged`/`dirtyLocked` 浅拷贝与删除路径；`missLocked` 阈值实测（本版仅公式）；`sync.OnceValues` 泛型单例；`atomic.Value` 在 32 位平台的 64 位对齐陷阱；viper `WatchConfig` 的 fsnotify 一致性 |
| 57 | `errors.As` 的反射 `assignableTo` 与自定义 `As(any) bool`；`isComparable=false` 时跳过 `==`；多 `%w` 的 `p.reordered`/`slices.Sort` 参数重排；`errors.Join` 的 `Error()` 拼接与 `unsafe.String`；`Unwrap() []error` 树在循环引用/超深链下的栈与遍历、成环时 `As` 的表现 |
| 58 | **Option 闭包逃逸的 SSA 视角**（候选明确未取，首选）；`sync.OnceFunc`/`OnceValues` 完整源码；wire 真实实现（`wire.Struct`/`Value`/`Bind`、接口绑定消歧、cleanup、`ProviderSet` 作用域、`wire_gen.go` 真实错误文本与漂移实测） |
| 59 | **eBPF / perf OS 层采样**（候选明确未取）；`go tool trace` 各视图解析源码（`goroutines.go`/`gstate.go`/`mud.go`）；`trace.UserTask`/`UserRegion`/`Log` 与 `EvUserLog`；`generation`/`batch` 归并排序；`fastexprand` 泊松采样；pprof label 与 `pprof.Do`；其它 GODEBUG 采样开关 |
| 60 | `go generate` 的 `-skip`/`-n`/`-x` 与 `$GOROOT/bin` 前置于 PATH；`-X` 变量被 `-s -w` 裁剪的边界；`debug.ReadBuildInfo().Deps[].Replace` 完整字段；`-buildvcs` 调 `git status` 判定 `vcs.modified` 的实现；SLSA provenance / `cosign` / `actions/attest`；`-trimpath` 对 cgo 与 `//line` 的影响；`tool` 指令（Go 1.24）与 go.sum 校验链闭环 |

## 备注

- 标「候选明确未取 / 首选」的两条（58 Option 闭包逃逸 SSA、59 eBPF/perf）是第三版主动保留的成块主题，适合下一版优先。
- 30 与 53 都指向 `itabTable`/`getitab`，可以跨阶段合并成一次联合补强。
- 50 与 52 的 GOCACHE 缓存键、54 与 50 的 `-coverpkg` 也有交叉，合并处理能避免重复。
