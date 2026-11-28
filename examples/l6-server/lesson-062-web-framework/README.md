# 第 062 讲 · 路由与框架：Gin / Echo / Chi

- **阶段**：L6 · 服务端与数据
- **目标**：按场景选框架而不是凭习惯
- **知识点**：路由树与分组 / 绑定与校验 / 中间件生态 / 三者对比 / 性能不是唯一指标
- **教程正文**：[第 062 讲 · 路由与框架：Gin / Echo / Chi](/server/web-framework)
- **GitHub 目录**：[l6-server/lesson-062-web-framework](https://github.com/lfire/go/tree/main/examples/l6-server/lesson-062-web-framework)

## 运行

在 `examples/l6-server` 目录下执行：

```bash
go run ./lesson-062-web-framework/demo-01
go run ./lesson-062-web-framework/demo-02
go run ./lesson-062-web-framework/demo-03
go test -vet=off ./lesson-062-web-framework/...
```

## 文件说明

| 目录 | 内容 |
| --- | --- |
| `demo-01/` | 章节第 1 段 Go 示例，可直接 `go run` |
| `demo-02/` | 章节第 2 段 Go 示例，可直接 `go run` |
| `demo-03/` | 章节第 3 段 Go 示例，可直接 `go run` |
| `case-04/` | 章节第 4 段测试 / 基准，`go test` 运行 |

> 章节内的代码与讲解仍按教学需要完整保留；这里提供的是可 clone、可运行的工程化版本。
