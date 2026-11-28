# -*- coding: utf-8 -*-
"""批量编译验证 examples/ 下所有阶段的 Go module，输出失败包与错误摘要。"""
import pathlib
import re
import subprocess
import sys
import json

ROOT = pathlib.Path(__file__).resolve().parent.parent
EX = ROOT / "examples"


def run(cwd, args, timeout=300):
    try:
        p = subprocess.run(args, cwd=cwd, capture_output=True, text=True, timeout=timeout)
        return p.returncode, (p.stdout or "") + (p.stderr or "")
    except subprocess.TimeoutExpired:
        return -1, "TIMEOUT"


def main():
    stages = sorted(d for d in EX.iterdir() if d.is_dir() and (d / "go.mod").exists())
    failures = []
    print("=" * 68)
    print("examples 编译验证：%d 个阶段 module" % len(stages))
    print("=" * 68)
    for d in stages:
        code, out = run(d, ["go", "build", "./..."])
        # -vet=off：少数 demo 是章节里刻意演示错误写法的片段，vet 告警属教学预期
        tcode, tout = run(d, ["go", "test", "-vet=off", "./...", "-run=^$"])
        errs = [l for l in (out + "\n" + tout).splitlines() if l.strip()]
        bad_pkgs = sorted(set(re.findall(r"^(?:#\s+)?(\S+/lesson-[^\s:]+)", out + tout, re.M)))
        ok = code == 0 and tcode == 0
        status = "OK (build + test)" if ok else "FAIL build=%s test=%s (%d 包)" % (
            "OK" if code == 0 else "X", "OK" if tcode == 0 else "X", len(bad_pkgs))
        print("%-22s %s" % (d.name, status))
        if not ok:
            for l in errs[:6]:
                print("      ", l[:170])
            failures.append({"stage": d.name, "pkgs": bad_pkgs, "output": "\n".join(errs[:40])})
    print()
    print("失败阶段:", len(failures), "/", len(stages))
    (ROOT / ".workbuddy" / "examples-build-errors.json").write_text(
        json.dumps(failures, ensure_ascii=False, indent=1), encoding="utf-8")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
