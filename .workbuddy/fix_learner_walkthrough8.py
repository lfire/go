# -*- coding: utf-8 -*-
"""通读全部内容发现的硬矛盾订正（第二批，逐条已核实原文）。

来源：041-060 / 081-100 / 101-110 / 111-118 四路逐讲全文精读笔记。
重点：112 已实现结构化错误码，113 却仍说 112 把错误文本塞进帧；
056 讲仍有两处「flag 最终覆盖」与已订正的「环境变量最终覆盖」冲突。
"""
import json
import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parent.parent
SPEC = json.loads((ROOT / ".workbuddy" / "course-spec.json").read_text(encoding="utf-8"))
BY = {l["num"]: l for l in SPEC["lessons"]}

FIXES = {
    # --- 041-060：056 讲残留的「flag 最终覆盖」 ---
    "docs/engineering/config.md": [
        ("启动参数::flag 最终覆盖\" caption=\"优先级从低到高，最终只留一份经过 Validate 的运行时配置\"",
         "环境变量::部署时注入（最终覆盖层）\" caption=\"优先级从低到高，最终只留一份经过 Validate 的运行时配置\""),
        ("一个实用的优先级约定是：代码内默认值最低，其次配置文件，再被环境变量覆盖，最后由启动参数兜底覆盖。"
         "这样本地调试可以用 flag 临时改一个值，而部署平台用环境变量统一注入，两者不冲突。",
         "本讲 `Load` 采用的约定是：代码内默认值最低，其次由 `flag` 提供启动参数，"
         "最后 `os.LookupEnv` 读取的环境变量覆盖它们——**环境变量是最终覆盖层**。"
         "代码里也能看到这个顺序（`flag.Parse()` 之后才查环境变量）。"
         "想临时改一个值，直接在该条命令前写环境变量即可；这与「flag 最高」的旧直觉正好相反，"
         "本讲的 Quiz 与 Predict 都按这个实现来判定。"),
    ],
    # --- 081-100：094 第二处 cmd/startup ---
    "docs/advanced/runtime-startup.md": [
        ("go build -o startup ./cmd/startup\ngo tool objdump -s 'runtime.rt0_go' ./startup",
         "go build -o startup ./lesson-094-runtime-startup/demo-01\ngo tool objdump -s 'runtime.rt0_go' ./startup"),
    ],
    # --- 081-100：088 三进程选主指向不存在的 cmd/elect ---
    "docs/distributed/raft.md": [
        ("# 终端 1/2/3：以不同 id 启动三个选主进程\ngo run ./cmd/elect/main.go -id n1 -peers 3 &",
         "# 下面三进程命令是生产示意：需要先按本讲实现自行建立 cmd/elect/main.go，examples 里没有这个目录。\n"
         "# 只想观察选主与故障转移，直接跑配套示例工程里的内存模拟即可：\n"
         "#   go run ./lesson-088-raft/demo-01\n"
         "# 终端 1/2/3：以不同 id 启动三个选主进程（需自备 cmd/elect）\n"
         "go run ./cmd/elect/main.go -id n1 -peers 3 &"),
    ],
    # --- 081-100：081 的 0.01 与 1.3% 是同一数值的两种单位，点明 ---
    "docs/microservice/metrics.md": [
        ("explain=\"60 秒新增 3600 个请求即 60/s",
         "explain=\"输出里的 `Errors=0.01` 是小数形式，换成百分比约 1.3%（48 个新错误 / 3600 个新请求），"
         "与选项里的「约 1.3%」是同一个数；因为超过 1% 阈值，告警判定为 true。60 秒新增 3600 个请求即 60/s"),
    ],
    # --- 111-118：112 已结构化错误码，113 却说 112 用错误文本（5 处） ---
    "docs/projects/kv-3-async.md": [
        ("「错误帧退化成字符串」顺手一起修掉。",
         "并在第 112 讲已建立的结构化错误码之上，把 WAL 与磁盘类错误扩展进码表。"),
        ("\"兑现第 112 讲的遗留修复：把哨兵错误编码进帧 status 位，让 errors.Is 跨网络仍成立\"",
         "\"沿用第 112 讲已建立的帧 status 结构化错误码，为 WAL 与磁盘错误追加稳定码值，让 errors.Is 跨网络仍成立\""),
        ("**设计意图**：第 112 讲把 `err.Error()` 文本塞进 `status=2` 的响应帧，导致 `ErrNotFound` 到客户端退化成普通 error，`errors.Is` 失效。这里把错误编码成稳定数值。",
         "**设计意图**：第 112 讲已经用 `errcode.go` 把哨兵错误映射成 1 字节状态码，客户端 `decodeErr` 还原后 `errors.Is` 仍成立；本讲沿用这套码表，并把 WAL、磁盘满、CRC 失败等新错误追加为稳定数值。"),
        ("// 第 112 讲把错误文本塞进 status=2 的响应帧，导致 ErrNotFound 跨网络退化成\n// 普通 error、errors.Is 失效。本讲把错误编码成稳定数值写进帧头的 status 字节，",
         "// 沿用第 112 讲 errcode.go 已建立的结构化状态码（errors.Is 跨网络成立），\n// 本讲把 WAL / 磁盘类新错误追加为稳定数值写进帧头的 status 字节，"),
        ("顺手把第 112 讲退化的错误文本改成帧状态码，让 `errors.Is` 跨网络重新成立。",
         "沿用并扩展了第 112 讲的帧状态码表，让 WAL / 磁盘类错误也能被 `errors.Is` 精确判定。"),
        # 帧头：TCP 帧 12 字节；WAL 记录头 8 字节，两者别混
        ("\"长度前缀帧 v1 / 8 字节头\"", "\"长度前缀帧 v1 / 12 字节帧头（注意 WAL 记录头是 8 字节，两者不同）\""),
        # WAL 十六进制示意：SET user:1 benji → key 6 字节、value 5 字节、payload 18 字节
        ("00 00 00 10   <- length = 16（op1 + keyLen2 + valLen4 + key7 + value?）",
         "00 00 00 12   <- length = 18（op1 + keyLen2 + valLen4 + key6 + value5）"),
        ("00 07         <- keyLen = 7", "00 06         <- keyLen = 6（\"user:1\" 是 6 字节）"),
        ("按该目录 `README.md` 里的命令 `go run` / `go test` 即可逐段验证。",
         "按该目录 `README.md` 里的 `go test -vet=off ./lesson-113-kv-3-async/...` 即可逐段验证"
         "（本讲是库代码，没有独立可运行的 demo，因此 README 只列 `go test`）。"),
    ],
    # --- 111-118：111 讲把 112 的帧头写成 8 字节 ---
    "docs/projects/kv-1-memory.md": [
        ("第 112 讲用 8 字节定长头加 body 手工实现", "第 112 讲用 12 字节定长帧头加 body 手工实现"),
    ],
    # --- 111-118：112 讲「一字未改」过于绝对 ---
    "docs/projects/kv-2-network.md": [
        ("`memory.go` 与 `codec.go` 是第 111 讲原文件的复用，一字未改，用来证明加网络层不动存储实现。",
         "`memory.go` 与 `codec.go` 复用第 111 讲的存储实现、核心逻辑未改（模块名与部分注释按本讲调整），"
         "用来证明加网络层不必改动存储实现；后面的讲次会在契约上追加新错误码，那属于协议层的扩展。"),
    ],
    # --- 111-118：114 Callout 同样只有 go test ---
    "docs/projects/kv-4-distributed.md": [
        ("按该目录 `README.md` 里的命令 `go run` / `go test` 即可逐段验证。",
         "按该目录 `README.md` 里的 `go test -vet=off ./lesson-114-kv-4-distributed/...` 即可逐段验证"
         "（本讲是库代码，没有独立可运行的 demo，因此 README 只列 `go test`）。"),
    ],
}

