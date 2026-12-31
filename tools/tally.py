#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""p-tally：语料库频次统计（总 + T1 组 + T2T3 组）+ 层级视图 + 冲突组裁决提示。

做的事：
  1) 重写 corpus/<corpus>/_tiers.md（按 tier 分组的清单，人读视图）
  2) 统计有效档已抽论文数 n（T1/T2/T3 进分母；T4 工具书 / T5 反面 不进）
  3) n < min_n 时不出 spec（打印原因，保持 spec: none）
  4) n >= min_n 时按 pattern_key 统计 k/N，给出三行数据（总 / T1 组 / T2T3 组），分带：
       共性手法  总 k/N >= 60%
       标杆倾向  T1 组 >= 2/3 且 总 k/N < 60%（标杆这么写、但非多数派）
       可选变体  总 30%–60%
       留档      总 < 30%
     写 specs/<slug>-v1.0.draft.md
  5) 打印冲突组（venue 优先 / 同级待裁决）；同级冲突进 spec 的「分歧项」
  pitfall.* 开头的不按阈值分带：一律进独立的「避坑」带（是要被改掉的共性，不是规范）

可信度纪律（写死）：
  - 分母只含有效档（T1/T2/T3）；T4/T5 即使抽了也不进频次
  - 条目必须有锚：loc.quote（5–12 词原句）或 loc.note（结构锚），无锚条目不进频次
  - T1 组 n < 5 时标「小样本，仅参考」

用法：
  python tools/tally.py [--corpus CG/digital-rock-sr] [--min-n 8]
  python tools/tally.py --corpus-dir <dir> --slug <slug> --specs-dir <dir>   # 自测用
