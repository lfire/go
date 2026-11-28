# 填空题逐空解析（:explains）数据补强 · 任务分组

## 目标

`FillBlank.vue` 已新增 `explains` 属性，用于「按空展示答案与解析」。需要为全站 47 道
填空题补上逐空解析，让每个空都有自己对应的「为什么填这个」。

## 做法（严格遵守）

对每个文件里的每一个 `<FillBlank ... />` 标签：

1. 数出 `tpl` 属性里 `___` 的个数 N（就是空数）。
2. 新增一个属性 `:explains='[...]'`，数组长度**必须恰好等于 N**，第 i 项对应第 i 个空。
3. 每条解析 20~60 字，对应该空的正确答案，说明「为什么填它」；可带一个可验证的小例子、
   边界条件或常见误解，但不要复述答案本身、不要空话。
4. 要与原 `answers`、`explain`、`tpl` 的语义一致，结合该讲知识点，不要编造不存在的 API。
5. **只新增这一个属性**，不得改动 tpl / answers / hint / explain / no 等任何原有内容，
   不得改动文件中其它文字、代码与组件。

### 格式红线（违反会直接导致构建失败）

- `<FillBlank ... />` 标签必须**写在同一行**，不许换行。
- `:explains='[...]'` 外层单引号、内层双引号；数组里的换行一律写字面 `\n`，禁止真实换行。
- 解析文本里**禁止出现单引号 `'`**（会破坏属性边界），需要引号时用中文引号「」。
- 解析文本里禁止裸 `<` `>`（用中文表述或 `&lt;` `&gt;`），禁止出现 `{{ }}`。
- 禁止「待编写 / TODO / 占位」。

### 示例

原标签：
```
<FillBlank no="5-1" tpl="var 是___，:= 是___。" :answers='["显式声明","短声明加推断"]' explain="..." />
```
补成：
```
<FillBlank no="5-1" tpl="var 是___，:= 是___。" :answers='["显式声明","短声明加推断"]' explain="..." :explains='["var 只声明变量、类型可省略而由字面量推断，适用于包级变量与需要零值的场景。","短声明同时完成声明与赋值，只能在函数内使用，且左侧至少有一个新变量。"]' />
```

## A 组（16 文件 / 17 题）

docs/guide/opening.md, docs/guide/toolchain.md, docs/foundation/numeric.md, docs/foundation/callables.md, docs/core/escape-analysis.md, docs/core/interface-internals.md, docs/microservice/rpc-basics.md, docs/distributed/distributed-tx.md, docs/distributed/raft.md, docs/distributed/kubernetes.md, docs/projects/cli-todo.md, docs/projects/net-image-server.md, docs/projects/concurrent-crawler.md, docs/projects/kv-2-network.md, docs/projects/micro-ecommerce.md, docs/projects/ai-gateway.md

## B 组（15 文件 / 15 题）

docs/guide/setup.md, docs/foundation/concepts.md, docs/foundation/strings.md, docs/foundation/packages.md, docs/core/slice-internals.md, docs/core/string-internals.md, docs/distributed/cap-base.md, docs/distributed/distributed-id.md, docs/distributed/high-availability.md, docs/distributed/gitops.md, docs/projects/cli-codegen.md, docs/projects/data-log-etl.md, docs/projects/concurrent-scheduler.md, docs/projects/kv-3-async.md, docs/projects/micro-seckill.md

## C 组（15 文件 / 15 题）

docs/guide/hello.md, docs/foundation/variables.md, docs/foundation/memory.md, docs/foundation/capstone.md, docs/core/map-internals.md, docs/server/rest-api.md, docs/distributed/distributed-lock.md, docs/distributed/sharding.md, docs/distributed/docker.md, docs/distributed/sre.md, docs/projects/net-shortlink.md, docs/projects/data-sql-tool.md, docs/projects/kv-1-memory.md, docs/projects/kv-4-distributed.md, docs/projects/cloud-operator.md

## 交付报告

报告：每组处理了多少题、数组长度与空数是否全部一致、自检结果。不要贴正文。
