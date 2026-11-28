# L7 · RPC 与微服务 示例工程

本目录对应教程 **L7** 的 11 讲，一个 Go module，
每讲一个子目录，里面的 `demo-NN/` 可直接 `go run`。

```bash
# 在 examples/l7-microservice 目录下执行（若还在仓库根目录，先 cd examples/l7-microservice）
go build ./...
go test -vet=off ./...
```

> 少数 `demo-NN/` 是章节里刻意演示错误写法的教学片段，`go vet` 会告警；批量验证请用 `-vet=off`，单个 demo 仍可直接 `go run`。

> 版本要求以本目录 `go.mod` 的 `go` 指令为准：部分阶段因新版第三方依赖会要求更高的 Go 版本，遇到 `requires go >= X` 时按提示升级工具链即可；具体版本分组见[总索引](./../README.md)。

| 讲次 | 目录 | 主题 |
| --- | --- | --- |
| 072 | [`lesson-072-rpc-basics`](./lesson-072-rpc-basics/README.md) | RPC 原理与自研最小 RPC |
| 073 | [`lesson-073-protobuf`](./lesson-073-protobuf/README.md) | Protobuf 与 gRPC 四种流 |
| 074 | [`lesson-074-grpc-advanced`](./lesson-074-grpc-advanced/README.md) | gRPC 拦截器、metadata、错误与超时 |
| 075 | [`lesson-075-discovery`](./lesson-075-discovery/README.md) | 服务注册发现与健康检查 |
| 076 | [`lesson-076-load-balance`](./lesson-076-load-balance/README.md) | 负载均衡与 resolver 源码 |
| 077 | [`lesson-077-config-center`](./lesson-077-config-center/README.md) | 配置中心与动态配置 |
| 078 | [`lesson-078-gateway`](./lesson-078-gateway/README.md) | API 网关、鉴权与限流 |
| 079 | [`lesson-079-resilience`](./lesson-079-resilience/README.md) | 熔断、降级、重试与雪崩防护 |
| 080 | [`lesson-080-tracing`](./lesson-080-tracing/README.md) | OpenTelemetry 链路追踪 |
| 081 | [`lesson-081-metrics`](./lesson-081-metrics/README.md) | Prometheus / Grafana 与 RED 指标 |
| 082 | [`lesson-082-framework`](./lesson-082-framework/README.md) | 自研微服务框架：从 0 到 1 |
