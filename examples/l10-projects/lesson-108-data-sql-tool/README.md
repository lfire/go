# 第 108 讲 · 实战 06 · CSV / SQL 查询工具

- **阶段**：L10 · 工程实战
- **目标**：一套 AST 适配多种数据源
- **知识点**：表达式与 AST / 执行计划 / 多数据源适配 / 流式结果 / 测试策略
- **教程正文**：[第 108 讲 · 实战 06 · CSV / SQL 查询工具](/projects/data-sql-tool)
- **GitHub 目录**：[l10-projects/lesson-108-data-sql-tool](https://github.com/lfire/go/tree/main/examples/l10-projects/lesson-108-data-sql-tool)

## 运行

在 `examples/l10-projects` 目录下执行：

```bash
go run ./lesson-108-data-sql-tool/demo-01
go run ./lesson-108-data-sql-tool/demo-02
go run ./lesson-108-data-sql-tool/demo-03
go run ./lesson-108-data-sql-tool/demo-04
go run ./lesson-108-data-sql-tool/demo-05
go run ./lesson-108-data-sql-tool/demo-06
go run ./lesson-108-data-sql-tool/demo-07
go run ./lesson-108-data-sql-tool/demo-08
go run ./lesson-108-data-sql-tool/demo-09
go test -vet=off ./lesson-108-data-sql-tool/...
```

## 文件说明

| 目录 | 内容 |
| --- | --- |
| `demo-01/` | 章节第 1 段 Go 示例，可直接 `go run` |
| `demo-02/` | 章节第 2 段 Go 示例，可直接 `go run` |
| `demo-03/` | 章节第 3 段 Go 示例，可直接 `go run` |
| `demo-04/` | 章节第 4 段 Go 示例，可直接 `go run` |
| `demo-05/` | 章节第 5 段 Go 示例，可直接 `go run` |
| `demo-06/` | 章节第 6 段 Go 示例，可直接 `go run` |
| `demo-07/` | 章节第 7 段 Go 示例，可直接 `go run` |
| `demo-08/` | 章节第 8 段 Go 示例，可直接 `go run` |
| `demo-09/` | 章节第 9 段 Go 示例，可直接 `go run` |
| `case-10/` | 章节第 10 段测试 / 基准，`go test` 运行 |

> 章节内的代码与讲解仍按教学需要完整保留；这里提供的是可 clone、可运行的工程化版本。
