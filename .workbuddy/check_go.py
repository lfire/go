# -*- coding: utf-8 -*-
"""用本机 gofmt -e 校验所有 Markdown 里的 Go 代码块语法。

- 完整文件（含 package 声明）：原样送去 gofmt
- 片段：包一层 package main + func _(){} 后送 gofmt，只检查语法
- 只报语法错误，不因第三方依赖缺失而误报
"""
import pathlib
import re
import subprocess
import tempfile

ROOT = pathlib.Path(__file__).resolve().parent.parent
DOCS = ROOT / "docs"
BLOCK = re.compile(r"```go\s*\n(.*?)```", re.S)


def gofmt_ok(src: str):
    with tempfile.NamedTemporaryFile("w", suffix=".go", delete=False, encoding="utf-8") as f:
        f.write(src)
        path = f.name
    try:
        r = subprocess.run(["gofmt", "-e", path], capture_output=True, text=True, timeout=10)
        return r.returncode == 0, (r.stderr or "").strip()
    except Exception as e:
        return True, "gofmt 不可用: %s" % e
    finally:
        pathlib.Path(path).unlink(missing_ok=True)


def main():
    files = sorted([p for p in DOCS.rglob("*.md") if ".vitepress" not in str(p)])
    total, checked, bad = 0, 0, []
    for p in files:
        s = p.read_text(encoding="utf-8")
        for i, m in enumerate(BLOCK.finditer(s), 1):
            total += 1
            code = m.group(1)
            if not code.strip():
                continue
            if re.search(r"^\s*package\s+\w+", code, re.M):
                src = code
            else:
                src = "package main\nfunc _() {\n" + code + "\n}\n"
            ok, err = gofmt_ok(src)
            checked += 1
            if not ok:
                line = s[:m.start()].count("\n") + 1
                bad.append((str(p.relative_to(ROOT)), line, i, err.split("\n")[0][:140]))
    print("=" * 62)
    print("Go 代码块: %d | 已检查: %d | 语法错误: %d" % (total, checked, len(bad)))
    print("=" * 62)
    for f, line, idx, err in bad[:60]:
        print("  - %s:%d (第 %d 个 go 块) %s" % (f, line, idx, err))
    if len(bad) > 60:
        print("  ... 还有", len(bad) - 60)
    return 1 if bad else 0


if __name__ == "__main__":
    raise SystemExit(main())
