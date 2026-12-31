#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""p-audit 的隔离自检（验收第②条）：
  1) 当前 project 的载入清单不落在别的 project 目录里
  2) 当前 project 的报告里不出现别的 project 的发现编号（<OTHER_CODE>-Fxx）或其它 project 路径

用法：python tools/check_isolation.py --project manuscript-A
"""
import argparse
import re
from pathlib import Path

from _common import ROOT, load_yaml, project_dir
from bundle import build_items


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--project", required=True)
    args = ap.parse_args()
    pd = project_dir(args.project)
    py = load_yaml(pd / "paper.yaml")

    projects_root = (ROOT / "projects").resolve()
    others = [d for d in projects_root.iterdir()
              if d.is_dir() and d.resolve() != pd.resolve() and (d / "paper.yaml").exists()]

    problems = []
    # 1) 载入路径不落在其它 project 下
    _, items = build_items(pd)
    for label, path, req, note in items:
        try:
            rel = Path(path).resolve().relative_to(projects_root)
            if rel.parts and rel.parts[0] != pd.name:
                problems.append(f"载入路径落在别的 project: {label} -> {path}")
        except ValueError:
            pass

    # 2) 报告里不出现别的 project 的编号 / 路径
    reports = list((pd / "reports").glob("*.md")) if (pd / "reports").is_dir() else []
    for od in others:
        oy = load_yaml(od / "paper.yaml")
        code = oy.get("code")
        tokens = [str(od)]
        if oy.get("src"):
            tokens.append(str(oy["src"]))
        for rp in reports:
            text = rp.read_text(encoding="utf-8", errors="ignore")
            for tok in tokens:
                if tok and tok in text:
                    problems.append(f"{rp.name} 出现了别的 project 路径：{tok}")
            if code:
                for m in re.finditer(rf"\b{re.escape(code)}-F\d+", text):
                    problems.append(f"{rp.name} 出现了别的 project 编号：{m.group(0)}")

    print("=" * 64)
    print(f"check_isolation: project={py.get('paper')}  code={py.get('code')}  reports={len(reports)}  others={[o.name for o in others]}")
    if problems:
        for p in problems:
            print("  [FAIL]", p)
        print("结果: FAIL")
        return 1
    print("结果: PASS（载入清单与报告均未引用其它 project）")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
