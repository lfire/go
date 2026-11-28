# -*- coding: utf-8 -*-
"""追加架构蓝图与时序图组件样式（幂等）。"""
import pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
CSS = ROOT / "docs" / ".vitepress" / "theme" / "custom.css"

ADD = r"""

/* ============================================================
   架构蓝图 ArchBlueprint / 时序图 SequenceDiagram
   ============================================================ */
.ab-wrap { margin: 1.4rem 0; }
.ab-layers {
  margin-top: .8rem; padding: 1rem; border: 1px solid var(--go-line);
  border-radius: 14px; background: var(--go-surface); box-shadow: var(--go-shadow);
}
.ab-layer { position: relative; }
.ab-layer-head { display: flex; align-items: baseline; gap: .6rem; flex-wrap: wrap; margin-bottom: .5rem; }
.ab-layer-head b { font-size: 13px; color: var(--go-brand); }
.ab-layer-note { font-size: 12px; color: var(--go-muted); }
.ab-items { display: grid; grid-template-columns: repeat(auto-fit, minmax(140px, 1fr)); gap: .5rem; }
.ab-item {
  display: flex; flex-direction: column; gap: .2rem; text-align: left;
  padding: .55rem .7rem; border: 1px solid var(--go-line);
  border-left: 3px solid var(--ab-color); border-radius: 9px;
  background: var(--go-soft); cursor: pointer;
}
.ab-item:hover, .ab-item.active { background: var(--go-brand-soft); border-color: var(--ab-color); }
.ab-item b { font-size: 12.5px; font-weight: 700; line-height: 1.5; }
.ab-item span { font-size: 11.5px; color: var(--go-muted); line-height: 1.55; }
.ab-arrow { display: flex; align-items: center; justify-content: center; gap: .5rem; height: 34px; color: var(--go-muted); }
.ab-arrow i { font-style: normal; font-size: 16px; line-height: 1; }
.ab-proto {
  font-size: 11px; font-family: var(--vp-font-family-mono); padding: 2px 7px;
  border: 1px solid var(--go-line); border-radius: 99px; background: var(--go-surface);
}
.ab-detail {
  margin-top: .7rem; padding: .75rem .9rem; border: 1px solid var(--go-line);
  border-left: 3px solid var(--go-brand); border-radius: 10px; background: var(--go-surface);
}
.ab-detail-head { font-weight: 750; font-size: 13px; }
.ab-detail-head span { float: right; font-weight: 400; font-size: 11px; color: var(--go-muted); }
.ab-detail p { margin: .4rem 0 0; font-size: 13px; line-height: 1.8; }
.ab-hint { margin-top: .6rem; font-size: 12px; color: var(--go-muted); text-align: center; }
.ab-caption { margin-top: .6rem; font-size: 12.5px; color: var(--go-muted); line-height: 1.7; text-align: center; }

.sd-wrap {
  margin: 1.4rem 0; padding: 1rem; border: 1px solid var(--go-line);
  border-radius: 14px; background: var(--go-surface); box-shadow: var(--go-shadow);
}
.sd-caption { margin-top: .3rem; font-size: 12.5px; color: var(--go-muted); line-height: 1.7; text-align: center; }
.sd-legend {
  display: flex; gap: 1rem; flex-wrap: wrap; justify-content: center;
  margin-top: .6rem; font-size: 11.5px; color: var(--go-muted);
}
.sd-legend span { display: flex; align-items: center; gap: .35rem; }
.sd-legend i { width: 16px; height: 0; border-top: 2px solid var(--go-muted); display: inline-block; }
.sd-legend i.return { border-top-style: dashed; border-color: var(--go-green); }
.sd-legend i.self { border-color: var(--go-purple); }
.sd-legend i.async { border-color: var(--go-blue); }
@media (max-width: 640px) {
  .ab-layers, .sd-wrap { padding: .7rem; }
  .ab-items { grid-template-columns: repeat(auto-fit, minmax(115px, 1fr)); }
}
"""


def main():
    s = CSS.read_text(encoding="utf-8")
    if ".ab-wrap" in s:
        print("custom.css: architecture styles already present")
        return
    CSS.write_text(s.rstrip() + "\n" + ADD, encoding="utf-8")
    print("custom.css: + ArchBlueprint / SequenceDiagram styles")


if __name__ == "__main__":
    main()
