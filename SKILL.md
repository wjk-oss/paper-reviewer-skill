---
name: paper-reviewer
description: >-
  学术论文体检、写作技法提取与规范生成（p- 入口工作流）。当用户要求：体检/审计论文稿、找出结构/证据/合规问题并给最小改动、
  从范文提取可复用写作技法、管理范文语料库及其层级、按冻结规范给分节建议、更新或冻结行文规范时使用。
  入口：p-init / p-extract / p-tally / p-audit / p-advise / p-bundle。默认中文规则与报告、英文论文；单篇论文项目隔离。
---

# paper-reviewer：p- 入口工作流

## 0 这是什么
一个「读稿 → 体检」和「读范文 → 提规范」的本地工作流。规则来自 `rules/`（通用规则台账 + venue/domain 规则包），
范文来自 `corpus/`（含 12 维抽取与层级），产物是 `projects/<p>/reports/` 下的中文体检报告与建议。**不自动改稿。**

## 1 常量与裁决阶梯（每次开工先确认）

- **根目录** = 本 `SKILL.md` 所在目录；工具在 `tools/`，全部相对根目录调用。
- **裁决阶梯（写死）**：`期刊/会议官方 > venue pack > domain pack > 通用 ledger > 风格偏好`
  同层冲突不硬压：在报告里标「分歧项（待裁决）」（见 `rules/ledger.yaml` → `conflicts`）。
- **只读/可写边界**：`src` 永远只读；`rules/`、`corpus/` 只由 `p-extract` / `p-tally` 写；`projects/<p>/reports|work/` 只写当前 project。
- **执行每个入口前先跑**：`python tools/bundle.py --project <p>`，把输出的「载入清单」原样放进报告 §0；
  清单出现 `LEAK`、或 `spec` 不匹配 → 停，先修 `paper.yaml`。
- **spec 冻结**：`paper.yaml` 的 `spec:` 是冻结点。`spec: none` = 还没有语料规范，只用 `ledger + packs`，报告头必须写明「**未使用语料规范**」。
- **`rules_off`**：项目关掉的规则（如 C&G 的 `Z-S.8`）不列为扣分项，但报告要回显「已关闭」。

## 2 入口（全部 `p-` 前缀，显式调用，不靠自然语言猜）

| 入口 | 读 | 写 | 一句话 |
|---|---|---|---|
| `p-init` | 模板 | `projects/<p>/` | 新建项目；`--adopt <src>` 直接指向现有稿件（不复制） |
| `p-bundle` | `paper.yaml` | 无 | 打印载入清单（路径/版本/sha）＝隔离验收 |
| `p-audit` | 当前 project + ledger + packs (+ spec) | `reports/`、`work/state.md`、`queue.yaml` | 体检：12 维 + 规则 → 发现清单 |
| `p-advise` | 当前 project + spec + `style-me` | `reports/` | 按冻结规范给分节建议（不改稿） |
| `p-extract` | PDF/公开页 + 模板 | `corpus/<id>/meta.yaml`、`extract-12d.yaml`、`.md`、`_index.yaml` | 范文入库：判层 + 12 维抽取 |
| `p-tally` | `corpus/` + spec 阈值 | `_tiers.md`、`specs/*.draft.md` | 重算频次 / 层级视图 / 冲突组 |

### p-init
1. 复制 `templates/paper.yaml` 到 `projects/<name>/paper.yaml`，填 `code`（发现编号前缀，如 `A`）、`venue`、`domain`、`corpus`、`src`（建议绝对路径或 `--adopt` 指向原稿，**不复制稿件**）。
2. 建 `work/{state.md,queue.yaml,style-me.yaml,待核事实.yaml}` 与 `reports/`。
3. 跑 `p-bundle` 验证清单；在 `state.md` 写「冻结：spec: none｜rules_lock」。

### p-audit（核心）
1. `python tools/bundle.py --project <p>` → 记下清单与 `spec`（none 要在 §0/报告头写明）。
2. `python tools/audit_basic.py <src>` → 量化底座（词数/摘要数字/图表/句长/引文/`\nocite{*}`/注释行/未定义 ref）。
3. 读 `rules/ledger.yaml` 的適用规则 + `rules/packs/venue-<venue>.yaml` + `rules/packs/domain-<domain>.yaml`；如 `spec` 非 none 则读对应 `specs/`。**不要**加载无关 pack。
4. 按 **12 维**扫描（见 §3），每条发现必须有：**编号 + 证据（行号/数值/引用）+ 规则 ID + 最小改动**。
   额外必做三件：**claim-evidence 对账**（摘要/引言/贡献里的每条承诺 → 正文是否兑现：方法/表/图）；**表内算术自检**（比例、合计、加粗是否自洽）；**跨节强度一致性**（abstract / intro / results / conclusion 同一 claim 的强度是否一样）。
