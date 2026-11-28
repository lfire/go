# -*- coding: utf-8 -*-
"""对 examples/ 下每个阶段 module 执行 go mod tidy，声明并下载示例用到的第三方依赖。"""
import pathlib
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
EX = ROOT / "examples"


def main():
    stages = sorted(d for d in EX.iterdir() if d.is_dir() and (d / "go.mod").exists())
    bad = []
    for d in stages:
        try:
            p = subprocess.run(["go", "mod", "tidy"], cwd=d, capture_output=True,
                               text=True, timeout=420)
        except subprocess.TimeoutExpired:
            print("%-22s TIMEOUT" % d.name)
            bad.append((d.name, "timeout"))
            continue
        if p.returncode == 0:
            print("%-22s OK" % d.name)
        else:
            msg = ((p.stderr or "") + (p.stdout or "")).strip().splitlines()[:4]
            print("%-22s FAIL: %s" % (d.name, " | ".join(msg))[:200])
            bad.append((d.name, msg))
    print()
    print("失败:", len(bad), "/", len(stages))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
