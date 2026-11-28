# -*- coding: utf-8 -*-
"""通读全部内容时发现的硬矛盾订正（第一批，逐条已核实原文）。

来源：001-020 / 021-040 / 101-110 三路逐讲全文精读的学习笔记。
"""
import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parent.parent

FIXES = {
    # --- 021-040：版本号不一致 ---
    "docs/core/compiler.md": [
        ("逐字段解释：首行 `go1.23.4` 是编译器版本",
         "逐字段解释：首行 `go1.23.8` 是编译器版本"),
    ],
    # --- 021-040：填空题「一定会拷贝」与正文「编译器可能省略」矛盾 ---
    "docs/core/string-internals.md": [
        ("标准转换 string(b) 则一定会发生一次 ___。",
         "标准转换 string(b) 通常会发生一次 ___（只读临时值等场景可能被编译器优化省略）。"),
        ("explain=\"unsafe.StringData 取字符串数据指针；标准的 []byte 与 string 互转会分配新数组并拷贝字节。\"",
         "explain=\"unsafe.StringData 取字符串数据指针；标准的 []byte 与 string 互转通常会分配新数组并拷贝字节，"
         "但若转换结果只用作 map 键、相等比较等只读临时值，编译器可能用栈缓冲省略这次拷贝。\""),
        ("\"字符串是不可变值，而字节切片可写，两者语义冲突，所以标准转换必须新分配一段数组并复制全部字节，不能共享同一块底层内存。\"",
         "\"字符串是不可变值，而字节切片可写，两者语义冲突，所以标准转换通常要新分配一段数组并复制全部字节、"
         "不能共享底层内存；例外是编译器确认结果只作只读临时值时，可能用栈缓冲省略拷贝"
         "（见本讲第 2 节与『零基础最容易带进来的误解』）。\""),
    ],
    # --- 021-040：defer-internals 的旧版说法与「异常路径真相」纠正节没互相回指 ---
    "docs/core/defer-internals.md": [
        ("注意 panic、runtime.Goexit 等异常路径即便已开放编码，也会临时把展开的 defer 还原成栈上 `_defer` 再执行，正确性不受影响。",
         "注意 panic、runtime.Goexit 等异常路径在更早期版本里会把展开的 defer 临时还原成栈上 `_defer` 再执行；"
         "Go 1.23 起的实际做法不同，见本讲后面「异常路径的真相」一节的纠正。"),
        ("`panic`、`runtime.Goexit`、`recover` 路径会把已展开的 defer 临时还原成栈上 `_defer` 再执行，语义不受优化影响；",
         "`panic`、`runtime.Goexit`、`recover` 路径在早期版本会把已展开的 defer 临时还原成栈上 `_defer`；"
         "Go 1.23 起改为直接读栈帧的 `deferBits` 与 `slots`（见「异常路径的真相」），语义不受优化影响；"),
    ],
    # --- 001-020：011 讲衔接句文不对题 ---
    "docs/foundation/packages.md": [
        ("第三条与第二组实验相关，先看一段可编译的别名写法，弄清\"导入路径\"与\"代码里用的名字\"是两件事：",
         "顺着「导入路径」与「代码里用的名字」不是一回事这条，先看一段可编译的别名写法："),
    ],
    # --- 001-020：007 讲实验三「把 n 换成 n := 65」等于没改 ---
    "docs/foundation/numeric.md": [
        ("正确写法是 `strconv.Itoa(n)`。把 `n` 换成 `n := 65` 再跑一次 `go vet`，输出为空即通过，一正一反把\"显式转换\"的必要性验证清楚。",
         "正确写法是 `strconv.Itoa(n)`：把这一行改成 `fmt.Println(strconv.Itoa(n))`（并加上 `import \"strconv\"`），"
         "再跑一次 `go vet ./...`，输出为空即通过，一正一反把\"显式转换\"的必要性验证清楚。"),
    ],
    # --- 101-110：103 讲 bash 块里混入中文说明，复制整块会报错 ---
    "docs/projects/cli-todo.md": [
        ("go install .\ntodo --version\n\n`@latest` 只适用于已经发布到代码托管平台、能被代理拉到的模块；"
         "本地还没发布时照敲 `go install github.com/yourname/todo@latest` 会失败，用 `go install .` 即可。\n```",
         "go install .\ntodo --version\n```\n\n"
         "`@latest` 只适用于已经发布到代码托管平台、能被代理拉到的模块；"
         "本地还没发布时照敲 `go install github.com/yourname/todo@latest` 会失败，用 `go install .` 即可。"),
    ],
    # --- 101-110：106 讲 6.6 整图回读与全讲「常数内存」约束冲突，点明是内存版演示 ---
    "docs/projects/net-image-server.md": [
        ("\t\tdata, err := os.ReadFile(tmp.Name())",
         "\t\t// 这里的 contentStore 是 6.6 为演示装配准备的内存版（Put 收 []byte），"
         "所以才把临时文件整张回读。生产实现必须保持本讲反复强调的常数内存："
         "用 os.Open(tmp.Name()) 拿到 io.Reader，直接传给 6.1 的 ObjectStore.Put(key, r, ct)，"
         "不要 os.ReadFile / io.ReadAll 整图。\n\t\tdata, err := os.ReadFile(tmp.Name())"),
    ],
    # --- 101-110：110 讲 Dispatch 取模与本讲一致性哈希主线冲突 ---
    "docs/projects/concurrent-scheduler.md": [
        ("// Dispatch 按分片过滤后带 epoch 派发，返回实际执行数。",
         "// Dispatch 按分片过滤后带 epoch 派发，返回实际执行数。\n"
         "// 注意：这里用「取模」只是为了让派发示例能独立跑通；生产装配必须换成 6.3 的 Ring.Owner，"
         "否则加节点会全量重分布（见本讲坑 7）。"),
    ],
    # --- 101-110：105 讲 6.6 的 safeTarget 是简化版，点明 ---
    "docs/projects/net-shortlink.md": [
        ("**实验一：curl 观察方法与路径契约。**",
         "**实验一：curl 观察方法与路径契约。**"),
    ],
}


