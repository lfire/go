# 第 067 讲 · Redis 缓存：穿透 / 击穿 / 雪崩与一致性

- **阶段**：L6 · 服务端与数据
- **目标**：把缓存用对而不是用多
- **知识点**：缓存模式 / 三大经典问题 / TTL 抖动 / 双写一致 / 分布式锁初探 / 热 key
- **教程正文**：[第 067 讲 · Redis 缓存：穿透 / 击穿 / 雪崩与一致性](/server/redis)
- **GitHub 目录**：[l6-server/lesson-067-redis](https://github.com/lfire/go/tree/main/examples/l6-server/lesson-067-redis)

## 运行

在 `examples/l6-server` 目录下执行：

```bash
go run ./lesson-067-redis/demo-02
go test -vet=off ./lesson-067-redis/...

# 下面这些示例需要先在本机启动对应的外部服务，没起服务时请跳过：
#   Redis      → docker run -d -p 6379:6379 redis:7
#   Kafka      → 起一个单节点 Kafka/Redpanda 在 9092
#   ES         → docker run -d -p 9200:9200 elasticsearch:8
#   go run ./lesson-067-redis/demo-01
#   go run ./lesson-067-redis/demo-03
```

## 文件说明

| 目录 | 内容 |
| --- | --- |
| `demo-01/` | 章节第 1 段 Go 示例，需先起服务再运行（**需外部服务**，未启动时会连接失败，属正常；零基础可先跳过） |
| `demo-02/` | 章节第 2 段 Go 示例，可直接 `go run` |
| `demo-03/` | 章节第 3 段 Go 示例，需先起服务再运行（**需外部服务**，未启动时会连接失败，属正常；零基础可先跳过） |
| `case-04/` | 章节第 4 段测试 / 基准，`go test` 运行 |

> 章节内的代码与讲解仍按教学需要完整保留；这里提供的是可 clone、可运行的工程化版本。
