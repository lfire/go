# L0 · 导学与学习路线 示例工程

本目录对应教程 **L0** 的 4 讲，一个 Go module，
每讲一个子目录，里面的 `demo-NN/` 可直接 `go run`。

```bash
# 在 examples/l0-guide 目录下执行（若还在仓库根目录，先 cd examples/l0-guide）
go build ./...
go test -vet=off ./...
```

> 少数 `demo-NN/` 是章节里刻意演示错误写法的教学片段，`go vet` 会告警；批量验证请用 `-vet=off`，单个 demo 仍可直接 `go run`。

> 版本要求以本目录 `go.mod` 的 `go` 指令为准：部分阶段因新版第三方依赖会要求更高的 Go 版本，遇到 `requires go >= X` 时按提示升级工具链即可；具体版本分组见[总索引](./../README.md)。

| 讲次 | 目录 | 主题 |
| --- | --- | --- |
| 001 | [`lesson-001-opening`](./lesson-001-opening/README.md) | 开篇：Go 是什么，为什么值得学 |
| 002 | [`lesson-002-setup`](./lesson-002-setup/README.md) | 装好环境：工具链、工作区与 Modules |
| 003 | [`lesson-003-hello`](./lesson-003-hello/README.md) | 第一行 Go 代码：从源码到可执行文件 |
| 004 | [`lesson-004-toolchain`](./lesson-004-toolchain/README.md) | 工具链全景：build / test / fmt / vet / mod |
