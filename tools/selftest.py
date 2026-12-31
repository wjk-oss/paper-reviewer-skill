#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""自测：用 10 篇合成 fixture（3×T1 / 3×T2 / 2×T3 / 2×T4）跑 tally 的 n≥8 spec 分支。

真实语料只有 1 篇（n=1 < 8），下面三件事在真语料上跑不到，只能靠 fixture 验：
  1) n≥8 时能出 spec 草案（分带 + 三行频次）；
  2) 分带正确：共性 / 标杆倾向 / 可选变体 / 留档；
  3) 分母纪律：T4 不进分母；无锚（无 quote/note）的条目不入频次；
  4) pitfall.* 条目只进「避坑」带，不按 k/N 落进其它带。

fixture 建在临时目录，**不写 corpus/、不写 specs/、不改任何仓库文件**。

用法：python tools/selftest.py        # 全过退出 0，有失败退出 1
"""
import re
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

T1 = ["t1a", "t1b", "t1c"]
T2 = ["t2a", "t2b", "t2c"]
T3 = ["t3a", "t3b"]
T4 = ["t4a", "t4b"]
EFFECTIVE = T1 + T2 + T3
ALL = EFFECTIVE + T4

# pattern_key → 出现在哪些篇目
PLAN = {
    "common.all": EFFECTIVE,                                       # 8/8 → 共性
    "common.majority": ["t1a", "t1b", "t1c", "t2a", "t2b", "t3a"],  # 6/8 → 共性
    "star.t1-heavy": ["t1a", "t1b", "t1c", "t2a"],                 # 4/8，T1 3/3 → 标杆倾向
    "variant.mid": ["t2a", "t2b", "t3a"],                          # 3/8 → 可选变体
    "t2.only": T2,                                                 # 3/8，T1 0/3 → 可选变体（不进标杆倾向）
    "rare.low": ["t1a", "t3b"],                                    # 2/8 → 留档
    "t4.only": T4,                                                 # 仅 T4 → 不该出现
    "pitfall.abstract-no-numbers": ["t1a", "t2a", "t3a"],          # 3/8；pitfall.* → 只进避坑带，不进变体
}
# pattern_key=un.anchored，但 loc 只有 sec、没有 quote/note → 不该出现
UNANCHORED_KEY = "un.anchored"

TIERS = {**{i: "[T1]" for i in T1}, **{i: "[T2]" for i in T2},
         **{i: "[T3]" for i in T3}, **{i: "[T4]" for i in T4}}


def build_fixture(root: Path) -> Path:
    corpus = root / "corpus"
    corpus.mkdir(parents=True)
    idx = ["# selftest fixture（合成，非真实语料）", "corpus: selftest", "papers:"]
    for pid in ALL:
        idx.append(f"  - {{id: {pid}, tiers: {TIERS[pid]}, status: extracted}}")
    (corpus / "_index.yaml").write_text("\n".join(idx) + "\n", encoding="utf-8")

    for pid in ALL:
        d = corpus / pid
        d.mkdir()
        items = []
        for key, members in PLAN.items():
            if pid in members:
                items.append(
                    f"  - id: {pid}-{key}\n"
                    f"    dim: 3\n"
                    f"    pattern_key: {key}\n"
                    f"    technique: fixture\n"
                    f"    loc: {{sec: intro, quote: \"selftest quote for {key}\"}}\n"
                    f"    grade: \"✓\"\n"
                    f"    why: fixture\n"
                    f"    when_not: n/a"
                )
        if pid in EFFECTIVE:
            items.append(
                f"  - id: {pid}-unanchored\n"
                f"    dim: 3\n"
                f"    pattern_key: {UNANCHORED_KEY}\n"
                f"    technique: fixture-no-anchor\n"
                f"    loc: {{sec: intro}}\n"
                f"    grade: \"✓\"\n"
                f"    why: fixture\n"
                f"    when_not: n/a"
            )
        text = (
            f"# fixture: {pid}（合成语料，仅用于自测）\n"
            f"paper: {pid}\n"
            f"schema: extract-12d/v0.1\n"
            f"items:\n" + "\n".join(items) + "\n"
        )
        (d / "extract-12d.yaml").write_text(text, encoding="utf-8")
    return corpus


def run_tally(corpus: Path, specs: Path, min_n: int = 8):
    cmd = [
        sys.executable, str(ROOT / "tools" / "tally.py"),
        "--corpus-dir", str(corpus), "--slug", "selftest",
        "--specs-dir", str(specs), "--min-n", str(min_n),
    ]
    return subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8")


def sections(text: str):
    """按 `## 标题` 切段 → {标题: 正文}。"""
    out, cur, buf = {}, None, []
    for line in text.split("\n"):
        if line.startswith("## "):
            if cur is not None:
                out[cur] = "\n".join(buf)
            cur, buf = line[3:].strip(), []
        elif cur is not None:
            buf.append(line)
    if cur is not None:
        out[cur] = "\n".join(buf)
    return out


def sec(secs, keyword):
    for k, v in secs.items():
        if keyword in k:
            return v
    return ""


def main():
    checks = []

    def check(name, ok, detail=""):
        checks.append((name, bool(ok), detail))
        print(f"  [{'PASS' if ok else 'FAIL'}] {name}" + (f" — {detail}" if detail and not ok else ""))

    with tempfile.TemporaryDirectory(prefix="pr_selftest_") as tmp:
        tmp = Path(tmp)
        corpus = build_fixture(tmp)

        # --- 分支 1：n=8 出 spec
        specs = tmp / "specs"
        proc = run_tally(corpus, specs, min_n=8)
        draft = specs / "selftest-v1.0.draft.md"
        check("n≥8 时 tally 退出码 0", proc.returncode == 0, proc.stderr[-300:])
        check("n≥8 时写出 spec 草案", draft.exists(), proc.stdout[-300:])
        text = draft.read_text(encoding="utf-8") if draft.exists() else ""
        secs = sections(text)

        check("头部记 n=8 且 T1=3 / T2+T3=5", ("n=8" in text and "T1=3" in text and "T2+T3=5" in text), text[:200])
        check("T1 组 n=3 < 5 → 标小样本", "小样本" in text)
        check("T4 不进分母（t4.only 不出现）", "t4.only" not in text)
        check("无锚条目不入频次（un.anchored 不出现）", UNANCHORED_KEY not in text)

        common = sec(secs, "共性手法")
        check("共性：common.all 8/8 在列", "common.all" in common)
        check("共性：common.majority 6/8 在列", "common.majority" in common)
        check("共性：star.t1-heavy 不在共性", "star.t1-heavy" not in common)

        star = sec(secs, "标杆倾向")
        check("标杆倾向：star.t1-heavy（4/8 但 T1 3/3）在列", "star.t1-heavy" in star)
        check("标杆倾向：t2.only（T1 0/3）不在列", "t2.only" not in star)

        variant = sec(secs, "可选变体")
        check("变体：variant.mid 3/8 在列", "variant.mid" in variant)
        check("变体：t2.only 3/8 在列", "t2.only" in variant)

        low = sec(secs, "留档")
        check("留档：rare.low 2/8 在列", "rare.low" in low)

        pit = sec(secs, "避坑")
        check("避坑：pitfall.abstract-no-numbers 进避坑带", "pitfall.abstract-no-numbers" in pit)
        check("避坑：pitfall.* 不按阈值落进变体带", "pitfall.abstract-no-numbers" not in variant)

        pending = sec(secs, "分歧项")
        resolved = sec(secs, "已由裁决阶梯解决")
        check("分歧项：caption_position 同级冲突写进分歧项", "caption_position" in pending)
        check("已解决：related_work_position 不进分歧项", "related_work_position" not in pending)
        check("已解决：related_work_position 记在 resolved 段", "related_work_position" in resolved)

        # --- 分支 2：n<min_n 不出 spec
        specs2 = tmp / "specs2"
        proc2 = run_tally(corpus, specs2, min_n=9)
        check("n<min_n 时仍退出 0", proc2.returncode == 0, proc2.stderr[-300:])
        check("n<min_n 时不写 spec", not (specs2 / "selftest-v1.0.draft.md").exists())
        check("n<min_n 时提示样本不足", "样本不足" in proc2.stdout)

    failed = [c for c in checks if not c[1]]
    print()
    print(f"selftest: {len(checks) - len(failed)}/{len(checks)} PASS")
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