"""
import argparse
import datetime
from collections import defaultdict
from pathlib import Path

from _common import ROOT, load_yaml

TIER_ORDER = ["T1", "T2", "T3", "T4", "T5"]
TIER_NAMES = {
    "T1": "T1 标杆",
    "T2": "T2 同刊/同题",
    "T3": "T3 近两年（现行标准）",
    "T4": "T4 工具书（只作规则证据）",
    "T5": "T5 反面教材（只留档）",
}
EFFECTIVE_TIERS = {"T1", "T2", "T3"}
TH_COMMON = 0.6      # 总 k/N >= 60% → 共性手法
TH_VARIANT = 0.3     # 总 k/N 30–60% → 可选变体
TH_T1_STAR = 2 / 3   # T1 组 >= 2/3 → 标杆倾向
SMALL_T1 = 5         # T1 组小于此值 → 标小样本

BAND_TITLE = {
    "common": "## 共性手法（总 k/N ≥ 60%）",
    "star": "## 标杆倾向（T1 ≥ 2/3 且 总 < 60%）",
    "variant": "## 可选变体（总 30–60%）",
    "low": "## 留档（总 < 30%）",
    "pitfall": "## 避坑（`pitfall.*`：多数派也这么干，但别照抄）",
}
BAND_INTRO = {
    "common": "多数派写法：按它写不会挨挑；进规范正文。",
    "star": "标杆这么写、但总频次未过半：当**加分项**，不当必须项。",
    "variant": "常见变体：按文体/子方向自选。",
    "low": "低频：只留档，不构成建议。",
    "pitfall": "pattern_key 以 `pitfall.` 开头的条目：不论 k/N 都单独归此带——它们是**要被改掉**的共性，不是要学的规范。",
}
BAND_ORDER = ["common", "star", "variant", "low", "pitfall"]
PITFALL_PREFIX = "pitfall."


# ---------------------------------------------------------------- 规则 / 冲突

def load_all_rules():
    rules = {}
    ledger = load_yaml(ROOT / "rules" / "ledger.yaml")
    for r in ledger.get("rules", []):
        rules[r["id"]] = r
    for p in sorted((ROOT / "rules" / "packs").glob("*.yaml")):
        pack = load_yaml(p)
        for r in pack.get("rules", []):
            rules.setdefault(r["id"], r)
    return ledger, rules


def classify_conflict(c, all_rules):
    """返回 ('pending'|'resolved'|'single', ids, note)。"""
    ids = c.get("rules", [])
    note = c.get("note", "") or ""
    if len(ids) <= 1:
        return "single", ids, note
    levels = {all_rules[i].get("level", "ledger") for i in ids if i in all_rules}
    if len(levels) == 1:
        return "pending", ids, note          # 同级冲突 → 待裁决
    return "resolved", ids, note             # 跨级，按阶梯（venue > domain > ledger）解决


def conflict_split(ledger, all_rules):
    pending, resolved = [], []
    for c in ledger.get("conflicts", []) or []:
        kind, ids, note = classify_conflict(c, all_rules)
        row = (c.get("group"), ids, note)
        if kind == "pending":
            pending.append(row)
        elif kind == "resolved":
            resolved.append(row)
    return pending, resolved


def print_conflicts(ledger, all_rules):
    print("-- 冲突组（裁决阶梯：venue > domain > ledger；同级→待裁决）--")
    for c in ledger.get("conflicts", []) or []:
        kind, ids, note = classify_conflict(c, all_rules)
        status = {
            "single": "单条，无需裁决",
            "pending": "同级冲突 → 待裁决（写入 spec 分歧项 / 报告）",
            "resolved": "跨级，按阶梯已解决（venue > domain > ledger）",
        }[kind]
        print(f"  [{c.get('group')}] {ids} → {status}")
        if note:
            print(f"      {note}")


# ---------------------------------------------------------------- 层级视图

def write_tiers(corpus, corpus_dir, index, frame):
    lines = [
        "# 语料库层级清单（自动生成 · 请勿手改）",
        "",
        f"> 语料：`{corpus}` ｜ 生成：`tools/tally.py` ｜ 更新：{datetime.date.today().isoformat()}",
        "> 分层只作视图：tier 的唯一真相在各篇 `meta.yaml` / `_index.yaml`；T4/T5 不进频次分母。",
        "",
    ]
    papers = index.get("papers", [])
    for t in TIER_ORDER:
        rows = [p for p in papers if t in (p.get("tiers") or [])]
        lines.append(f"## {TIER_NAMES[t]}（{len(rows)} 篇）")
        lines.append("")
        if not rows:
            lines.append("_（空）_")
            lines.append("")
            continue
        lines += ["| id | 引用 | 状态 | 备注 |", "|---|---|---|---|"]
        for p in rows:
            lines.append(f"| {p['id']} | {p.get('cite', '')} | {p.get('status', '')} | {p.get('note', '')} |")
        lines.append("")
    q = frame.get("quotas", {})
    lines += ["## 配额检查", "", "| 档 | 目标 | 现有 | 缺口 |", "|---|---|---|---|"]
    for k, target in q.items():
        have = sum(1 for p in papers if k.split("_")[0] in (p.get("tiers") or []))
        lines.append(f"| {k} | {target} | {have} | {max(0, int(target) - have)} |")
    lines.append("")
    (corpus_dir / "_tiers.md").write_text("\n".join(lines), encoding="utf-8")


# ---------------------------------------------------------------- 频次

def collect_effective(corpus_dir, papers):
    """有效档（T1/T2/T3）且已抽的论文 → [(id, extract, tiers)]。"""
    out = []
    for p in papers:
        tiers = set(p.get("tiers") or [])
        if not (tiers & EFFECTIVE_TIERS):
            continue
        ex_path = corpus_dir / p["id"] / "extract-12d.yaml"
        if not ex_path.exists():
            continue
        out.append((p["id"], load_yaml(ex_path), tiers))
    return out


def collect_patterns(extracted):
    """pattern_key → {ids, t1, t23}（无锚条目直接丢弃）。"""
    rec = defaultdict(lambda: {"ids": set(), "t1": set(), "t23": set()})
    for pid, ex, tiers in extracted:
        for it in ex.get("items", []) or []:
            key = it.get("pattern_key")
            if not key:
                continue
            loc = it.get("loc") or {}
            if not (loc.get("quote") or loc.get("note")):
                continue                      # 无锚 → 不入频次
            r = rec[key]
            r["ids"].add(pid)
            if "T1" in tiers:
                r["t1"].add(pid)
            if tiers & {"T2", "T3"}:
                r["t23"].add(pid)
    return rec


def is_pitfall(key):
    return str(key or "").startswith(PITFALL_PREFIX)


def classify_band(r, n, n1):
    """返回 (band, k, ratio, r1)。"""
    k = len(r["ids"])
    ratio = k / n if n else 0.0
    r1 = len(r["t1"]) / n1 if n1 else None
    if ratio >= TH_COMMON:
        band = "common"
    elif r1 is not None and n1 >= 2 and r1 >= TH_T1_STAR:
        band = "star"
    elif ratio >= TH_VARIANT:
        band = "variant"
    else:
        band = "low"
    return band, k, ratio, r1


def band_of(key, r, n, n1):
    """pitfall.* 一律进避坑带（不按阈值分带）；其余走 classify_band。"""
    if is_pitfall(key):
        k = len(r["ids"])
        return "pitfall", k, (k / n if n else 0.0), (len(r["t1"]) / n1 if n1 else None)
    return classify_band(r, n, n1)


def fmt_ratio(k, den):
    return "–" if not den else f"{k}/{den} ({k / den:.0%})"


def build_spec(slug, n, n1, n23, rec, pending, resolved, date):
    small = n1 and n1 < SMALL_T1
    lines = [
        f"# {slug} 行文规范 v1.0（DRAFT）",
        "",
        f"> 由 `tools/tally.py` 生成 ｜ {date} ｜ **DRAFT：待作者 review 后去掉 `.draft` 才算冻结；不手改本文**",
        f"> 语料 n={n}（有效档：T1={n1} ｜ T2+T3={n23}；T4/T5 不进分母）",
        f"> 阈值：共性 总≥{TH_COMMON:.0%} ｜ 标杆倾向 T1≥{TH_T1_STAR:.0%} 且 总<{TH_COMMON:.0%} ｜ 变体 总{TH_VARIANT:.0%}–{TH_COMMON:.0%} ｜ 其余留档",
        f"> 样本提示：{'T1 组 n=%d（<%d）：标杆倾向为小样本，仅供参考' % (n1, SMALL_T1) if small else '正常'}",
        "",
    ]
    buckets = defaultdict(list)
    for key, r in rec.items():
        band, k, ratio, r1 = band_of(key, r, n, n1)
        buckets[band].append((key, k, ratio, r1, r))
    for band in BAND_ORDER:
        rows = sorted(buckets[band], key=lambda x: (-x[1], x[0]))
        lines.append(BAND_TITLE[band])
        lines.append("")
        lines.append(BAND_INTRO[band])
        lines.append("")
        if not rows:
            lines.append("_（无）_")
            lines.append("")
            continue
        if band == "low":
            lines += ["| pattern_key | 总 k/N |", "|---|---|"]
            for key, k, ratio, r1, r in rows:
                lines.append(f"| {key} | {fmt_ratio(k, n)} |")
        else:
            lines += ["| pattern_key | 总 k/N | T1 组 | T2+T3 组 | 来源篇目 |", "|---|---|---|---|---|"]
            for key, k, ratio, r1, r in rows:
                lines.append(
                    f"| {key} | {fmt_ratio(k, n)} | {fmt_ratio(len(r['t1']), n1)} "
                    f"| {fmt_ratio(len(r['t23']), n23)} | {', '.join(sorted(r['ids']))} |"
                )
        lines.append("")
    lines.append("## 分歧项（同级冲突，待作者裁决）")
    lines.append("")
    if pending:
        for name, ids, note in pending:
            lines.append(f"- **[{name}]** {' vs '.join(ids)}：{note}")
    else:
        lines.append("_（无）_")
    lines.append("")
    lines.append("## 已由裁决阶梯解决（不列为分歧）")
    lines.append("")
    if resolved:
        for name, ids, note in resolved:
            lines.append(f"- [{name}] {' / '.join(ids)}：{note}")
    else:
        lines.append("_（无）_")
    lines.append("")
    return "\n".join(lines)


# ---------------------------------------------------------------- main

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--corpus", default="CG/digital-rock-sr")
    ap.add_argument("--min-n", type=int, default=8)
    ap.add_argument("--corpus-dir", default=None, help="直接指定语料目录（自测用，覆盖 --corpus）")
    ap.add_argument("--slug", default=None, help="spec 文件名 slug（默认由语料名生成）")
    ap.add_argument("--specs-dir", default=None, help="spec 输出目录（默认 specs/）")
    ap.add_argument("--quiet", action="store_true")
    args = ap.parse_args()

    if args.corpus_dir:
        corpus_dir = Path(args.corpus_dir)
        if not corpus_dir.is_absolute():
            corpus_dir = (ROOT / corpus_dir).resolve()
        label = args.slug or corpus_dir.name
        slug = args.slug or corpus_dir.name
    else:
        corpus_dir = ROOT / "corpus" / args.corpus
        label = args.corpus
        slug = args.slug or args.corpus.replace("/", "-")
    specs_dir = Path(args.specs_dir) if args.specs_dir else ROOT / "specs"
    if not specs_dir.is_absolute():
        specs_dir = (ROOT / specs_dir).resolve()

    index = load_yaml(corpus_dir / "_index.yaml")
    # 采样框：优先本语料目录里的；没有就回退到共享的 corpus/_sampling-frame.yaml
    frame_path = corpus_dir / "_sampling-frame.yaml"
    if not frame_path.exists():
        frame_path = ROOT / "corpus" / "_sampling-frame.yaml"
    frame = load_yaml(frame_path) if frame_path.exists() else {}
    papers = index.get("papers", [])

    write_tiers(label, corpus_dir, index, frame)
    counts = {t: sum(1 for p in papers if t in (p.get("tiers") or [])) for t in TIER_ORDER}
    print(f"语料 {label}: 共 {len(papers)} 篇；层级分布 " + " ".join(f"{t}={counts[t]}" for t in TIER_ORDER))
    print(f"已写 _tiers.md：{corpus_dir / '_tiers.md'}")

    extracted = collect_effective(corpus_dir, papers)
    n = len(extracted)
    n1 = sum(1 for _, _, t in extracted if "T1" in t)
    n23 = sum(1 for _, _, t in extracted if t & {"T2", "T3"})
    print(f"-- 有效档已抽 n={n}（T1={n1} / T2+T3={n23}）；T4/T5 不进分母；样本框要求 n≥{args.min_n} 才出 spec --")

    ledger, all_rules = load_all_rules()
    print_conflicts(ledger, all_rules)

    if n < args.min_n:
        print(f"[i] 样本不足（n={n} < {args.min_n}）→ 不生成 spec；保持 spec: none。")
        return 0

    rec = collect_patterns(extracted)
    print(f"-- 频次（pattern_key，共 {len(rec)} 条；总 / T1 组 / T2+T3 组）--")
    for key, r in sorted(rec.items(), key=lambda kv: (-len(kv[1]["ids"]), kv[0])):
        band, k, ratio, r1 = band_of(key, r, n, n1)
        print(
            f"  {key:<28} {fmt_ratio(k, n):<18} T1 {fmt_ratio(len(r['t1']), n1):<16} "
            f"T23 {fmt_ratio(len(r['t23']), n23):<16} → {band}"
        )

    pending, resolved = conflict_split(ledger, all_rules)
    date = datetime.date.today().isoformat()
    text = build_spec(slug, n, n1, n23, rec, pending, resolved, date)
    specs_dir.mkdir(parents=True, exist_ok=True)
    out = specs_dir / f"{slug}-v1.0.draft.md"
    out.write_text(text, encoding="utf-8")
    print(f"[+] 写出 spec 草案：{out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