def main():
    total, miss = 0, []
    for rel, pairs in FIXES.items():
        p = ROOT / rel
        s = p.read_text(encoding="utf-8")
        for old, new in pairs:
            if old == new:
                continue
            if old in s:
                s = s.replace(old, new, 1)
                total += 1
            elif new in s:
                pass
            else:
                miss.append((rel, old[:72]))
        p.write_text(s, encoding="utf-8")

    # L3（026–037）：每讲「## 3. 深入一步」开头统一声明本节子段均为可选加深
    hint = ("> 本节下面所有 `###` 推导/源码子段都是**可选加深材料**，初学可以先跳到「4. 工程实践」。"
            "它们依赖 GOROOT 源码与特定 Go 版本，正文以 Go 1.23.8 / arm64 为基线；"
            "你的版本或架构不同时，以符号名为准，忽略具体行号、汇编指令与内联预算数字。\n")
    for num in range(26, 38):
        import json
        spec = json.loads((ROOT / ".workbuddy" / "course-spec.json").read_text(encoding="utf-8"))
        f = pathlib.Path(ROOT / next(l["file"] for l in spec["lessons"] if l["num"] == num))
        s = f.read_text(encoding="utf-8")
        if "本节下面所有" in s:
            continue
        m = re.search(r"^(## 3\. 深入一步\s*)$", s, re.M)
        if m:
            f.write_text(s[:m.end()] + "\n\n" + hint + s[m.end():], encoding="utf-8")
            total += 1
        else:
            miss.append((f.name, "未找到 ## 3. 深入一步"))

    print("硬矛盾订正第一批：%d 处完成" % total)
    for rel, old in miss:
        print("  ! 未命中 %s : %s" % (rel, old))


if __name__ == "__main__":
    main()
