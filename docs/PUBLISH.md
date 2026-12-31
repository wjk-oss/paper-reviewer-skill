# 发布信息（GitHub 仓库元数据）

> 给「把这个仓库开源发布」用的一页纸：Description 文案、Topics、发布前检查、git 命令。
> 日期：2026-12-31 ｜ 仓库名：`paper-reviewer-skill`（本地目录仍叫 `paper-reviewer`，不影响使用）
>
> **状态**：已发布 → https://github.com/wjk-oss/paper-reviewer-skill （`main` 分支；远端初始 README 提交 `da621a0` 保留为父提交，内容提交 `a6d4442`）
>
> **注意**：远端仓库是 **SHA-256 对象格式**（GitHub 建库时的新选项，本机 `git 2.55` 支持）。老版本 git（< 2.29）clone/fetch 会报 `mismatched algorithms: client sha1; server sha256`——换新 git 或在 GitHub 上重建为 SHA-1 仓库。

---

## 1 仓库 Description（About 那一栏，英语为主）

**推荐（英文，1 句，~170 字符）：**

> Structured manuscript audit + writing-spec miner for model papers. Turns "reads off" into line-cited, rule-ID findings; mines recurring patterns from model papers into a frozen spec. Local, single-user, never edits your draft.

**短版（英文，适合窄侧栏）：**

> Audit a manuscript into line-cited, rule-ID findings; mine recurring writing patterns from model papers into a frozen spec.

**中文版（发中文社区/博客时用）：**

> 论文体检 + 范文规范挖掘：把「读起来不对味」变成带行号、带规则 ID、可复核的发现清单；从范文库按频次统计出分节行文规范。本地单人使用，不改原稿。

---

## 2 Topics（GitHub topics，小写连字符，最多 20 个）

```
academic-writing
paper-writing
manuscript-review
writing-assistant
peer-review
research-tools
llm-skill
workbuddy-skill
prompt-engineering
digital-rock
geoscience
computer-vision
python
cli
```

---

## 3 发布前检查清单（Checklist）

- [x] **LICENSE 署名**：把 `LICENSE` 里的 `paper-reviewer contributors` 换成你的名字或 GitHub handle。
- [x] **README 里的占位**：`git clone <your-repo-url>` 两处（README.md / README.en.md）替换为真实 URL（已替换为 `https://github.com/wjk-oss/paper-reviewer-skill.git`）。
- [x] **不入库的东西**：`git status` 确认 `projects/manuscript-A/`、`*.pdf`、`**/refs/`、`__pycache__/` 未被跟踪（`.gitignore` 已覆盖，但要眼过一遍）。
- [ ] **版权合规**：`rules/` 中来自 zlab writing-guide / figure-guide 的条目只保留「编号 + 自写摘要 + 链接」，没有整段复制原文（zlab 无 LICENSE）。
- [ ] **稿件隐私**：确认没有把本地绝对路径以外的个人/合作者信息带进规则或语料（`D:/work_spase/...` 在 `projects/` 里，已被 gitignore）。
- [x] **自测通过**：`python tools/selftest.py` → 20/20 PASS；`python tools/tally.py` 输出符合 README「当前状态」。

---

## 4 首次发布命令（Git Bash / PowerShell 均可）

```bash
cd D:/work_spase/git_tools_wjk/paper-reviewer

git init
git add .
git status                      # 看清单：projects/manuscript-A 不应出现

git commit -m "feat: paper-reviewer v0.1.0 — structured manuscript audit + writing-spec miner"
git branch -M main

git remote add origin https://github.com/wjk-oss/paper-reviewer-skill.git
git push -u origin main
```

推完后在 GitHub 仓库页右上角 **About** 里粘贴 §1 的 Description，点齿轮把 §2 的 topics 填进去。

> 推荐再打一个 tag：`git tag v0.1.0 && git push --tags`，之后改动走 `CHANGELOG`（本仓库还没有 `CHANGELOG.md`，首次发版前可补一个：`v0.1.0 — 规则台账 104 条 / 语料 1 篇 / spec 分支自测 / 隔离验收`）。
