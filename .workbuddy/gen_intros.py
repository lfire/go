# -*- coding: utf-8 -*-
"""从 course-spec.json 生成 11 个阶段导览页（有实质内容，不是占位）。"""
import json
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
DOCS = ROOT / "docs"
SPEC = json.loads((ROOT / ".workbuddy" / "course-spec.json").read_text(encoding="utf-8"))

META = {
    "L0": dict(
        intro="这一阶段不写复杂代码，只做三件事：看清整张学习地图、把环境真正跑通、把第一个程序的每一行都弄明白。"
              "很多人学 Go 卡在后面，不是因为语法难，而是因为第一行代码就只是照抄。我们从一开始就养成「每行都问为什么」的习惯。",
        gains=["能独立安装、升级 Go 工具链并初始化一个模块", "能解释 go run 与 go build 的区别", "知道 gofmt / go vet / go test / go mod 各自解决什么", "会用调试器打第一个断点"],
        advice="建议按顺序做完，别跳。环境相关的报错在这个阶段解决掉，后面 100 多讲才不会反复被打断。",
        diagram="hello-flow",
        quiz=("go run main.go 背后发生的是？", ["边读边解释执行，像 Python 一样", "先编译成可执行文件再运行", "把源码上传到云端编译", "直接调用操作系统的 Go 解释器"], 1,
              "Go 是编译型语言，go run 只是把「编译 + 运行」合成了一条命令。"),
        tip="如果安装时遇到网络问题，先检查 GOPROXY；国内环境建议配置为可访问的模块代理，不要靠手工下载依赖。",
    ),
    "L1": dict(
        intro="零基础最容易缺的不是语法，而是「程序在干什么」的模型。这一阶段把值、类型、内存、函数、包这些地基补齐，"
              "并且刻意用其它语言的习惯做对照 —— 知道差别在哪，才不会把别的语言写法硬套到 Go 上。",
        gains=["能解释值传递与指针的差别，判断什么时候该用指针", "能正确处理 UTF-8 中文字符串而不乱码", "能写出带多返回值与错误返回的函数", "能组织多包项目并管理依赖版本"],
        advice="每讲的代码都亲手敲一遍。特别是「栈、堆、值语义与指针」，后面 interface、逃逸分析、GC 全靠这一讲的直觉。",
        diagram="value-pointer",
        quiz=("下面哪种情况最应该用指针接收者 / 指针参数？", ["只是读一个 int", "需要修改调用方持有的那份数据", "想让代码看起来更底层", "所有情况都用指针更快"], 1,
              "指针用于共享与修改；小对象按值传递反而更利于逃逸分析与缓存友好。"),
        tip="Go 没有隐式类型转换。int 与 int64、string 与 []byte 之间都要显式写清楚，这不是啰嗦，是让代价可见。",
    ),
    "L2": dict(
        intro="这一阶段的目标是「能独立写出结构完整的小程序」。我们把 Go 最常用的数据结构、错误处理、接口与泛型一次讲透，"
              "并用两个综合项目收口：内存版 KV 存储既是练习，也是后面贯穿 4 讲的实战线起点。",
        gains=["能熟练使用切片、map、结构体与方法建模", "能用接口做抽象，而不是靠继承", "能写出可判定的错误链与资源清理代码", "能读懂并写出带类型约束的泛型代码"],
        advice="切片与接口是这一阶段的两个分水岭。遇到「结果和我想的不一样」，先去阶段三找底层解释，别靠死记规则。",
        diagram="slice-header",
        quiz=("向一个 len=2、cap=2 的切片 append 一个元素后，原切片变量会发生什么？", ["一定原地扩容", "一定分配到新数组，原切片头不变", "编译器报错", "取决于是否把 append 的结果赋回去"], 3,
              "append 可能换底层数组，必须用 s = append(s, x) 接住返回值；不接住就等于丢弃新切片头。"),
        tip="错误处理先看 errors.Is / errors.As，再考虑自定义类型；不要一上来就设计庞大的错误码体系。",
    ),
    "L3": dict(
        intro="从这里开始，我们从「会用」转向「知道为什么」。切片为什么共享、接口为什么有 nil 陷阱、GC 什么时候触发、"
              "defer 为什么变快了 —— 这些问题都能在数据结构与运行时里找到确定答案。这一阶段是后面性能调优与源码精读的地基。",
        gains=["能看懂 -gcflags=-m 的逃逸分析输出", "能解释 slice / map / interface 的内存布局", "能画出一次 GC 的三色标记过程并做基础调优", "知道编译、链接、unsafe 与 cgo 的边界成本"],
        advice="不要求背源码，重点是建立「代码 → 机器行为」的因果链。每讲配合图示看，比逐行读 runtime 源码有效得多。",
        diagram="allocator",
        quiz=("局部变量一定分配在栈上吗？", ["一定", "不一定，逃逸分析会把它放到堆", "只有用 new 才在堆", "取决于是否开启 GC"], 1,
              "编译器的逃逸分析决定变量位置：返回局部变量指针、被闭包捕获、存入 interface 等都可能让它逃逸到堆。"),
        tip="这一阶段的结论都可用命令验证：go build -gcflags=-m、go tool compile -S、go tool objdump。别只记结论。",
    ),
    "L4": dict(
        intro="Go 最吸引人的地方在这里，最容易写出隐蔽 bug 的地方也在这里。我们把 CSP 思想、GMP 调度、channel 底层、"
              "同步原语、context 与常见并发模式串成一条线，最后用 race detector 把「我以为是安全的」变成「我能证明是安全的」。",
        gains=["能画出 GMP 模型并解释一次调度循环", "能选对 channel / Mutex / atomic 并说明取舍", "能用 context 统一取消一整棵调用树", "能用 -race 定位并修复数据竞争"],
        advice="务必打开交互实验台逐语句走一遍 slice 扩容之外的两个场景：GMP 调度与 channel 收发。并发的直觉靠静态文字很难建立。",
        diagram="gmp",
        quiz=("无缓冲 channel 的发送操作在什么时刻返回？", ["把值放进缓冲区就返回", "创建 goroutine 后立即返回", "有接收者把值接走时才返回", "永远不会返回"], 2,
              "无缓冲 channel 是同步交接：发送方会阻塞到接收方就绪，两者在运行时直接配对拷贝。"),
        tip="不确定是否该用 channel 时，先问「是在传递数据，还是在传递信号，还是只是要互斥」。多数同步需求用 sync 包更直白。",
    ),
    "L5": dict(
        intro="能跑起来的代码和能交给团队维护的代码之间，隔着这一整个阶段。项目结构、规范、测试、日志、配置、错误契约、"
              "依赖注入、性能剖析、CI/CD —— 这些决定了一个 Go 项目半年后还敢不敢改。",
        gains=["能搭出依赖方向清晰的项目骨架", "能写表驱动测试、mock 外部依赖并读懂覆盖率", "能设计前后端共用的错误码与结构化日志", "能用 pprof / trace 走完一次性能诊断闭环"],
        advice="这一阶段的内容最好配一个自己的小项目同步实践：每学一讲就回去改一点，比只看例子吸收得多。",
        diagram="test-pyramid",
        quiz=("下面哪个最符合 Go 项目里「可测试性」的做法？", ["在业务函数里直接 new 一个数据库连接", "把外部依赖抽象成接口，从构造函数传入", "把所有逻辑写成包级函数", "用全局变量保存客户端"], 1,
              "依赖倒置 + 构造注入，才能在单测里替换成 mock，而不碰真实数据库或网络。"),
        tip="性能优化必须有基线：先 go test -bench，再 pprof 定位，改完用 benchstat 对比。凭感觉改代码经常会变慢。",
    ),
    "L6": dict(
        intro="进入真正的服务端开发。从 net/http 的 Handler 抽象出发，把路由、中间件、REST、长连接、数据库、缓存、"
              "消息队列、搜索、认证与文件存储逐一接上，最后你能独立交付一个生产可用的后端服务与数据访问层。",
        gains=["不依赖框架也能写清 HTTP 服务与中间件链", "能正确配置连接池、事务与 ORM", "能识别并解决缓存三大经典问题", "能设计 JWT / OAuth2 / RBAC 身份体系"],
        advice="先把 net/http 手写一遍再学框架，你会更容易看懂 Gin 的中间件与 Gin 之外的选择。数据层注意连接的生命周期。",
        diagram="http-chain",
        quiz=("sql.DB 是什么？", ["一个数据库连接", "一个线程安全的连接池", "一个 ORM 实例", "一个事务对象"], 1,
              "sql.DB 管理的是连接池，应当作为长生命周期对象复用，而不是每次查询都 Open。"),
        tip="缓存一致性没有银弹：先明确业务能接受多长的不一致窗口，再决定是删除缓存、延迟双删还是订阅 binlog。",
    ),
    "L7": dict(
        intro="这一阶段不满足于「会用 gRPC」。我们从 HTTP 推导出 RPC 要解决的问题，再一路把注册发现、负载均衡、配置中心、"
              "网关、熔断、链路追踪、指标监控补齐，最后把它们收进一个自己写的最小微服务框架。",
        gains=["能从零实现一个最小 RPC 并说明每一步的取舍", "能看懂拦截器、metadata、status 与 deadline 的传播", "能为服务加上追踪、指标与熔断", "能解释主流框架的设计并做定制"],
        advice="建议边学边画调用链图：一次请求穿过网关、服务 A、服务 B、数据库，每一步的超时与错误怎么传，画一遍就通了。",
        diagram="discovery",
        quiz=("gRPC 的 deadline 为什么要在客户端设置并沿调用链传播？", ["为了让服务端日志更好看", "避免上游已超时、下游还在无谓地消耗资源", "为了自动生成 proto 文件", "只影响序列化格式"], 1,
              "截止时间随 context 传播，各层都能及时放弃，这是防止雪崩的基础手段之一。"),
        tip="自研框架不是为了替代 kratos / go-zero，而是为了理解它们每个抽象在解决什么问题；生产环境优先用成熟方案。",
    ),
    "L8": dict(
        intro="从单机思维切换到分布式与云原生思维：网络会分区、时钟会漂移、机器会宕机。这一阶段处理一致性、事务、"
              "共识、高可用、容器、K8s、GitOps 与 SRE，目标是让你能对线上稳定性负责，而不只是把服务部署上去。",
        gains=["能用 CAP / BASE 判断一致性方案的取舍", "能设计幂等、分布式锁与最终一致事务", "能交付可复现的小镜像并部署到 K8s", "能用 SLO 与错误预算驱动稳定性决策"],
        advice="分布式部分的每个方案都要问「失败在中间会怎样」。把补偿、重试、幂等三件事想清楚，比记住框架名字重要。",
        diagram="cap",
        quiz=("发生网络分区时，CAP 告诉我们的实际取舍是？", ["C、A、P 三者必须同时满足", "放弃 P，保住 C 和 A", "P 无法放弃，只能在 C 与 A 之间权衡", "只要重试就都能满足"], 2,
              "分区是客观存在的前提，真正的设计选择是一致性优先还是可用性优先。"),
        tip="Go 静态编译 + 多阶段构建能把运行镜像压到几 MB，这既减小攻击面，也显著加快扩缩容速度。",
    ),
    "L9": dict(
        intro="资深与熟练的分水岭，是能不能解释「为什么慢」「为什么偶尔错」「改动会波及哪里」。这一阶段直接读 runtime 与"
              "编译器源码主线，配合完整性能案例、内存模型与架构演进方法，把前面所有知识收成可迁移的判断力。",
        gains=["能读懂调度器、GC、channel 的源码主路径", "能用内存模型严格判断并发代码是否正确", "能走完从 pprof 基线到验证防回归的优化闭环", "能主导模块拆分与绞杀者式重构"],
        advice="读源码先抓主流程与关键字段，不要一上来钻进每个分支。配合 GODEBUG 与 trace 观察真实行为，理解会快很多。",
        diagram="runtime-startup",
        quiz=("Go 内存模型里，什么才构成可靠的 happens-before？", ["两个 goroutine 的语句按源码顺序写", "同一次运行里先执行完就一定能被看到", "channel 收发、Mutex 加锁解锁、Once 等同步操作建立的序", "只要变量是 volatile 类型"], 2,
              "没有同步关系就没有顺序保证；数据竞争下程序行为是未定义的，不能靠观测结果推断。"),
        tip="这一阶段建议配合官方源码与提案（Go proposal / design doc）一起看，能理解设计取舍而不只是实现细节。",
    ),
    "L10": dict(
        intro="知识不用就会忘。这一阶段把前十个阶段的能力放进 10 类真实工程场景里反复使用：从 CLI 与代码生成器，"
              "到网络服务、数据管道、并发系统、存储中间件、微服务、云原生与 AI 工程。难度按 ★ 到 ★★★★★ 递进，"
              "其中 KV Server 是一条贯穿 4 讲的演进线，同一个系统从内存版一路长到分片复制与 Raft。",
        gains=["能独立完成从需求、设计、编码到压测的完整项目", "能对比同一问题的多种架构并说明取舍", "能把并发、错误、可观测性等能力组合使用", "能形成可展示、可复盘的作品集"],
        advice="不要照抄代码。每个项目先自己写一版设计（接口、数据结构、失败路径），再对照教程里的实现找差异，收获最大。",
        diagram="architecture-layer",
        quiz=("把一个单机 KV 演进成分布式 KV，最先应该明确的是？", ["用哪个 Web 框架", "一致性与可用性的目标，以及失败模型", "日志用什么颜色", "是否使用泛型"], 1,
              "分布式系统的设计起点是失败模型与一致性目标，它决定了复制、分片、冲突处理等所有后续选择。"),
        tip="项目页给的是架构蓝图与关键实现，真正的成长来自自己补全边界条件、写测试、做压测并复盘。",
    ),
}

