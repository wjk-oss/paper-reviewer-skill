# paper-reviewer

**中文** ｜ [English](./README.en.md)

> 一个给学术论文做**结构化体检**的本地 skill + 小工具：把「读起来不对味」变成**带行号、带规则 ID、可复核**的发现清单；并从一批范文里统计出**可复用的写作规范**。

写给「自己写论文、自己审自己」的研究者。当前验证场景：**Computers & Geosciences（Elsevier 期刊）· 数字岩心 / 岩石图像超分辨率**；框架本身与领域无关，换 `venue` / `domain` 规则包即可迁移（另有 CVPR 类会议规则位预留）。

---

## 它解决的三件事

1. **体检**：用 12 维框架 + 规则台账，逐条给出「发现 → 证据（行号 / 数字 / 原句）→ 规则 → 最小改动」；每条都能被作者 30 秒复核。
2. **提炼规范**：把范文拆成 12 维条目（带原句锚点与层级），按 `k/N` 频次生成分节行文规范；**不是总结单篇，而是统计共性**。
3. **项目隔离**：一篇稿一个 `paper.yaml` 指针，规则/语料共享、论断/证据隔离——写 B 稿时读不到 A 稿的结论与编号。

不做什么：不改你的稿子、不替你编数据、不判创新性、不替你决定投哪。

---

## 核心特性

| 特性 | 说明 |
|---|---|
| **12 维框架** | 标题 / 摘要 / 引言段落 / 缺口矛盾 / 贡献 / 相关工作 / 方法 / 实验 / 图表 / 语言结论 / 亮点技法 / 避坑 |
| **规则台账 104 条** | 通用 65（zlab writing-guide + cs-paper-writing + hzwer + figure-guide）· C&G 2026 规则包 8 · 数字岩心领域包 30 · AGU 1；带 `strength / since / level / evidence / conflict_group` |
| **项目隔离** | `projects/<p>/paper.yaml` 一个指针决定「能看到什么」；`tools/bundle.py` 打印载入清单（路径 + sha），可验证不靠信任 |
| **范文语料库** | `corpus/<venue>/<domain>/`：`_sampling-frame.yaml` 采样框（配额 3+3+2+2；优先读本语料目录，无则回退共享 `corpus/_sampling-frame.yaml`）+ `_index.yaml` + 单篇 `meta.yaml / extract-12d.yaml / extract-12d.md`。当前两档：`CG/digital-rock-sr`（10 篇，已抽 1）与 `ELSEVIER/digital-rock-ct`（3 篇，已抽 3） |
| **T1–T5 层级** | T1 标杆 / T2 同刊 / T3 近两年（**进频次**）；T4 工具书 / T5 反面（**不进**）；频次给「总 + T1 组 + T2T3 组」三行，并区分「共性手法 / 标杆倾向 / 可选变体 / 留档」四档，外加独立的「避坑」带（`pattern_key` 以 `pitfall.` 开头的一律进此带，不按阈值分带） |
| **规范冻结** | `paper.yaml` 的 `spec: <slug>@v1.0` 是冻结点；`n ≥ 8` 才生成 spec；升版必须显式改 + changelog |
| **证据锚点** | 每条抽取必须带 5–12 词连续原句 `loc.quote`（结构类可用 `loc.note`）；无锚不入频次。`tools/check_quotes.py` 拿原文（PDF 文本层 / Zotero 全文缓存）逐条回核 quote，防「引文被改写」 |
| **去内容化** | 抽取里只存「怎么写」；「它主张什么」放 `meta.yaml.claims`——防把范本结论当成你的主张 |
| **子会话队列** | `work/queue.yaml`；主会话做调度，批量抽取 / 分节审计可派子会话，用户只跟主会话说话 |
| **单人轻量** | 6 个 `p-` 入口、零数据库、PDF 不入库；`spec: none` 时也能审计（只用 ledger + packs） |
| **可自测** | `tools/selftest.py`：用 10 篇合成 fixture 验 `n≥8` 的 spec 分支（分带 / 分母纪律 / 无锚丢弃 / 避坑带），22 项断言，不写仓库任何文件 |

---

## 安装

依赖：**Python 3.9+**，以及 `pyyaml`（`pip install pyyaml`）。其余零依赖。

```bash
git clone https://github.com/wjk-oss/paper-reviewer-skill.git paper-reviewer
cd paper-reviewer
pip install pyyaml
python tools/selftest.py     # 可选：自测 spec 分支，应 20/20 PASS
```

作为 WorkBuddy / Agent Skill 使用：把整个目录放到 `~/.workbuddy/skills/paper-reviewer/`（或项目级 `.workbuddy/skills/`），入口是 `p-` 前缀的 6 个命令（见 `SKILL.md`）。也可以完全手动：`SKILL.md` 是给模型看的流程，`tools/` 是可直接跑的脚本。

> 5 分钟上手见 [`QUICKSTART.md`](./QUICKSTART.md)（[English](./QUICKSTART.en.md)）。设计取舍见 [`docs/DESIGN.md`](./docs/DESIGN.md)，发布信息见 [`docs/PUBLISH.md`](./docs/PUBLISH.md)。

---

## 6 个入口（`p-` 前缀）

| 入口 | 作用 | 写哪 |
|---|---|---|
| `p-init` | 新建 project（`paper.yaml` + work 四件套）；`--adopt <src>` 直接指向现有稿件，不复制 | `projects/<p>/` |
| `p-bundle` | 打印本次载入清单（路径 + 版本 + sha）；隔离验收 | 只读 |
| `p-audit` | 体检当前稿：12 维 + 规则 + claim-evidence 对账 + 表内算术 → 发现清单 | `reports/`、`work/state.md` |
| `p-advise` | 按冻结规范 + `style-me.yaml` 给分节建议（原文→改为→依据） | `reports/` |
| `p-extract` | 范文入库：判层 → 12 维抽取（quote 锚）→ `check_quotes` 回核 → 渲染 md → 更新索引 | `corpus/` |
| `p-tally` | 重算 `_tiers.md`、`k/N`（总 / T1 组 / T2T3 组），打印冲突组；`pitfall.*` 单列避坑带；`n≥8` 才草拟 spec | `specs/`（草稿） |

