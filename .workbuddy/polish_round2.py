# -*- coding: utf-8 -*-
"""迭代 2：遍历 118 讲，把可独立运行的 Go 代码块真的编译执行，
与紧邻 <OutputBox output="..."> 声称的输出逐条比对。

只读诊断，输出不一致清单；不修改文件。
"""
import json
import pathlib
import re
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = pathlib.Path("/tmp/polish-r2")
SPEC = json.loads((ROOT / ".workbuddy" / "course-spec.json").read_text(encoding="utf-8"))

GO = re.compile(r"```go\s*\n(.*?)```", re.S)
BOX = re.compile(r'<OutputBox\b([^>]*)>')
# 明显需要外部环境或故意 panic 的，跳过实跑
SKIP = re.compile(
    r"ListenAndServe|sql\.Open|redis\.NewClient|grpc\.Dial|os\.Exit\(|panic\(|"
    r"httptest\.NewServer|net\.Dial|os\.Open\(|ioutil\.ReadFile|flag\.Parse|"
    r"log\.Fatal|http\.Get\(|http\.Post\(|exec\.Command|time\.Sleep\([1-9]|"
    r"go func\(|go [a-zA-Z_]+\(|make\(chan|<-chan|sync\.|atomic\.|context\.Background|"
    r"testing\.|func Test|func Benchmark|import \"C\"|CGO|unsafe\.|plugin\.|"
    r"signal\.Notify|os\.Create|os\.Mkdir|os\.WriteFile|os\.ReadFile|"
    r"bufio\.NewScanner|os\.Stdin|rand\.Seed"
)


def normalize(s: str) -> str:
    return "\n".join(x.rstrip() for x in s.replace("\\n", "\n").strip().splitlines()).strip()


def run_one(job):
    num, idx, code, claimed, title = job
    d = OUT / f"n{num:03d}-{idx:02d}"
    d.mkdir(parents=True, exist_ok=True)
    f = d / "main.go"
    f.write_text(code, encoding="utf-8")
    try:
        r = subprocess.run(["go", "run", "main.go"], cwd=d, capture_output=True,
                           text=True, timeout=15)
    except subprocess.TimeoutExpired:
        return None
    if r.returncode != 0:
        return ("COMPILE/RUN-ERR", num, idx, title, claimed[:60], (r.stderr or "")[:100])
    got = normalize(r.stdout)
    want = normalize(claimed)
    if got != want:
        return ("MISMATCH", num, idx, title, want[:100], got[:100])
    return None


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    jobs = []
    stats = {"blocks": 0, "runnable": 0, "skipped": 0}
    for l in SPEC["lessons"]:
        num = l["num"]
        s = (ROOT / l["file"]).read_text(encoding="utf-8")
        for idx, m in enumerate(GO.finditer(s), 1):
            stats["blocks"] += 1
            code = m.group(1)
            if not re.search(r"^package main", code, re.M) or not re.search(r"func main\(\)", code):
                stats["skipped"] += 1
                continue
            tail = s[m.end():m.end() + 700]
            # 只取「下一个代码块之前」的内容，避免把后续实验的 OutputBox 配到本段代码
            nxt = re.search(r"```", tail)
            if nxt:
                tail = tail[:nxt.start()]
            bm = BOX.search(tail)
            if not bm:
                stats["skipped"] += 1
                continue
            claim = re.search(r'\boutput="([^"]*)"', bm.group(1))
            if not claim or not claim.group(1).strip():
                stats["skipped"] += 1
                continue
            if SKIP.search(code) or "guess=\"true\"" in bm.group(1):
                stats["skipped"] += 1
                continue
            title = re.search(r'\btitle="([^"]*)"', bm.group(1))
            stats["runnable"] += 1
            jobs.append((num, idx, code, claim.group(1), title.group(1) if title else ""))

    print("=" * 78)
    print("迭代 2 · 全站代码实跑与 OutputBox 比对（118 讲）")
    print("=" * 78)
    print("Go 代码块 %d | 可独立实跑 %d | 跳过 %d（片段/外部依赖/故意 panic/先猜）" %
          (stats["blocks"], stats["runnable"], stats["skipped"]))
    with ThreadPoolExecutor(max_workers=8) as ex:
        results = [r for r in ex.map(run_one, jobs) if r]
    print("不一致 %d 处\n" % len(results))
    for kind, num, idx, title, want, got in results[:60]:
        print("讲%03d 第%d块 [%s] %s" % (num, idx, kind, title[:40]))
        print("    书里: %s" % want)
        print("    实跑: %s" % got)
    (OUT / "report.json").write_text(json.dumps(results, ensure_ascii=False, indent=1), encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main())
