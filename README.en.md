# paper-reviewer

[中文](./README.md) ｜ **English**

> A local skill + small toolkit that gives an academic manuscript a **structured checkup**: "something reads off" becomes findings with **line numbers, rule IDs, and verifiable evidence** — and mines a **reusable writing spec** out of a corpus of model papers by frequency.

Built for researchers who write and review their own papers. Validated scenario: **Computers & Geosciences (Elsevier) · digital rock / rock-image super-resolution**. The framework itself is domain-agnostic: swap the `venue` / `domain` rule packs to migrate (a CVPR-style conference slot is reserved).

---

## The three things it does

1. **Checkup** — 12-dimension framework + rule ledger; every finding is "finding → evidence (line / number / quote) → rule → minimal fix", and any author can verify it in 30 seconds.
2. **Spec mining** — decompose model papers into 12-dimensional items (with quote anchors and tiers), then turn `k/N` frequency into a per-section writing spec. **Statistics over a corpus, not a summary of one paper.**
3. **Project isolation** — one `paper.yaml` pointer per manuscript: rules and corpus are shared, claims and evidence are isolated. When writing paper B you cannot see paper A's conclusions or finding IDs.

What it does not do: it never edits your manuscript, never invents data, never judges novelty, never picks a venue for you.

---

## Core features

| Feature | What it means |
|---|---|
| **12-dimension framework** | Title / Abstract / Intro paragraphs / Gap & tension / Contributions / Related work / Method narrative / Experiments / Figures & tables / Language & conclusion / Highlight techniques / Pitfalls |
| **104-rule ledger** | General 65 (zlab writing-guide + cs-paper-writing + hzwer + figure-guide) · C&G 2026 pack 8 · digital-rock domain pack 30 · AGU pack 1; each with `strength / since / level / evidence / conflict_group` |
| **Project isolation** | `projects/<p>/paper.yaml` decides what this paper can see; `tools/bundle.py` prints the load manifest (path + sha) — verifiable, not trusted |
| **Model-paper corpus** | `corpus/<venue>/<domain>/`: `_sampling-frame.yaml` (quota 3+3+2+2; read from the corpus folder first, falling back to the shared `corpus/_sampling-frame.yaml`) + `_index.yaml` + per-paper `meta.yaml / extract-12d.yaml / extract-12d.md`. Two corpora today: `CG/digital-rock-sr` (10 papers, 1 extracted) and `ELSEVIER/digital-rock-ct` (3 papers, 3 extracted) |
| **Tiers T1–T5** | T1 landmark / T2 same-journal / T3 recent two years (**counted**); T4 reference work / T5 anti-example (**not counted**). Frequency reports total + T1 group + T2T3 group, and sorts patterns into common / landmark-leaning / optional variant / archive — plus a separate **pitfall band** for any `pattern_key` starting with `pitfall.` (never banded by threshold) |
| **Spec freezing** | `paper.yaml`'s `spec: <slug>@v1.0` is the freeze point; a spec is only drafted at `n ≥ 8`; upgrading must be explicit and carry a changelog |
| **Evidence anchors** | Every extracted item needs a 5–12 word verbatim `loc.quote` (structural observations may use `loc.note`); no anchor, no frequency. `tools/check_quotes.py` re-checks every quote against the source text (PDF text layer / Zotero full-text cache) so paraphrased quotes cannot slip in |
| **De-contented extraction** | Extracts store *how it is written*; *what it claims* lives in `meta.yaml.claims` — so a model paper's conclusion is never mistaken for your claim |
| **Sub-session queue** | `work/queue.yaml`: the main session dispatches batch extraction / per-section audits to sub-sessions; you only talk to the main session |
| **Single-user light** | 6 `p-` entries, no database, PDFs never stored; auditing works with `spec: none` (ledger + packs only) |
| **Self-test** | `tools/selftest.py`: 10 synthetic fixture papers exercise the `n≥8` spec branch (banding, denominator discipline, unanchored drop, pitfall band), 22 assertions, writes nothing into the repo |

---

## Install

Requirements: **Python 3.9+** and `pyyaml` (`pip install pyyaml`). No other dependencies.

```bash
git clone https://github.com/wjk-oss/paper-reviewer-skill.git paper-reviewer
cd paper-reviewer
pip install pyyaml
python tools/selftest.py     # optional: 20/20 PASS expected
```

As a WorkBuddy / Agent Skill: drop the whole directory into `~/.workbuddy/skills/paper-reviewer/` (or project-level `.workbuddy/skills/`). The entry points are the six `p-` commands (see `SKILL.md`). It also works fully manually: `SKILL.md` is the workflow for the model, `tools/` are plain runnable scripts.

> Five-minute walkthrough: [`QUICKSTART.en.md`](./QUICKSTART.en.md) (also [`中文`](./QUICKSTART.md)). Design rationale: [`docs/DESIGN.md`](./docs/DESIGN.md). Release metadata: [`docs/PUBLISH.md`](./docs/PUBLISH.md).

---

## The six entries (`p-` prefix)