# 需要补「基准要自己写」说明的命令（examples 里没有对应 Benchmark 函数）
BENCH_HINT = (
    "> 说明：下面的 `Benchmark...` 是本讲要求你按前文代码自己补写的基准函数，"
    "配套示例工程里没有现成的同名测试；现在直接跑会显示 `[no test files]` 或 `no benchmarks to run`，"
    "写好 `xxx_test.go` 后才会产出框里的 profile / trace 文件。\n\n")

FIXES_BENCH = [
    ("docs/advanced/runtime-scheduler.md", "```bash\ngo test -run='^$' -bench=BenchmarkBusy"),
    ("docs/advanced/runtime-sync.md", "```bash\ngo test -run='^$' -bench=BenchmarkLock"),
]


def main():
    total, miss = 0, []
    for rel, pairs in FIXES.items():
        p = ROOT / rel
        s = p.read_text(encoding="utf-8")
        for old, new in pairs:
            if old in s:
                s = s.replace(old, new, 1)
                total += 1
            elif new in s:
                pass
            else:
                miss.append((rel, old[:72]))
        p.write_text(s, encoding="utf-8")

    # 基准命令前补说明
    for rel, anchor in FIXES_BENCH:
        p = ROOT / rel
        s = p.read_text(encoding="utf-8")
        if BENCH_HINT.strip() in s or "下面的 `Benchmark" in s:
            continue
        if anchor in s:
            p.write_text(s.replace(anchor, BENCH_HINT + anchor, 1), encoding="utf-8")
            total += 1
        else:
            miss.append((rel, "Benchmark 命令块未命中"))

    # L5（050–060）：与 L3 一致，在「## 3. 深入一步」开头声明源码段可选
    hint = ("> 本节下面所有 `###` 源码级推导子段都是**可选加深材料**，初学可以先跳到「4. 工程实践」。"
            "其中的 `go tool`、GOROOT 源码行号、`-x -work`、`_testmain.go`、插桩与链接器细节都依赖特定 Go 版本；"
            "版本不同时以工具与符号名为准，忽略具体行号。第三方工具（benchstat、stringer、golangci-lint、mockgen 等）"
            "需按各讲给出的 `go install` 命令先装好，并确认 `$(go env GOPATH)/bin` 在 PATH 里。\n")
    for num in range(50, 61):
        f = ROOT / BY[num]["file"]
        s = f.read_text(encoding="utf-8")
        if "本节下面所有" in s:
            continue
        m = re.search(r"^(## 3\. 深入一步\s*)$", s, re.M)
        if m:
            f.write_text(s[:m.end()] + "\n\n" + hint + s[m.end():], encoding="utf-8")
            total += 1
        else:
            miss.append((f.name, "未找到 ## 3. 深入一步"))

    # 041 讲：把「先调度器后 channel」的学习路径提示提到正文最前
    f = ROOT / BY[41]["file"]
    s = f.read_text(encoding="utf-8")
    if "本讲与第 040 讲进入调度器运行时内部" not in s:
        m = re.search(r"^(# 第 041 讲[^\n]*)$", s, re.M)
        if m:
            extra = ("\n\n> 读本讲前：这两讲深入调度器内部，只用到第 039 讲的 goroutine。"
                     "channel、select、sync 原语、atomic 与 context 会在第 042–047 讲依次展开，"
                     "本讲示例里出现它们时只需知道「用来制造负载或唤醒」，规则后面会正式讲。")
            f.write_text(s[:m.end()] + extra + s[m.end():], encoding="utf-8")
            total += 1
        else:
            miss.append(("041", "未找到 H1"))

    print("硬矛盾订正第二批：%d 处完成" % total)
    for rel, old in miss:
        print("  ! 未命中 %s : %s" % (rel, old))


if __name__ == "__main__":
    main()
