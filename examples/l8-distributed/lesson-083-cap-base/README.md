# 第 083 讲 · CAP / BASE 与一致性模型

- **阶段**：L8 · 分布式与云原生
- **目标**：建立分布式系统的判断框架
- **知识点**：CAP 的准确含义 / 一致性强弱谱系 / BASE 与最终一致 / 分区与容错 / 设计取舍案例
- **教程正文**：[第 083 讲 · CAP / BASE 与一致性模型](/distributed/cap-base)
- **GitHub 目录**：[l8-distributed/lesson-083-cap-base](https://github.com/lfire/go/tree/main/examples/l8-distributed/lesson-083-cap-base)

## 运行

在 `examples/l8-distributed` 目录下执行：

```bash
go run ./lesson-083-cap-base/demo-01
go run ./lesson-083-cap-base/demo-02
go run ./lesson-083-cap-base/demo-03
go run ./lesson-083-cap-base/demo-04
go test -vet=off ./lesson-083-cap-base/...
```

## 文件说明

| 目录 | 内容 |
| --- | --- |
| `demo-01/` | 章节第 1 段 Go 示例，可直接 `go run` |
| `demo-02/` | 章节第 2 段 Go 示例，可直接 `go run` |
| `demo-03/` | 章节第 3 段 Go 示例，可直接 `go run` |
| `demo-04/` | 章节第 4 段 Go 示例，可直接 `go run` |
| `case-05/` | 章节第 5 段测试 / 基准，`go test` 运行 |

> 章节内的代码与讲解仍按教学需要完整保留；这里提供的是可 clone、可运行的工程化版本。
