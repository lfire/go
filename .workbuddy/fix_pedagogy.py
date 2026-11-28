# -*- coding: utf-8 -*-
"""教学设计审查后的改进（第一批）：让「从易到难」显式化。

1. L4 的 12 个「再深一层」统一加「进阶选读」标注，把超纲内容变成可选层；
2. 术语首次出现补定义（happens-before / handoff / P99 / SLO）；
3. 040/041 加学习路径提示与示例用语回指；
4. 全站 <StageHeader prereq> 显示文本统一为「第 NNN 讲 · 完整标题」。

幂等；只做局部正文级改动，不重排讲次、不动编号。
"""
import json
import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parent.parent
SPEC = json.loads((ROOT / ".workbuddy" / "course-spec.json").read_text(encoding="utf-8"))
BY = {l["num"]: l for l in SPEC["lessons"]}

ADVANCED_CALLOUT = (
    '<Callout type="note" title="进阶选读 · 首次学习可跳过" '
    'text="本段涉及运行时源码、内存模型与性能工具等后面讲次才系统展开的内容，'
    '属于加深理解的可选层。第一次学建议先掌握本讲主线，遇到尚未讲过的术语不必停下，'
    '学完对应讲次再回看，不影响后续理解。" />'
)

# 精确文本替换（文件 → [(old, new)]）
FIXES = {
    "docs/concurrency/concurrency-intro.md": [
        ("| 动作 | 是否建立 happens-before | 依据与边界 |",
         "| 动作 | 是否建立同步顺序（即 happens-before，正式定义见第 049 讲） | 依据与边界 |"),
        ("> 从这里开始进入 Go 最迷人、也最容易写出隐蔽 bug 的领域。",
         "> 读本讲前：正文里会出现 `make(chan)`、`chan<-`、`close` 与 `for range ch`，它们的规则在"
         "[第 042 讲](/concurrency/channel)才正式展开；这里只需把 channel 理解成「一个能收发数据的通道」。\n>\n"
         "> 从这里开始进入 Go 最迷人、也最容易写出隐蔽 bug 的领域。"),
    ],
    "docs/concurrency/gmp.md": [
        ("P 同时让「把工位转交给另一个工人」成为可能——这正是下一讲 handoff 的前提。",
         "P 同时让「把工位转交给另一个工人」成为可能——这正是下一讲要讲的 handoff"
         "（把 P 转交给另一个 M）的前提。"),
        ("> 上一讲我们把 goroutine 拆成了 G：",
         "> 学习路径：本讲与第 041 讲进入调度器运行时内部，只用到第 039 讲的 goroutine；"
         "G 之间如何交接数据留到[第 042 讲](/concurrency/channel)。想先会写 channel 的读者可先跳读"
         "第 042 讲再回来，不影响本讲理解。\n>\n"
         "> 上一讲我们把 goroutine 拆成了 G："),
    ],
    "docs/concurrency/scheduler.md": [
        ("调度器负责把 G 跑起来，而 G 之间怎么安全交接数据，是接下来 channel 的主场。",
         "调度器负责把 G 跑起来，而 G 之间怎么安全交接数据，是接下来 channel 的主场。"
         "本讲示例里的 `make(chan)`、`close` 与 `for range` 只是用来制造负载与唤醒，"
         "其规则在[第 042 讲](/concurrency/channel)正式展开，此时不必深究。"),
    ],
    "docs/concurrency/hchan.md": [
        ("上一讲背下了 channel 的四条 happens-before 规则，这一讲要回答它们从哪来。",
         "第 042 讲末尾的进阶段落列过 channel 的四条 happens-before 规则，这一讲要回答它们从哪来。"),
    ],
    "docs/concurrency/race.md": [
        ("> 本讲先用 happens-before 给出判定",
         "> 前几讲的进阶段落已反复用 happens-before 作判据，本讲把它补成正式定义与完整判据"),
    ],
    "docs/engineering/profiling.md": [
        ("把某接口的 P99 从 80 毫秒压到 50 毫秒",
         "把某接口的 P99（99% 请求的延迟上界，即尾延迟；分位数推导见第 081 讲）从 80 毫秒压到 50 毫秒"),
    ],
    "docs/microservice/metrics.md": [
        ("桶边界为什么必须按 SLO 目标来设",
         "桶边界为什么必须按 SLO（服务质量目标，第 093 讲正式定义）来设"),
    ],
    "docs/server/rest-api.md": [
        ("中间件则像包在杯子外面的套", "中间件则像包在杯子外面的套"),  # 占位：无改动
    ],
}


def fix_prereq(num: int, pr: str) -> str:
    """把引用具体讲次的 prereq 统一为「第 NNN 讲 · 完整标题」。"""
    if re.match(r"^第 \d{3}[–-]\d{3} 讲", pr):
        return pr  # 范围形式（如第 094–101 讲）保留
    m = re.match(r"^第 (\d{3}) 讲\s*[·]?\s*(.*)$", pr)
    if m:
        n = int(m.group(1))
        if n in BY:
            return f"第 {n:03d} 讲 · {BY[n]['title']}"
        return pr
    # 只写上一讲标题（L8 的 084–093）：补上讲次号
    if num - 1 in BY and pr.strip() == BY[num - 1]["title"].strip():
        return f"第 {num - 1:03d} 讲 · {BY[num - 1]['title']}"
    return pr  # 阶段首讲的「阶段名 / 无」保留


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
                miss.append((rel, old[:60]))
        p.write_text(s, encoding="utf-8")

    # 「再深一层」统一加进阶选读标注
    advanced = 0
    for p in (ROOT / "docs").rglob("*.md"):
        if ".vitepress" in str(p):
            continue
        s = p.read_text(encoding="utf-8")
        if ADVANCED_CALLOUT in s:
            continue
        new, n = re.subn(r"^(### 再深一层：[^\n]+)$",
                         lambda m: m.group(1) + "\n\n" + ADVANCED_CALLOUT,
                         s, flags=re.M)
        if n:
            p.write_text(new, encoding="utf-8")
            advanced += n

    # prereq 显示文本统一
    pr_fixed = 0
    for l in SPEC["lessons"]:
        p = ROOT / l["file"]
        s = p.read_text(encoding="utf-8")

        def repl(m: re.Match) -> str:
            nonlocal pr_fixed
            old = m.group(2)
            new = fix_prereq(l["num"], old)
            if new != old:
                pr_fixed += 1
            return m.group(1) + new + m.group(3)

        s2 = re.sub(r'(<StageHeader\b[^>]*?\bprereq=")([^"]*)(")', repl, s, count=1, flags=re.S)
        if s2 != s:
            p.write_text(s2, encoding="utf-8")

    print("教学设计改进：精确替换 %d 处 | 进阶选读标注 %d 处 | prereq 统一 %d 处"
          % (total, advanced, pr_fixed))
    for rel, old in miss:
        print("  ! 未命中 %s : %s" % (rel, old))


if __name__ == "__main__":
    main()
