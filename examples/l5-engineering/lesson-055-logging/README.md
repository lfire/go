# 第 055 讲 · 日志：slog / zap 与结构化采样

- **阶段**：L5 · 工程化与质量
- **目标**：让线上问题可从日志还原
- **知识点**：结构化日志 / 级别与上下文 / trace_id 关联 / 性能与采样 / 日志与隐私
- **教程正文**：[第 055 讲 · 日志：slog / zap 与结构化采样](/engineering/logging)
- **GitHub 目录**：[l5-engineering/lesson-055-logging](https://github.com/lfire/go/tree/main/examples/l5-engineering/lesson-055-logging)

## 运行

在 `examples/l5-engineering` 目录下执行：

```bash
go run ./lesson-055-logging/demo-01
go run ./lesson-055-logging/demo-02
go run ./lesson-055-logging/demo-03
go run ./lesson-055-logging/demo-04
go run ./lesson-055-logging/demo-05
go run ./lesson-055-logging/demo-06
go run ./lesson-055-logging/demo-07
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

> 章节内的代码与讲解仍按教学需要完整保留；这里提供的是可 clone、可运行的工程化版本。
