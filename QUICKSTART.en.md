# Quick Start (5 minutes)

[中文](./QUICKSTART.md) ｜ **English**

> Requirements: Python 3.9+ and `pyyaml` (`pip install pyyaml`). All commands run from the repo root.

## 0 Check the repo is healthy

```bash
cd paper-reviewer
python tools/selftest.py                 # spec branch self-test → 22/22 PASS
python tools/tally.py                    # expect: 10 papers; T1=3 T2=3 T3=2 T4=2; n=1 < 8 → no spec
python tools/tally.py --corpus ELSEVIER/digital-rock-ct  # second corpus: 3 papers, n=3 < 8 → no spec
python tools/check_isolation.py --project _example   # PASS
```

> `projects/manuscript-A` exists only on the original author's machine (`.gitignore`); use `--project _example` after a public clone.

## 1 Create your own project (your manuscript is not copied)

```bash
cp -r projects/_example projects/my-paper
```

Edit `projects/my-paper/paper.yaml`:

```yaml
paper: my-paper
code: P                 # finding-ID prefix: P-F01, P-F02, ...
venue: CG-2026          # or AGU-2026
domain: digital-rock
corpus: CG/digital-rock-sr
spec: none              # keep none until a spec is frozen
rules_lock: "2026-12-31"
src: "D:/path/to/your/main.tex"   # your manuscript's main file
```

Print the load manifest:

```bash
python tools/bundle.py --project my-paper
```

Check three things: required files `[ok]`, `cross-project leaks: 0`, and the `spec: none` note ("ledger + packs only").

## 2 Quantitative baseline (read-only)

```bash
python tools/audit_basic.py "D:/path/to/your/main.tex"
```

Prints: words per section / abstract words, sentences and digits / words per intro paragraph / citations / figures, tables and captions / word frequencies (novel, significantly, which…) / em-dashes / sentence length stats / longest sentences.

## 3 Ask the skill for an audit (`p-audit`)

Say in chat (or follow `SKILL.md` manually):

> **Run paper-reviewer p-audit on my-paper**

It will:
1. run `bundle` and put the manifest into report §0 (`spec: none` is stated explicitly);
2. run `audit_basic` + read ledger/packs + scan along the 12 dimensions;
3. write `projects/my-paper/reports/YYYY-MM-DD_audit_v1.md`: verdict → P0/P1/P2 (each with line, rule ID, minimal fix) → 12-dimension coverage → open facts;
4. update `work/state.md`. **Your manuscript is never modified.**

IDs: `<code>-F01` increase and are never reused; the next audit first goes through §4 (fixed / open / still there).

## 4 Drop a model paper into the corpus (`p-extract`)

1. Create `corpus/CG/digital-rock-sr/<id>/` and write `meta.yaml` (tiers required, T1–T5 defined in `corpus/_sampling-frame.yaml`; **no PDFs in the repo**).
2. Write `extract-12d.yaml` from `templates/extract-12d.template.yaml`: each item needs `loc.quote` (5–12 words verbatim) or a structural anchor `loc.note`.
3. Verify the quotes against the source text (PDF-extracted txt, or Zotero's `storage/<KEY>/.zotero-ft-cache`):

```bash
python tools/check_quotes.py corpus/CG/digital-rock-sr/hou2021 --text <source.txt>
# any FAIL → fix the quote (or downgrade to loc.note); never commit an unverified quote
```

4. Render the human-readable view (**do not hand-edit the md**):

```bash
python tools/render_extract.py corpus/CG/digital-rock-sr/hou2021
```

5. Set the paper's `status` to `extracted` in `_index.yaml`.
6. Run `python tools/tally.py` → `_tiers.md` is refreshed (`pitfall.*` keys go to their own band).
7. For another corpus, pass `--corpus`: `python tools/tally.py --corpus ELSEVIER/digital-rock-ct` (its own `_sampling-frame.yaml` takes precedence).

> Pilot on 2 papers (gold standard + one same-tier) before batch-extracting the rest; no spec before `n ≥ 8`.

## 5 Spec: only at n ≥ 8, and then freeze it

```bash
python tools/tally.py            # n≥8 → writes specs/CG-digital-rock-sr-v1.0.draft.md
```

1. Review the draft yourself (it is frequency, not an order).
2. Freeze: drop `.draft` from the filename, then change `spec: none` to `spec: CG-digital-rock-sr@v1.0` in `paper.yaml`. Old spec files are kept; rollback = change the version number back.
3. From then on `p-audit` / `p-advise` follow the frozen spec; upgrading goes through `tally` → review → edit that one line again.

## 6 Day-to-day usage

| When | You say | What happens |
|---|---|---|
| Before drafting / revising a section | `p-advise --section intro` | Advice under spec + your `style-me.yaml` (original → rewrite → rule) |
| First draft done | `p-audit` | Full audit report (P0 first) |
| A section revised | `p-audit --section intro` | That section only; stable IDs with a re-check table |
| Before submission | `p-bundle` + a last `p-audit` | Confirm loaded versions and zero compliance gaps |

## FAQ

- **Can it audit with `spec: none`?** Yes — ledger + packs only, and the report header says "no corpus spec used". That is the normal path while the corpus is below 8 papers.
- **Why no PDFs?** Copyright and size; the corpus stores DOI + quote anchors + abstract-level evidence. Paywalled parts are marked `◐ / ✗`, never guessed.
- **What about a Chinese version?** Sync only at submission milestones or when you ask; the Chinese file records `src_sha256` and is marked "out of date" when behind.
- **Can rules be changed?** Yes — every rule carries `source / evidence / strength / since`. Disable one per project in `paper.yaml` → `rules_off` (the report echoes "disabled"), or set `default_on: false` in `rules/ledger.yaml`.
- **How do I add a journal/conference?** Copy `rules/packs/venue-CG-2026.yaml` to `venue-<name>.yaml` and point `paper.yaml` at it.
- **How do I verify isolation?** `python tools/check_isolation.py --project my-paper`: neither the manifest nor the report may contain another project's paths or `XX-Fxx` IDs.
