# 第 103 讲 · 实战 01 · 待办清单 CLI

- **阶段**：L10 · 工程实战
- **目标**：从零交付一个能进脚本、抗崩溃、可发布的命令行工具
- **知识点**：cobra 命令树 / JSON 持久化 / 错误与退出码 / 单元测试 / 发布与安装
- **教程正文**：[第 103 讲 · 实战 01 · 待办清单 CLI](/projects/cli-todo)
- **GitHub 目录**：[l10-projects/lesson-103-cli-todo](https://github.com/lfire/go/tree/main/examples/l10-projects/lesson-103-cli-todo)

## 运行

在 `examples/l10-projects` 目录下执行：

```bash
go run ./lesson-103-cli-todo/demo-01
go run ./lesson-103-cli-todo/demo-02
go run ./lesson-103-cli-todo/demo-03
go run ./lesson-103-cli-todo/demo-04
go run ./lesson-103-cli-todo/demo-05
go run ./lesson-103-cli-todo/demo-06
go run ./lesson-103-cli-todo/demo-07
go run ./lesson-103-cli-todo/demo-08
go run ./lesson-103-cli-todo/demo-10
go test -vet=off ./lesson-103-cli-todo/...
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
| `demo-10/` | 章节第 10 段 Go 示例，可直接 `go run` |
| `case-09/` | 章节第 9 段测试 / 基准，`go test` 运行 |

> 章节内的代码与讲解仍按教学需要完整保留；这里提供的是可 clone、可运行的工程化版本。
