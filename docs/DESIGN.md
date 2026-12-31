# 设计说明（DESIGN）

> 这份文档解释「为什么这么分层」，以及**刻意没做的事**。想改规则/加入口前先读它。

## 1 目标与边界

- 目标：让写作者在投稿前得到一份**可复核**的稿件体检（发现 → 证据 → 规则 → 最小改动），并在积累 8+ 篇同档范文后得到**统计出来的分节规范**（不是单篇总结）。
- 不做：不改稿、不编数据/文献、不判创新性、不替你决定投哪、不做跨稿的结论比较。
- 默认**单人使用**：没有确认留痕、权限、审批；所有 gate 由作者一句话完成。

## 2 数据流

```
                 ┌── rules/ledger.yaml（通用，65 条）+ conflicts
paper.yaml ──────┼── rules/packs/{venue,domain}.yaml
（唯一指针）      ├── corpus/<venue>/<domain>/（_index, _tiers, 单篇 meta + extract）
                 ├── specs/<slug>@ver（冻结；或 none）
                 └── projects/<p>/{work, reports}
                          │
        p-bundle ── 打印载入清单（路径 + sha）→ 可验证
        p-audit  ── bundle → audit_basic → 12 维 + 规则 → 发现 → reports/
        p-advise ── style-me → spec → 分节建议
        p-extract ── meta + extract-12d → render md → _index
        p-tally  ──_tiers.md + k/N → spec 草稿（n≥8）
```

## 3 隔离模型：隔离「论断」，共享「规则与语料」

- 污染真实来源只有四类：项目结论串台、范文主张串台、规范版本串台、发现编号串台。
- 对策：**目录边界 + `paper.yaml` 指针 + 载入清单指纹（bundle）**，不用缓存/环境变量。
- 段落规则：
  - `p-audit`/`p-advise` 只读当前 project；`p-extract`/`p-tally` 只写 corpus/specs。
  - `rules/` 只收跨论文通用条文；某篇稿的结论永不进 `rules/`。
  - 发现编号 `<CODE>-Fnn` 项目内递增不复用；报告不得出现别的 project 的编号或路径（`check_isolation.py`）。
- **不做的取舍**：不按 project 装一份 skill 副本（改一条要改 N 处，版本必漂）；不 git worktree 隔离（会把共享台账也分裂）。

## 4 规则分层与字段

- `level`：`venue`（期刊/会议官方）> `domain`（领域判据）> `ledger`（通用写作）。
- 每条：`id / group / text / strength(hard|soft) / since / level / source / evidence / conflict_group / check / default_on`。
- `since` 只作年代提示：命中「since 晚于范本年份」的规则**不扣范本的账**，但也不能拿旧范本给自己开脱。
- **严重度写死两行**：必 P0 = 合规缺件 / claim-evidence 断裂 / 数字自相矛盾 / 表内算术不符；其余 `hard→P1`、`soft→P2`。不引入第二套判定层。
- 冲突：`conflicts` 列组；`venue` 规则优先（例：C&G 的 `E9` 压 `Z-S.8`）；同级冲突→「待裁决」进报告/spec 分歧项（例：表题在上还是图题在下）。

## 5 范文层级（tier）：不靠期刊分区

- 衡量的是「这篇对**当前语料库**的示范角色」：同为一区，可能是 T1 标杆也可能是 T2 同刊骨架；同一篇换个语料库层级会变。
- T1 标杆｜T2 同刊/同题｜T3 近两年 → **进频次**；T4 工具书｜T5 反面 → **不进**。
- 存在单篇 `meta.yaml`（真相）与 `_index.yaml`（索引）；`_tiers.md` 是 `tally.py` 生成的视图，不搬目录（一篇常跨多 tier）。
- 频次三行：总 `k/N`、T1 组、T2+T3 组；`k/N ≥ 60%` 共性，`30–60%` 变体，T1≥2/3 且总<60% 标「标杆倾向」。

## 6 规范与冻结

- `n ≥ 8` 才生成 spec；不够就 `spec: none`，只用 ledger + packs 审计（报告必须写明「未使用语料规范」）。
- `paper.yaml` 的 `spec: <slug>@ver` 是冻结点；写稿期不动；升版显式改那一行 + changelog。
- `specs/` 是构建产物：不手改、旧版本保留（回滚 = 改回版本号）。
- 刻意**没做**：spec 防膨胀（只增不减）约束——写完一篇会开新环境，规范生命周期短。

## 7 语料与证据

- 抽取是「双读」：`extract-12d.yaml` 为唯一真相（机器读）；`extract-12d.md` 由 `render_extract.py` 生成（人读，中文），不手改。
- 去内容化：extract 只存「怎么写」；「它主张什么」放 `meta.yaml.claims`（只供引用，不进入 sim/建议）。
- 证据锚：`loc.quote`（5–12 词连续原句）+ `sec`；结构类观察（如「无 Limitations 节」）用 `loc.note` 作结构锚；无锚不入频次。
- 采样框 `_sampling-frame.yaml`：配额 3+3+2+2、收/排标准——没有采样框，语料库会退化成「我喜欢的论文集」。
- PDF 不入库（版权 + 体积）；付费墙内的条目 grade 标 `◐/✗`，不编。

## 8 单人化：刻意没做的

- 没做确认留痕 / `confirmed_by` / 撤回状态（单人事后自己看）。
- 没做版本锁文件（报告页脚一行版本号即可）。
- 没做 git 强制（目录可用即可）。
- 没做 `min_n` 以下的统计告警（直接 `n<8` 不出 spec）。
- 没做自动改稿（`p-advise` 只给「原文 → 改为 → 依据」）。

## 9 入口与子会话

- 6 个入口全部 `p-` 前缀（`p-init / p-bundle / p-audit / p-advise / p-extract / p-tally`），显式调用，不抢自然语言触发词。
- 子会话：`work/queue.yaml` 记录任务；主会话派发（并发 ≤3）、收结果、校验（schema + 抽 1 条 quote）、写回；子会话不能向用户提问，缺信息返回 `blocked + 问题清单`。适合批量抽取/分节审计，不适合跨节一致性/生成 spec。

## 10 路线图（尚未做）

- [ ] `check_quotes.py`：校验 extract 的 quote 是否在本地 tex/PDF 文本里（含归一化）
- [ ] `p-audit --diff`：只审上次以来改动的段落
- [ ] 多人协作：确认留痕、权限、撤回
- [ ] 更多 venue/domain pack（CVPR 会议体例）
- [ ] 样本量稳定性：`min_n` 分级、`stability` 字段、spec 防膨胀
