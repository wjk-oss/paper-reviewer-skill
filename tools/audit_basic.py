#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""p-audit 的量化底座：对一份 LaTeX 稿件做只读体检（不写任何文件）。
用法: python tools/audit_basic.py <main.tex> [--json]
产出：体量 / 摘要 / 引言 / 引文与交叉引用 / 图表与 caption / 语言层 / 长句 Top3。
"""
import argparse
import collections
import json
import re
import statistics
import sys
from pathlib import Path


def strip_comments(s):
    out = []
    for ln in s.split("\n"):
        m = re.search(r"(?<!\\)%", ln)
        out.append(ln[: m.start()] if m else ln)
    return "\n".join(out)


def clean(s):
    s = re.sub(r"\\begin\{[^}]*\}|\\end\{[^}]*\}", " ", s)
    s = re.sub(r"\\includegraphics(\[[^\]]*\])?\{[^}]*\}", " ", s)
    s = re.sub(r"\\label\{[^}]*\}|\\ref\{[^}]*\}|\\cite[p]?t?\{[^}]*\}|\\captionsetup(\[[^\]]*\])?\{[^}]*\}", " ", s)
    s = re.sub(r"\$[^$]*\$", " MATH ", s)
    s = re.sub(r"\\[a-zA-Z]+\*?(\[[^\]]*\])?(\{[^{}]*\})?", " ", s)
    s = re.sub(r"[{}]", " ", s)
    s = re.sub(r"\s+", " ", s)
    return s.strip()


def wc(s):
    return len(re.findall(r"[A-Za-z][A-Za-z\-']*", s))


def split_sections(tex):
    pat = re.compile(r"\\section\*?\{([^}]*)\}")
    marks = [(m.start(), m.group(1)) for m in pat.finditer(tex)]
    marks.append((len(tex), "__END__"))
    out = []
    for i in range(len(marks) - 1):
        out.append((marks[i][1], tex[marks[i][0]: marks[i + 1][0]]))
    return out


def analyze(path):
    raw = Path(path).read_text(encoding="utf-8", errors="ignore")
    tex = strip_comments(raw)
    data = {"path": str(path), "lines": len(raw.splitlines())}
    data["words"] = wc(clean(tex))
    data["sections"] = {n: wc(clean(seg)) for n, seg in split_sections(tex) if n != "__END__"}

    m = re.search(r"\\begin\{abstract\}(.*?)\\end\{abstract\}", tex, re.S)
    if m:
        ab = clean(m.group(1))
        ab_sents = [x for x in re.split(r"(?<=[.!?])\s+", ab) if len(x.split()) > 3]
        data["abstract"] = {
            "words": wc(ab),
            "sentences": len(ab_sents),
            "digits": re.findall(r"\d+(?:\.\d+)?%?", m.group(1)),
            "has_citation": bool(re.search(r"\\cite", m.group(1))),
        }
    else:
        data["abstract"] = None

    intro = dict(split_sections(tex)).get("Introduction", "")
    paras = [p for p in re.split(r"\n\s*\n", intro) if p.strip() and not p.strip().startswith(("\\begin", "%"))]
    data["intro_paras"] = [wc(clean(p)) for p in paras if wc(clean(p)) > 0]
    data["intro_paras_all"] = [wc(clean(p)) for p in paras]

    cites = re.findall(r"\\cite[p]?t?\{([^}]*)\}", tex)
    keys = [k.strip() for c in cites for k in c.split(",") if k.strip()]
    data["citations"] = len(cites)
    data["unique_cites"] = len(set(keys))
    data["nocite_star"] = "\\nocite{*}" in tex

    labels = re.findall(r"\\label\{([^}]*)\}", tex)
    refs = re.findall(r"\\ref\{([^}]*)\}", tex)
    data["labels"] = len(labels)
    data["refs"] = len(refs)
    data["undefined_refs"] = sorted({r for r in refs if r not in labels})
    data["unused_labels"] = sorted({l for l in labels if l not in refs and not l.startswith("eqn")})
    data["dup_labels"] = sorted(k for k, v in collections.Counter(labels).items() if v > 1)

    figs = tex.count("\\begin{figure}")
    tabs = tex.count("\\begin{table}")
    caps = [m.group(1).strip().replace("\n", " ") for m in re.finditer(r"\\caption\{((?:[^{}]|\{[^{}]*\})*)\}", tex)]
    data["figures"] = figs
    data["tables"] = tabs
    data["captions"] = len(caps)
    data["short_captions_le6"] = sum(1 for c in caps if len(c.split()) <= 6)
    data["caption_preview"] = [c[:90] for c in caps]

    flat = clean(tex)
    words = ["novel", "critical", "great", "delve", "underscore", "significantly",
             "state-of-the-art", "SOTA", "obviously", "note that", "it is worth", "which"]
    data["freq"] = {w: len(re.findall(r"\b" + re.escape(w) + r"\b", flat, re.I)) for w in words}
    data["emdash"] = tex.count("---")
    data["dashdash"] = len(re.findall(r"(?<!-)--(?!-)", tex))
    data["comment_lines"] = sum(1 for ln in raw.split("\n") if ln.strip().startswith("%"))

    sents = [s.strip() for s in re.split(r"(?<=[.!?])\s+", flat) if len(s.strip()) > 20]
    lens = [wc(s) for s in sents]
    if lens:
        data["sent"] = {
            "n": len(lens),
            "mean": round(statistics.mean(lens), 1),
            "median": statistics.median(lens),
            "p90": sorted(lens)[int(0.9 * len(lens))],
            "max": max(lens),
        }
        data["longest"] = [{"words": L, "text": s[:160]} for L, s in sorted(zip(lens, sents), reverse=True)[:3]]
    return data


def print_report(d):
    print("=" * 68)
    print("audit_basic · 量化体检（只读）")
    print("=" * 68)
    print(f"文件: {d['path']}   行数: {d['lines']}   正文词数≈{d['words']}")
    print("-- 章节词数 --")
    for k, v in d["sections"].items():
        print(f"  {k:<32} {v}")
    if d["abstract"]:
        a = d["abstract"]
        print(f"-- 摘要 -- 词数≈{a['words']}  句数≈{a['sentences']}  数字={a['digits']}  含引用={a['has_citation']}")
    else:
        print("-- 摘要 -- 未找到 abstract 环境")
    print(f"-- 引言 -- 段落数={len(d['intro_paras'])} 各段词数={d['intro_paras']}")
    print(f"-- 引用 -- cite 次数={d['citations']} 唯一 key={d['unique_cites']} \\nocite{{*}}={d['nocite_star']}")
    print(f"-- 交叉引用 -- labels={d['labels']} refs={d['refs']} 未定义={d['undefined_refs']} 未被引={d['unused_labels']} 重复={d['dup_labels']}")
    print(f"-- 图表 -- figure={d['figures']} table={d['tables']} caption={d['captions']} 其中≤6词={d['short_captions_le6']}")
    print(f"-- 注释行 -- {d['comment_lines']} 行以 % 开头")
    print("-- 词频 --")
    print("  " + "  ".join(f"{k}={v}" for k, v in d["freq"].items()))
    print(f"-- 破折号 -- ---×{d['emdash']}  --×{d['dashdash']}")
    if "sent" in d:
        s = d["sent"]
        print(f"-- 句长 -- 句数={s['n']} 均={s['mean']} 中位={s['median']} p90={s['p90']} 最长={s['max']}")
        for x in d["longest"]:
            print(f"   [{x['words']} 词] {x['text']}...")
    print("=" * 68)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("tex")
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args()
    data = analyze(args.tex)
    if args.json:
        print(json.dumps(data, ensure_ascii=False, indent=2))
    else:
        print_report(data)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