PRACTICE_LINK = "/practice/"


def build(st):
    sid = st["id"]
    m = META[sid]
    lessons = [l for l in SPEC["lessons"] if l["stage"] == sid]
    nums = [l["num"] for l in lessons]
    first, last = min(nums), max(nums)
    level_min, level_max = min(l["level"] for l in lessons), max(l["level"] for l in lessons)
    total_min = sum(l["minutes"] for l in lessons)
    idx = [i for i, s in enumerate(SPEC["stages"]) if s["id"] == sid][0]
    prev_st = SPEC["stages"][idx - 1] if idx > 0 else None
    next_st = SPEC["stages"][idx + 1] if idx < len(SPEC["stages"]) - 1 else None
    stars = "★" * level_max + "☆" * (5 - level_max)

    L = []
    L += ["---", f"title: {st['label']} · 阶段导览", f"description: {st['goal']}", "---", ""]
    L += [f"<StageHeader stage=\"{st['id']} · {st['short']}\" level=\"{'★' * level_min}~{stars}\" "
          f"time=\"约 {total_min} 分钟\" goal=\"{st['goal']}\" prereq=\"{'无' if not prev_st else prev_st['short']}\" />", ""]
    L += [f"# {st['label']}", "", f"> {m['intro']}", ""]
    L += ["## 这一阶段学完你能做什么", ""]
    items = ",".join('"%s"' % g.replace('"', '\\"') for g in m["gains"])
    L += [f"<CheckList id=\"goal-{sid}\" title=\"阶段目标\" :items='[{items}]' />", ""]
    L += ["<ConceptDiagram type=\"%s\" title=\"%s\" />" % (m["diagram"], st["label"] + " · 一张图先看全貌"), ""]
    L += ["## 讲次安排", "",
          f"本阶段共 **{len(lessons)} 讲**（第 {first:03d}–{last:03d} 讲），合计约 {total_min} 分钟，难度 {level_min}–{level_max} 级。", "",
          "| 讲次 | 标题 | 难度 | 时长 | 核心要点 |", "| --- | --- | --- | --- | --- |"]
    for l in lessons:
        st_level = "★" * l["level"] + "☆" * (5 - l["level"])
        L.append(f"| {l['num']:03d} | [{l['title']}]({l['path']}) | {st_level} | {l['minutes']} 分钟 | "
                 + " · ".join(l["topics"][:3]) + " |")
    L += ["", "## 怎么学这一阶段", "", m["advice"], ""]
    L += ["<Callout type=\"warn\" title=\"最容易踩的坑\" text=\"%s\" />" % m["tip"], ""]
    q, opts, ans, explain = m["quiz"]
    opt_json = ",".join('"%s"' % o.replace('"', '\\"') for o in opts)
    L += ["## 阶段前测（不记分，先猜再看解析）", "",
          f"<Predict no=\"{sid}-pre\" q=\"{q}\" :options='[{opt_json}]' answer=\"{ans}\" explain=\"{explain}\" />", ""]
    L += ["## 全站学习进度", "", "<ProgressTracker />", ""]
    links = []
    if prev_st:
        links.append(f"[← 上一阶段：{prev_st['label']}](/{prev_st['dir']}/)")
    links.append(f"[第 {first:03d} 讲开始 →]({lessons[0]['path']})")
    if next_st:
        links.append(f"[下一阶段：{next_st['label']}](/{next_st['dir']}/)")
    L += [" · ".join(links), ""]
    return "\n".join(L)


