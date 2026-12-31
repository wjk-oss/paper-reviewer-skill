# specs/ —— 语料规范（构建产物）

- 这里放 `tools/tally.py` 由语料生成的规范（`<corpus-slug>-v1.0.md`），**禁止手改**；要改就改 corpus 或 ledger，然后重跑。
- 生成条件：已抽论文 `n ≥ min_n`（默认 8）；不够时只看 `corpus/.../_tiers.md`，`paper.yaml` 保持 `spec: none`。
- 通过阈值：`k/N ≥ 60%` 进“共性手法”；`30–60%` 进“可选变体”；`< 30%` 存疑留档；**T1 组 ≥2/3 而总 <60%** 标“标杆倾向”。
- 冻结：`paper.yaml` 的 `spec: <slug>@v1.0` 是冻结点；升版要改这一行并写 changelog（`p-freeze` 或手改）。
- 历史版本：保留所有版本文件，不覆盖（回滚 = 把 `paper.yaml` 改回旧版本号）。
