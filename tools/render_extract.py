#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""把 extract-12d.yaml 渲染成人读的 extract-12d.md（中文）。
用法：python tools/render_extract.py <extract-12d.yaml 或 论文目录>
规则：yaml 是唯一真相；md 自动生成，请勿手改。
"""
import argparse
from pathlib import Path

from _common import load_yaml

DIM_NAMES = {
    1: "标题", 2: "摘要", 3: "引言段落功能", 4: "缺口 / 矛盾类型",
    5: "贡献列表", 6: "相关工作", 7: "方法叙事", 8: "实验",
    9: "图表", 10: "语言 / 结论", 11: "亮点技法", 12: "避坑",
}


def esc(s):
    return str(s or "").replace("|", "\\|").replace("\n", " ").strip()


def render(extract_path):
    extract_path = Path(extract_path)
    if extract_path.is_dir():
        extract_path = extract_path / "extract-12d.yaml"
    data = load_yaml(extract_path)
    folder = extract_path.parent
    meta = {}
    mp = folder / "meta.yaml"
    if mp.exists():
        meta = load_yaml(mp)

    items = data.get("items", []) or []
    lines = [
        f"# 12 维抽取：{meta.get('id', data.get('paper', folder.name))}",
        "",
        "> 本文件由 `tools/render_extract.py` 从 `extract-12d.yaml` 自动生成，**请勿手改**；改 yaml 后重跑。",
        f"> 论文：{meta.get('title', '(见 meta.yaml)')} ｜ {meta.get('venue', '')} {meta.get('year', '')} ｜ tier：{'/'.join(meta.get('tiers', [])) or '-'}",
        f"> 证据范围：{data.get('evidence_scope', '(未写)')}",
        f"> 抽取时间：{data.get('extracted_at', '')} ｜ 抽取器：{data.get('extractor', 'paper-reviewer')} ｜ 条目数：{len(items)}",
        "",
    ]
    for dim in range(1, 13):
        rows = [it for it in items if int(it.get("dim", 0)) == dim]
        if not rows:
            continue
        lines.append(f"## {dim}. {DIM_NAMES.get(dim, '')}（{len(rows)}）")
        lines.append("")
        lines.append("| ID | 技法 | 证据原句 / 位置 | 为什么有效 | 等级 | 何时别用 |")
        lines.append("|---|---|---|---|---|---|")
        for it in rows:
            loc = it.get("loc") or {}
            quote = loc.get("quote") or ""
            sec = loc.get("sec") or ""
            note = loc.get("note") or ""
            if quote:
                crop = f"*{esc(quote)}*" + (f"（{esc(sec)}）" if sec else "")
            elif note:
                crop = f"〔{'/' .join([x for x in [esc(sec), '结构锚'] if x])}〕{esc(note)}"
            else:
                crop = "—"
            lines.append(
                f"| {esc(it.get('id'))} | {esc(it.get('technique'))} | {crop} | {esc(it.get('why'))} | {esc(it.get('grade'))} | {esc(it.get('when_not'))} |"
            )
        lines.append("")
    out = extract_path.with_suffix(".md")
    out.write_text("\n".join(lines), encoding="utf-8")
    print(f"[+] 写出 {out}（{len(items)} 条）")
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("path")
    args = ap.parse_args()
    render(Path(args.path).resolve())
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
