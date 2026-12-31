#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""check_quotes：核对 extract-12d.yaml 的 loc.quote 是否逐字出现在原文纯文本里。

用途：抽完一篇范文后，用原文（PDF 文本层 / Zotero 全文缓存）核一遍所有 quote 锚点，
防止「引文是模型改写过的」——这是梯子（频次 → 规范）的地基。

原文纯文本从哪来（仓库不存 PDF，也不存原文）：
  - Zotero：`zotero/data/storage/<KEY>/.zotero-ft-cache`
  - 或任何 PDF 抽文本工具导出的 .txt

判定：
  1) 归一化：统一引号/破折号/连字符（连字符两侧去空格，处理 PDF 断行）、小写、压缩空白；
  2) 先精确子串匹配 → PASS(exact)；
  3) 不过时，整体去标点只留字母数字再匹配 → PASS(lenient)（处理 `(3D-MLT)` / `3D-MLT` 这类排版差）；
  4) 都不中 → FAIL。
  - 引文词数不在 5–12 只 WARN，不算失败。
  - 只有 loc.note（结构锚：无此节、章节列表等）的条目跳过，单独计数。

用法：
  python tools/check_quotes.py corpus/ELSEVIER/digital-rock-ct/zhao2025 --text <txt>
  python tools/check_quotes.py corpus/.../extract-12d.yaml --text <txt> --no-lenient
退出码：有 FAIL → 1；否则 0。
"""
import argparse
import re
import sys
from pathlib import Path

from _common import load_yaml

TRANS = str.maketrans({
    "’": "'", "‘": "'", "`": "'", "´": "'",
    "“": '"', "”": '"', "″": '"', "„": '"',
    "–": "-", "—": "-", "−": "-", "‐": "-", "‑": "-", "‒": "-", "―": "-",
    "\u00a0": " ", "\u2009": " ", "\u202f": " ", "\u200b": "", "\ufeff": "",
    "ﬁ": "fi", "ﬂ": "fl", "ﬀ": "ff", "ﬃ": "ffi", "ﬄ": "ffl",
})

MIN_WORDS, MAX_WORDS = 5, 12


def norm(s: str) -> str:
    s = str(s or "").translate(TRANS).lower()
    s = re.sub(r"\s+", " ", s)
    s = re.sub(r"\s*-\s*", "-", s)      # 连字符两侧去空格（PDF 断行 / 排版空格）
    return s.strip()


def alnum_only(s: str) -> str:
    return re.sub(r"[^a-z0-9]+", "", s)


def check_item(it, hay_norm: str, hay_alnum: str, lenient: bool = True):
    """→ (status, detail)。status ∈ exact / lenient / fail / skip_note / no_anchor"""
    loc = it.get("loc") or {}
    quote = (loc.get("quote") or "").strip()
    if not quote:
        return ("skip_note", "结构锚（loc.note）") if (loc.get("note") or "").strip() else ("no_anchor", "无 quote 也无 note")
    q = norm(quote)
    words = len(q.split())
    note = f"{words}w"
    if q in hay_norm:
        return "exact", note
    if lenient and alnum_only(q) and alnum_only(q) in hay_alnum:
        return "lenient", note + "（去标点后命中）"
    return "fail", note


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("path", help="extract-12d.yaml 或论文目录")
    ap.add_argument("--text", required=True, help="原文纯文本文件（如 Zotero 的 .zotero-ft-cache）")
    ap.add_argument("--no-lenient", action="store_true", help="关闭去标点宽松匹配")
    ap.add_argument("--quiet", action="store_true", help="只打印 FAIL / 汇总")
    args = ap.parse_args()

    p = Path(args.path)
    if p.is_dir():
        p = p / "extract-12d.yaml"
    if not p.exists():
        raise SystemExit(f"[x] 找不到 {p}")
    txt = Path(args.text)
    if not txt.exists():
        raise SystemExit(f"[x] 找不到原文文本 {txt}")

    data = load_yaml(p)
    raw = txt.read_text(encoding="utf-8", errors="ignore")
    hay_norm = norm(raw)
    hay_alnum = alnum_only(hay_norm)

    items = data.get("items", []) or []
    print(f"论文：{p}（{len(items)} 条）｜原文：{txt.name}（归一化后 {len(hay_norm)} 字符）")

    n = {"exact": 0, "lenient": 0, "fail": 0, "skip_note": 0, "no_anchor": 0, "warn_len": 0}
    for it in items:
        status, detail = check_item(it, hay_norm, hay_alnum, lenient=not args.no_lenient)
        n[status] = n.get(status, 0) + 1
        loc = it.get("loc") or {}
        quote = (loc.get("quote") or "").strip()
        if status in ("exact", "lenient"):
            w = len(norm(quote).split())
            if not (MIN_WORDS <= w <= MAX_WORDS):
                n["warn_len"] += 1
                if not args.quiet:
                    print(f"  [WARN] {it.get('id')} 引文 {w} 词（建议 {MIN_WORDS}–{MAX_WORDS}）：{quote[:70]}")
        if args.quiet and status not in ("fail",):
            continue
        label = {"exact": "PASS", "lenient": "PASS*", "fail": "FAIL", "skip_note": "SKIP", "no_anchor": "--"}[status]
        if status == "fail":
            print(f"  [FAIL] {it.get('id')} 未在原文找到（{detail}）：{quote[:90]}")
        elif status == "no_anchor":
            print(f"  [ -- ] {it.get('id')} 无 quote 也无 note（不入频次）")
        elif not args.quiet:
            print(f"  [{label}] {it.get('id')} {detail}")

    total = n["exact"] + n["lenient"] + n["fail"]
    print(
        f"汇总：quote {total} 条 → PASS {n['exact'] + n['lenient']}（exact {n['exact']} / lenient {n['lenient']}）"
        f" ｜ FAIL {n['fail']} ｜ 结构锚 {n['skip_note']} ｜ 无锚 {n['no_anchor']} ｜ 词数告警 {n['warn_len']}"
    )
    return 1 if n["fail"] else 0


if __name__ == "__main__":
    raise SystemExit(main())
