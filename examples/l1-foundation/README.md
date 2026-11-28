# L1 · 编程地基 示例工程

本目录对应教程 **L1** 的 8 讲，一个 Go module，
每讲一个子目录，里面的 `demo-NN/` 可直接 `go run`。

```bash
# 在 examples/l1-foundation 目录下执行（若还在仓库根目录，先 cd examples/l1-foundation）
go build ./...
go test -vet=off ./...
```

> 少数 `demo-NN/` 是章节里刻意演示错误写法的教学片段，`go vet` 会告警；批量验证请用 `-vet=off`，单个 demo 仍可直接 `go run`。

> 版本要求以本目录 `go.mod` 的 `go` 指令为准：部分阶段因新版第三方依赖会要求更高的 Go 版本，遇到 `requires go >= X` 时按提示升级工具链即可；具体版本分组见[总索引](./../README.md)。

| 讲次 | 目录 | 主题 |
| --- | --- | --- |
| 005 | [`lesson-005-concepts`](./lesson-005-concepts/README.md) | 程序、数据、值与类型 |
| 006 | [`lesson-006-variables`](./lesson-006-variables/README.md) | 变量、常量、iota 与作用域 |
| 007 | [`lesson-007-numeric`](./lesson-007-numeric/README.md) | 数值、布尔、字符与类型转换 |
| 008 | [`lesson-008-strings`](./lesson-008-strings/README.md) | 字符串、rune 与高效拼接 |
| 009 | [`lesson-009-memory`](./lesson-009-memory/README.md) | 栈、堆、值语义与指针 |
| 010 | [`lesson-010-callables`](./lesson-010-callables/README.md) | 函数、多返回值、变参与闭包 |
| 011 | [`lesson-011-packages`](./lesson-011-packages/README.md) | 包、模块与依赖管理 |
| 012 | [`lesson-012-capstone`](./lesson-012-capstone/README.md) | 阶段综合：CLI 单位换算器 |