| Entry | What it does | Writes to |
|---|---|---|
| `p-init` | Create a project (`paper.yaml` + four `work/` files); `--adopt <src>` points at an existing manuscript instead of copying it | `projects/<p>/` |
| `p-bundle` | Print the load manifest (path + version + sha); the isolation check | read-only |
| `p-audit` | Audit the manuscript: 12 dimensions + rules + claim–evidence reconciliation + table arithmetic → findings | `reports/`, `work/state.md` |
| `p-advise` | Section-level advice under the frozen spec + `style-me.yaml` (original → rewrite → rule) | `reports/` |
| `p-extract` | Ingest a model paper: assign tiers → 12-dimension extraction (quote-anchored) → `check_quotes` verification → render md → update index | `corpus/` |
| `p-tally` | Recompute `_tiers.md`, `k/N` (total / T1 group / T2T3 group), print conflict groups; `pitfall.*` goes to its own band; draft a spec only at `n≥8` | `specs/` (draft) |

Scripts: `tools/bundle.py`, `tools/audit_basic.py`, `tools/tally.py`, `tools/render_extract.py`, `tools/check_quotes.py`, `tools/check_isolation.py`, `tools/selftest.py`.

---

## Repository layout

```
paper-reviewer/
├── SKILL.md                      # routing + workflow of the six p- entries
├── README.md · README.en.md · QUICKSTART.md · QUICKSTART.en.md · LICENSE
├── docs/DESIGN.md                # design decisions (isolation / tiers / freeze / conflicts)
├── docs/PUBLISH.md               # release metadata (description / topics / steps)
├── rules/
│   ├── ledger.yaml               # 65 general rules + conflict groups
│   └── packs/
│       ├── venue-CG-2026.yaml    # Computers & Geosciences pack
│       ├── venue-AGU-2026.yaml   # AGU (WRR/GRL/JGR) pack
│       └── domain-digital-rock.yaml
├── corpus/
│   ├── _sampling-frame.yaml              # shared sampling frame (or one per corpus)
│   ├── CG/digital-rock-sr/               # corpus 1: C&G · digital-rock super-resolution (10 papers, 1 extracted)
│   │   ├── _index.yaml · _tiers.md       # _tiers.md is generated by tally.py
│   │   └── zhao2022/{meta.yaml, extract-12d.yaml, extract-12d.md}
│   └── ELSEVIER/digital-rock-ct/         # corpus 2: Elsevier · core-CT segmentation/reconstruction (3 papers, 3 extracted)
│       ├── _sampling-frame.yaml · _index.yaml · _tiers.md
│       └── {zhao2025, zhao2026, fan2026}/{meta.yaml, extract-12d.yaml, extract-12d.md}
├── specs/                        # build artefacts (written by tally.py; do not hand-edit)
├── templates/                    # paper.yaml / extract-12d / report
├── tools/                        # bundle · audit_basic · tally · render_extract · check_quotes · check_isolation · selftest
└── projects/
    ├── _example/                 # minimal example (tracked)
    └── <your-paper>/             # your manuscript (gitignored by default)
```

---

## Design notes (why these layers)

- **Arbitration ladder**: `venue/journal official > venue pack > domain pack > general ledger > style preference`. Same-level conflicts are not forced; they go to the spec's "open disagreement" section and the report (e.g. are table captions above or below?).
- **Isolation** separates *claims*, while *rules and corpus* are shared: `paper.yaml` + directory boundaries + `bundle` fingerprints. **No cache switching** — there is no model cache to flush.
- **Rules have a date**: every rule carries `since`. One model paper only says "it is written this way"; `k/N ≥ 60%` over ten same-tier papers is what makes it a common practice. T1 ≥ 2/3 with total < 60% is labelled "landmark-leaning" and only counts as a bonus, never a must.
- **Tiers are not journal quartiles**: T1–T5 measure a paper's exemplary role *for this corpus*, not its impact factor; so tiers live in the corpus `meta.yaml`, not in Zotero.
- **Never writes back**: everything goes to `reports/`; you paste the fixes. `style-me.yaml` is your personal taste layer and overrides general specs.

---

## Status & known limits

- Validated on: 1 C&G manuscript (`projects/manuscript-A/`, local only) and 4 extracted model papers (`CG/digital-rock-sr` Zhao 2022, public-page-level evidence, paywalled parts marked `✗/◐`; `ELSEVIER/digital-rock-ct` zhao2025 / zhao2026 / fan2026, Zotero full-text cache, all 90 quotes verified verbatim by `check_quotes`).
- Neither corpus reaches 8 papers yet (`CG` n=1, `ELSEVIER` n=3), so **no spec has been generated**; the example project runs with `spec: none` (ledger + packs only) — a designed path, not a bug.
- `tally --min-n 3` was exercised on the `ELSEVIER` corpus (temp dir, not committed): 53 `pattern_key`s → 24 common, 4 pitfall (`abstract-no-numbers` 3/3, `typo-or-grammar-slip` 2/3, `claim-superiority-unquantified` 1/3, `copy-paste-residue` 1/3); banding and three-row frequency behave as designed.
- **The `n≥8` spec branch is still covered only by the synthetic self-test** (`tools/selftest.py`, 22/22 PASS): banding, three-row frequency, T4 excluded from the denominator, unanchored items dropped, same-level conflicts listed, pitfall band isolation — but it has **not yet reached n≥8 on a real corpus**.
- Rule packs reflect public sources as of 2026-12-31; re-check the journal's current guide before submission (C&G's scope / code policy wording is recent).
- Single-user by default: no confirmation audit trail, no multi-user permissions; add gates yourself if you need a team.

## Credits / licence

- Rule sources: **zlab writing-guide / figure-guide** (Zhuang Liu's group; no LICENSE — only IDs + our own summaries + links are kept), **cs-paper-writing**, **hzwer/WritingAIPaper** (MIT).
- This repository's code and docs: MIT, see [`LICENSE`](./LICENSE).
