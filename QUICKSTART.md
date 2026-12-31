# Quick Start（5 分钟）

**中文** ｜ [English](./QUICKSTART.en.md)

> 依赖：Python 3.9+ 与 `pyyaml`（`pip install pyyaml`）。以下命令都在仓库根目录执行。

## 0 先看仓库是否健康

```bash
cd paper-reviewer
python tools/selftest.py                 # spec 分支自测 → 应 22/22 PASS
python tools/tally.py                    # 应输出：共 10 篇；T1=3 T2=3 T3=2 T4=2；n=1 < 8 → 不生成 spec
python tools/tally.py --corpus ELSEVIER/digital-rock-ct  # 第二档：共 3 篇，n=3 < 8 → 不出 spec
python tools/check_isolation.py --project manuscript-A   # 本地示例：PASS
```

> 公开 clone 后 `projects/manuscript-A` 不在库里（`.gitignore`）；可用 `--project _example` 代替。

## 1 建一个自己的项目（不复制你的稿子）

```bash
cp -r projects/_example projects/my-paper
```

编辑 `projects/my-paper/paper.yaml`：

```yaml
paper: my-paper
code: P                 # 发现编号前缀：P-F01、P-F02…
venue: CG-2026          # 或 AGU-2026
domain: digital-rock
corpus: CG/digital-rock-sr
spec: none              # 还没有规范时保持 none
rules_lock: "2026-12-31"
src: "D:/path/to/your/main.tex"   # 你的稿件主文件
```

跑一次载入清单：

```bash
python tools/bundle.py --project my-paper
```

看三件事：必需文件都 `[ok]`、`跨 project 泄漏: 0`、`spec: none` 时会提示“仅依据 ledger + packs”。

## 2 量化体检（只读）

```bash
python tools/audit_basic.py "D:/path/to/your/main.tex"
```

输出：章节词数 / 摘要词数·句数·数字 / 引言各段词数 / 引用 / 图表与 caption / 词频（novel、significantly、which…）/ 破折号 / 句长统计 / 最长句 Top3。

## 3 让 skill 做一次审计（`p-audit`）

在对话里说（或按 `SKILL.md` 手动执行）：

> **用 paper-reviewer 的 p-audit 审 my-paper**

它会：
1. 跑 `bundle` 把载入清单放进报告 §0（`spec: none` 会写明「未使用语料规范」）；
2. 跑 `audit_basic` + 读 ledger/packs + 按 12 维扫描；
3. 写 `projects/my-paper/reports/YYYY-MM-DD_audit_v1.md`：五句话结论 → P0/P1/P2（每条带行号、规则 ID、最小改动）→ 12 维覆盖 → 待核事实；
4. 更新 `work/state.md`。**不改你的稿子。**

报告编号规则：`<code>-F01` 递增不复用；下一轮审计先在 §4 里逐条复核「已修 / 未修 / 仍存」。

## 4 往语料库里丢一篇范文（`p-extract`）

1. 在 `corpus/CG/digital-rock-sr/` 下建目录（如 `hou2021/`），写 `meta.yaml`（tiers 必填，T1–T5 定义见 `corpus/_sampling-frame.yaml`；**PDF 不放仓库**）。
2. 按 `templates/extract-12d.template.yaml` 写 `extract-12d.yaml`：每条要有 `loc.quote`（5–12 词连续原句）或结构锚 `loc.note`。
3. 回核引文（quote 必须逐字；原文用 PDF 抽出的 txt 或 Zotero 的 `storage/<KEY>/.zotero-ft-cache`）：

```bash
python tools/check_quotes.py corpus/CG/digital-rock-sr/hou2021 --text <原文纯文本>
# FAIL 就改 quote（或降级为 loc.note），别带病入库
```

4. 生成人读版（**不要手改 md**）：

```bash
python tools/render_extract.py corpus/CG/digital-rock-sr/hou2021
```

5. 把 `_index.yaml` 里该篇 `status` 改成 `extracted`。
6. 想看层级视图：再跑 `python tools/tally.py` → 更新 `_tiers.md`（`pitfall.*` 会单独进避坑带）。
7. 换一档语料就换 `--corpus`：`python tools/tally.py --corpus ELSEVIER/digital-rock-ct`（采样框优先读该目录的 `_sampling-frame.yaml`）。

> 先抽 2 篇（金标准 + 1 篇同层）验证模板，再批量抽其余；n < 8 时不出规范。

## 5 规范：n ≥ 8 才生成，生成后要冻结

```bash
python tools/tally.py            # n≥8 → 写 specs/CG-digital-rock-sr-v1.0.draft.md
```

1. 你 review 草稿；有异议直接说（它只是频次，不是命令）。
2. 冻结：你 review 后把 `specs/CG-digital-rock-sr-v1.0.draft.md` 去掉 `.draft` 改名，再把 `paper.yaml` 的 `spec: none` 改成 `spec: CG-digital-rock-sr@v1.0`（旧 spec 文件不删，回滚 = 改回版本号）。
3. 之后 `p-audit` / `p-advise` 按冻结版走；升版要重新走 `tally` → review → 改这一行。

## 6 日常怎么用

| 时刻 | 你说 | 发生什么 |
|---|---|---|
| 动笔前 / 改某节前 | `p-advise --section intro` | 按规范 + 你的 `style-me.yaml` 给「原文→改为→依据」 |
| 初稿完成 | `p-audit` | 全稿体检报告（P0 必看） |
| 改完一节 | `p-audit --section intro` | 只审这节；编号稳定、带复核表 |
| 投稿前 | `p-bundle` + 最后一遍 `p-audit` | 确认载入版本、合规缺件清零 |

## 常见问题

- **`spec: none` 能审计吗？** 能。只用 `rules/ledger.yaml` + `rules/packs/*`，报告头会明确写“未使用语料规范”。这是语料不够 8 篇时的正常路径。
- **为什么不要 PDF？** 版权与大文件；语料只存 DOI + quote 锚 + 摘要级证据。付费墙内标 `◐ / ✗`，不编。
- **中文版怎么办？** 只在交稿轮 / 你要看时同步；中文版顶部记 `src_sha256`，落后就标“待同步”。
- **规则能改吗？** 能。规则台账每条带 `source / evidence / strength / since`；要关某条写在项目 `paper.yaml` 的 `rules_off`（报告会回显“已关闭”），或在 `rules/ledger.yaml` 把 `default_on` 改 `false`。
- **能加一个期刊/会议吗？** 复制 `rules/packs/venue-CG-2026.yaml` 改成你的 `venue-<name>.yaml`，再在 `paper.yaml` 指向它。
- **怎么验收隔离？** `python tools/check_isolation.py --project my-paper`：载入清单与报告均不得出现其它 project 的路径或 `XX-Fxx` 编号。