5. 严重度（写死的两行）：**必 P0** = 合规缺件 / claim-evidence 断裂 / 数字自相矛盾 / 表内算术不符；其余 `hard→P1`、`soft→P2`。
6. 输出 `projects/<p>/reports/YYYY-MM-DD_audit_vN.md`，严格用 `templates/report.template.md`：
   §0 载入清单 → §1 五句话结论 → §2 P0/P1/P2 表（P0 全报，P1 ≤10 条，P2 只计数）→ §3 12 维覆盖 → §4 上轮复核 → §5 待核事实 → 页脚 `versions.lock`。
7. **编号稳定**：`<CODE>-F01` 递增不复用；重跑先做 §4（上轮编号：已修 / 未修 / 仍存）。
8. 更新 `work/state.md`；`待核事实.yaml` 只报 `status: open` 的，回答过的改 `done` 并填 `answer`。
9. 需要拆子任务时更新 `work/queue.yaml`（见 §7）。

### p-advise
1. `style-me.yaml` 优先于 spec（先看作者口味/禁区），再看 `spec`（若 none：说明「只能用 ledger 通用规则给建议」）。
2. 只给「**原文句 → 改为 → 依据规则 ID**」形式的最小改动块；不写回 `src`。
3. 一次只做一节（`--section intro|abstract|method|...`），输出到 `reports/`。

### p-extract（范文入库）
1. 归档：在 `corpus/<corpus>/<id>/` 写 `meta.yaml`：id / title / authors / venue / year / doi / `tiers`（**判层给建议值，作者确认**）/ role / access / pdf: null（**PDF 不入库**）/ why / claims（它自己的主张，只放这里）。
2. 抽取：写 `extract-12d.yaml`（模板 `templates/extract-12d.template.yaml`）。每条要有：
   `id`（Z-xx）、`dim`(1–12)、`pattern_key`（跨篇归一化键，没有就 null）、`technique`、`loc: {sec, quote}`（**5–12 词连续原句，逐字**；结构类观察如「无 Limitations 节」可用 `loc.note` 作结构锚，quote 留空）、`grade`（✓/◐/✗）、`why`、`when_not`。**无锚（quote 与 note 都没有）的条目不入频次、不进规范**。
   **去内容化**：这里只存「怎么写」，不存「它主张什么」；「它主张什么」放 `meta.yaml.claims`。✗ 项不下结论。
3. 回核：`python tools/check_quotes.py corpus/<corpus>/<id> --text <原文纯文本>`（Zotero 的 `storage/<KEY>/.zotero-ft-cache` 可直接用）。
   **FAIL 必须改 quote 或降级，不得带病入库**；词数超 12 只告警。`tools/render_extract.py` 不会替你核。
4. 渲染：`python tools/render_extract.py corpus/<corpus>/<id>` → 生成 `extract-12d.md`（人读；**不手改 md**）。
5. 更新 `corpus/<corpus>/_index.yaml`（status: extracted；若含在 `_sampling-frame` 配额内）。
6. 不改 `spec`、不改 `paper.yaml`——规范只在 `p-tally` + 作者确认后才动。
7. 先试点 2 篇（金标准 + 1 篇同 tier）验模板，再批量；不要一次抽 8 篇。

### p-tally
1. `python tools/tally.py --corpus <corpus>`：重写 `_tiers.md`、显示层级分布、冲突组、已抽数 n。
2. `n < 8` → **不出 spec**（打印样本不足）；`paper.yaml` 保持 `spec: none`。
3. `n ≥ 8` → 生成 `specs/<slug>-v1.0.draft.md`（按 `pattern_key` 的 k/N；总 + T1 组 + T2T3 组三行；≥60% 共性 / 30–60% 变体 / T1≥2/3 且总<60% 标「标杆倾向」）。
   `pattern_key` 以 `pitfall.` 开头的**不按阈值分带**，一律进独立「避坑」带（是要被改掉的共性，不是规范）。
4. 作者 review 后：把 `specs/<slug>-v1.0.draft.md` 去掉 `.draft` 改名，再手改 `paper.yaml` 的 `spec: <slug>@v1.0`（并写 changelog：哪条从在哪篇看到 → k/N 变化）。**不自动升版**。