脚本：`tools/bundle.py`、`tools/audit_basic.py`、`tools/tally.py`、`tools/render_extract.py`、`tools/check_quotes.py`、`tools/check_isolation.py`、`tools/selftest.py`。

---

## 目录结构

```
paper-reviewer/
├── SKILL.md                      # 路由 + 6 个 p- 入口的流程定义
├── README.md · README.en.md · QUICKSTART.md · QUICKSTART.en.md · LICENSE
├── docs/DESIGN.md                # 设计取舍（隔离 / 层级 / 冻结 / 冲突）
├── docs/PUBLISH.md               # 发布信息（仓库 description / topics / 步骤）
├── rules/
│   ├── ledger.yaml               # 通用规则台账 65 条 + conflicts
│   └── packs/
│       ├── venue-CG-2026.yaml    # C&G 期刊规则包
│       ├── venue-AGU-2026.yaml   # AGU (WRR/GRL/JGR) 规则包
│       └── domain-digital-rock.yaml
├── corpus/
│   ├── _sampling-frame.yaml              # 共享采样框（也可是每库一份）
│   ├── CG/digital-rock-sr/               # 语料一：C&G · 数字岩心超分（10 篇，已抽 1）
│   │   ├── _index.yaml · _tiers.md       # _tiers.md 由 tally.py 生成
│   │   └── zhao2022/{meta.yaml, extract-12d.yaml, extract-12d.md}
│   └── ELSEVIER/digital-rock-ct/         # 语料二：Elsevier 系 · 岩心 CT 分割/重建（3 篇，已抽 3）
│       ├── _sampling-frame.yaml · _index.yaml · _tiers.md
│       └── {zhao2025, zhao2026, fan2026}/{meta.yaml, extract-12d.yaml, extract-12d.md}
├── specs/                        # 构建产物（tally.py 生成；不手改）
├── templates/                    # paper.yaml / extract-12d / report
├── tools/                        # bundle · audit_basic · tally · render_extract · check_quotes · check_isolation · selftest
└── projects/
    ├── _example/                 # 最小示例（入库）
    └── <your-paper>/             # 你的稿子（默认 .gitignore）
```

---

## 设计要点（为什么这样分层）

- **裁决阶梯**：`期刊/会议官方 > venue pack > domain pack > 通用 ledger > 风格偏好`；同级冲突标「待裁决」写进 spec 的「分歧项」与报告（例：表题在图上方还是下方）。
- **隔离**：隔离的是「论断」，共享的是「规则与语料」；`paper.yaml` + 目录边界 + `bundle` 指纹。**不做缓存切换**。
- **规范有年代**：每条规则带 `since`；1 篇范本只能说「它这么写」，10 篇同层级统计到 `k/N ≥ 60%` 才能叫「共性手法」；T1 组 ≥2/3 但总频次 <60% 的标「标杆倾向」，只当加分项。
- **层级不靠期刊分区**：T1–T5 衡量的是「对当前语料的示范角色」，不是期刊影响因子；所以 tier 存在语料库的 `meta.yaml`，不放在 Zotero。
- **不写回稿件**：所有产出只写 `reports/`，改稿由作者贴；`style-me.yaml` 是个人口味层，优先于通用规范。

---

## 当前状态与已知限制

- 验证样本：1 篇 C&G 期刊稿（`projects/manuscript-A/`，本地不入库）与 4 篇范文抽取（`CG/digital-rock-sr` 的 Zhao 2022，公开页级证据，付费墙内标 `✗/◐`；`ELSEVIER/digital-rock-ct` 的 zhao2025 / zhao2026 / fan2026，Zotero 全文缓存，90 条 quote 全部 `check_quotes` 逐字命中）。
- 两档语料都还不到 8 篇（`CG` n=1、`ELSEVIER` n=3）→ **`spec` 尚未生成**；示例项目 `spec: none`（只用 ledger + packs 审计），这是设计内路径，不是 bug。
- 用 `ELSEVIER` 那档实测过 `tally --min-n 3`（临时目录，不入库）：53 个 `pattern_key` → 24 条进共性、4 条进避坑带（`abstract-no-numbers` 3/3、`typo-or-grammar-slip` 2/3、`claim-superiority-unquantified` 1/3、`copy-paste-residue` 1/3），分带与三行频次都按预期。
- **`n≥8` 的 spec 分支仍只用合成 fixture 验过**（`tools/selftest.py`，22/22 PASS）：分带、T1/T2T3 三行频次、T4 不进分母、无锚条目丢弃、同级冲突进分歧项、pitfall 只进避坑带——但**真实语料上还没跑到 n≥8**。
- 规则包基于 2026-12-31 的公开检索与整理；投稿前请以期刊官网当天版本为准（C&G 的 scope / 代码政策文字很新）。
- 默认单人使用：没有确认留痕、没有多用户权限；如需团队协作请自行加 gate。

## 致谢 / 许可

- 规则来源：**zlab writing-guide / figure-guide**（Zhuang Liu 组，无 LICENSE，仅存编号 + 自写摘要 + 链接）、**cs-paper-writing**、**hzwer/WritingAIPaper**（MIT）。
- 本仓库代码与文档：MIT，见 [`LICENSE`](./LICENSE)。
