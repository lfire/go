# 第 115 讲 · 实战 13 · 电商微服务系统

- **阶段**：L10 · 工程实战
- **目标**：走完一个企业级系统的全流程
- **知识点**：服务拆分与契约 / 用户/商品/订单/库存 / gRPC + HTTP 网关 / 分布式事务 / 搜索与联调
- **教程正文**：[第 115 讲 · 实战 13 · 电商微服务系统](/projects/micro-ecommerce)
- **GitHub 目录**：[l10-projects/lesson-115-micro-ecommerce](https://github.com/lfire/go/tree/main/examples/l10-projects/lesson-115-micro-ecommerce)

## 运行

在 `examples/l10-projects` 目录下执行：

```bash
go run ./lesson-115-micro-ecommerce/demo-01
go run ./lesson-115-micro-ecommerce/demo-02
go run ./lesson-115-micro-ecommerce/demo-03
go run ./lesson-115-micro-ecommerce/demo-04
go run ./lesson-115-micro-ecommerce/demo-05
go run ./lesson-115-micro-ecommerce/demo-06
go run ./lesson-115-micro-ecommerce/demo-07
go run ./lesson-115-micro-ecommerce/demo-09
go run ./lesson-115-micro-ecommerce/demo-10
go test -vet=off ./lesson-115-micro-ecommerce/...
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
| `demo-09/` | 章节第 9 段 Go 示例，可直接 `go run` |
| `demo-10/` | 章节第 10 段 Go 示例，可直接 `go run` |
| `case-08/` | 章节第 8 段测试 / 基准，`go test` 运行 |

> 章节内的代码与讲解仍按教学需要完整保留；这里提供的是可 clone、可运行的工程化版本。