### p-bundle
`python tools/bundle.py --project <p>` → 原样贴进报告/回复。

## 3 12 维框架（audit / extract 共用）
`1 标题｜2 摘要｜3 引言段落功能｜4 缺口/矛盾类型｜5 贡献列表｜6 相关工作｜7 方法叙事｜8 实验｜9 图表｜10 语言/结论｜11 亮点技法｜12 避坑`
- 引言检查：hook 数字 / closest-work 对比 / insight 句 / 缺口 = 处方 = contribution 是否对齐；
- 摘要检查：四要素（对象、方法、验证、定量增益）+ 与前文数字一致；
- 实验检查：主结果表是否存在；消融是否覆盖每个贡献；数字能否追到评测；
- 图表检查：caption 是否写结论；表是否 booktabs/只加粗最优；图/表引用完整。

## 4 规则与字段
- `ledger`/pack 每条：`id / group / text / strength(hard|soft) / since / level / source / evidence / conflict_group / check / default_on`。
- `since` 只做年代提示：命中「since 晚于范本年份」的规则不扣范本的账，但**不许拿旧范本给自己开脱**；报告里规则标注写成 `〔C1 · since 2026〕`。
- 报告里每条发现引 `〔规则ID · since〕`；`rules_off` 的条目只回显、不扣分。

## 5 语料 / 层级 / 冻结
- tier：T1 标杆｜T2 同刊同题｜T3 近两年（**进频次**）；T4 工具书｜T5 反面（**不进频次**）。判层给建议值，作者拍板。
- 一档语料 = `corpus/<venue>/<domain>/`；`_sampling-frame.yaml` 记配额（3+3+2+2）与收/排标准；`_tiers.md` 是自动视图。
- `n ≥ 8` 才出 spec；spec 是构建产物不手改；写稿期冻结，升版要作者确认 + changelog。
- `corpus: private` = 该稿不接共享语料；`exclude_papers` 只屏蔽本项目；`rules_off` 关规则——三者都要在报告回显。

## 6 语言与报告
- 规则、报告、中文版：**中文**；论文正文与建议句：**英文**（附中文释义）。
- 中文版只在里程碑（交稿轮/作者要看）同步；同步前在中文版顶部记 `src_sha256`，未同步就标「待同步」。
- 命名：`YYYY-MM-DD_<entry>_vN.md`；旧报告不删（可标 superseded）。
- 不写「建议优化一下」这类不可执行的话：每条发现/建议都要能对应到一句原文或一个数字。

## 7 子会话调度（queue.yaml）
- 主会话 = 调度器：读 `paper.yaml`、`state.md`、`queue.yaml` → 派发 → 收结果 → 校验 → 写回 → 给用户 ≤5 行汇总。
- 子会话 = 工人：任务包只含「输入路径 + 输出路径 + 模板」；**不能向用户提问**，缺信息返回 `blocked + 问题清单`；只写自己的输出路径。
- 并发 ≤3；适合：批量抽取（篇篇独立）、分节审计、引文核查；**不适合**：逐条改稿、跨节一致性（引言承诺↔方法↔结果）、生成 spec。
- 每次子会话产出必须校验（schema + 抽 1 条 quote），再把 `queue.yaml` 对应项改 `done`。

## 8 不做什么（写死）
- 不自动改 `src`；不跨 project 读；不自动升 `spec`；不判创新性/科学贡献对错；不替你决定投哪；不替作者编数字/文献/实验。
- 不把范本主张当作用户主张；不整段复制受版权保护的范文原文（证据只引 ≤12 词短句 + locator）。
- 不在没有 `locator` 的情况下把条目纳入频次或规范。

## 9 文件地图
```
SKILL.md · README.md · README.en.md · QUICKSTART.md · QUICKSTART.en.md
rules/ledger.yaml · rules/packs/{venue-CG-2026, venue-AGU-2026, domain-digital-rock}.yaml
corpus/_sampling-frame.yaml · corpus/<venue>/<domain>/{_sampling-frame.yaml(可选,优先), _index.yaml,_tiers.md,<id>/...}
specs/ · templates/ · docs/{DESIGN,PUBLISH}.md
tools/{bundle,audit_basic,tally,render_extract,check_quotes,check_isolation,selftest}.py
projects/<p>/{paper.yaml, src(外部), work/{state.md,queue.yaml,style-me.yaml,待核事实.yaml}, reports/}
```
> `tools/selftest.py` 是工具自测（合成 fixture 跑 n≥8 的 spec 分支，20 项断言，不写仓库文件）；不参与语义审计。