def main():
    for st in SPEC["stages"]:
        d = DOCS / st["dir"]
        d.mkdir(parents=True, exist_ok=True)
        (d / "index.md").write_text(build(st), encoding="utf-8")
        print("generated", st["dir"] + "/index.md")
    # 工程实战栏目额外挂上场景矩阵（覆盖式追加到导览页）
    p = DOCS / "projects" / "index.md"
    s = p.read_text(encoding="utf-8")
    extra = """
## 场景地图：分类 × 难度

<ScenarioMatrix />

## KV Server 贯穿线

同一套存储系统连着 4 讲逐步长大，用来体会「架构是被需求逼出来的」：

<FlowTimeline direction="vertical" :steps='[
  {"title":"① 内存版与接口抽象","desc":"先定义 Command 与 Storage，把可演进的点留出来","tone":"blue"},
  {"title":"② TCP 协议帧与网络层","desc":"设计帧格式、处理粘包、做连接管理与客户端 SDK","tone":"green"},
  {"title":"③ WAL、持久化与并发控制","desc":"追加写、崩溃恢复、锁分片与快照","tone":"orange"},
  {"title":"④ 分片、复制与 Raft","desc":"引入副本与共识，面对网络分区与成员变更","tone":"red"}
]' />

<Callout type="idea" title="项目怎么用" text="先看架构蓝图，再自己写一版设计，最后对照关键实现找差异。把边界条件、测试和压测补齐，才算真正做完一个项目。" />
"""
    p.write_text(s.rstrip() + "\n" + extra, encoding="utf-8")
    print("projects/index.md: + scenario matrix & KV timeline")

    # 导学栏目首页额外说明这套教程的用法与交互图例
    g = DOCS / "guide" / "index.md"
    gs = g.read_text(encoding="utf-8")
    gs += """

## 这套教程怎么用

每一讲的结构是固定的，熟悉一次之后就能按需跳读：

<FlowTimeline :steps='[
  {"title":"① 建立直觉","desc":"类比 + 可放大的概念图","tone":"blue"},
  {"title":"② 可运行示例","desc":"三段以上带注释的 Go 代码","tone":"green"},
  {"title":"③ 逐行拆解","desc":"点开任意一行看它在做什么","tone":"orange"},
  {"title":"④ 猜输出 / 填空","desc":"先自己答，再揭晓解析","tone":"purple"},
  {"title":"⑤ 动手练习","desc":"带分级提示和参考实现","tone":"red"},
  {"title":"⑥ 一页纸速记","desc":"要点与易错点分开收束","tone":"gray"}
]' />

交互图例（在正文里遇到时可以直接操作）：

| 你看到的 | 能做什么 |
| --- | --- |
| **概念图 / 流程时间线** | 点图可放大，滚轮或双指缩放、拖拽平移、ESC 关闭 |
| **逐行讲解** | 点左侧代码行，右侧显示这一行的解释 |
| **运行结果（先猜）** | 输出默认藏起来，先在脑子里跑一遍再点揭晓 |
| **随堂检测 / 结果预测 / 填空** | 立刻判分并给出原因，可重做 |
| **动手练习** | 逐级展开提示，最后看参考实现 |
| **交互实验台** | 逐语句执行，观察变量与内存状态怎么变 |
| **代码块工具条** | 语言标签、一键复制；Go 代码块可复制后送官方 Playground 运行 |
| **标记学完** | 每讲顶部打卡，首页按 11 个阶段汇总；数据只在本地浏览器 |

<Callout type="tip" title="关于进度数据" text="打卡记录保存在浏览器 localStorage，不会上传，也不会同步到别的设备；换浏览器或清理站点数据会清零，随时可以在进度卡片上「清空进度」。" />

## 建议的学习节奏

- **零基础**：按讲次顺序走，每讲的代码亲手敲一遍，做完动手练习再往下。
- **有其他语言经验**：可以快速掠过阶段一，但从「阶段二 · 切片 / 接口」开始别跳，Go 的差异集中在这里。
- **已经在写 Go**：直接从阶段三（核心机制）或阶段五（工程化）切入，用阶段前测判断哪里需要补。
- **想做项目**：去[工程实战](/projects/)挑一个 ★ 或 ★★ 的场景先跑通，再回头补原理。

<Callout type="idea" title="一条贯穿线" text="第 25 讲做出内存版 KV，第 111–114 讲会把它演进成带 WAL、分片与 Raft 的分布式存储。前后对照着看，最能体会架构是怎么被需求一步步逼出来的。" />

准备好了就从[第 01 讲](/guide/opening)开始，或者先看[118 讲完整目录](/guide/curriculum)。
"""
    g.write_text(gs.rstrip() + "\n", encoding="utf-8")
    print("guide/index.md: + how-to-use guide")


if __name__ == "__main__":
    main()
