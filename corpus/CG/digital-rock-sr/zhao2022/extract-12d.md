# 12 维抽取：zhao2022

> 本文件由 `tools/render_extract.py` 从 `extract-12d.yaml` 自动生成，**请勿手改**；改 yaml 后重跑。
> 论文：Enhancing resolution of micro-CT images of reservoir rocks using super resolution ｜ Computers & Geosciences 2023 ｜ tier：T2
> 证据范围：abstract / highlights / visible intro / section headings / conclusions / github README
> 抽取时间：2026-12-31 ｜ 抽取器：paper-reviewer ｜ 条目数：27

## 1. 标题（1）

| ID | 技法 | 证据原句 / 位置 | 为什么有效 | 等级 | 何时别用 |
|---|---|---|---|---|---|
| Z-01 | 标题：动名词开头，手段+对象+任务三段式；11 词，无冒号、无 novel、无自造缩写 | *Enhancing resolution of micro-CT images of reservoir rocks using super resolution*（title） | 每个词都是检索词（micro-CT / reservoir rocks / resolution / super resolution），没有修饰词 | ✓ | 贡献是评价或协议而不是增强时，别硬套动名词，改陈述句 |

## 2. 摘要（3）

| ID | 技法 | 证据原句 / 位置 | 为什么有效 | 等级 | 何时别用 |
|---|---|---|---|---|---|
| Z-02 | 摘要五拍：硬件边界 → 判据错位 → 数据错位 → 处方(1)(2) → 结果；前 6 句不出现 we | *Current hardware configuration of micro-CT detectors puts a lower limit on voxel size*（abstract） | 读者还不知道方法名时，已被说服问题真存在；第 7 句才亮 we | ✓ | 卖点是模型结构时别照搬——五拍里没给结构留位置 |
| Z-03 | 摘要把贡献编码成 (1)…(2)…，与引言、Highlights 共用同一套编号 | *We overcome these two limitations, by (1)*（abstract） | 摘要 (1)(2) ↔ 引言 First/Second ↔ Highlights #2/#3 是同一对贡献，读者可以数 | ✓ | 贡献超过 3 条时硬编号会失真 |
| Z-04 | （年代校准）2023 年 C&G 摘要可以 0 数字、0 指标名、均句 32.2 词；2026 不行 | *We show that combination of these two techniques produced images with better sharpness and contrast*（abstract） | 证明 C1 / 短句规则有年代：不能拿旧金标准给现行稿开脱 | ✓ | 别拿它替自己的摘要缺数字辩护 |

## 3. 引言段落功能（6）

| ID | 技法 | 证据原句 / 位置 | 为什么有效 | 等级 | 何时别用 |
|---|---|---|---|---|---|
| Z-05 | 引言第 1 段给「能力—硬件边界—后果」三连，边界值带引用 | *more than 5 average sized grains in each dimension*（intro） | 第 1 段就给出 1 μm 与 >5 颗粒径两个可核数，立刻不是泛泛而谈 | ✓ | 你的领域没有硬边界数值时，换成可核的事实/规模数 |
| Z-06 | 缺口句用 not X alone but Y 对举：不是方法不行，是判据用错了 | *image quality is not determined by voxel size alone but by the degree to which a feature such as pore throat is resolved*（intro） | 审稿人能立刻验证这句话；比「现有方法不足」这种空话有力 | ✓ | 缺口是纯事实缺失（例如没有配对数据）时，对举会显得硬凹 |
| Z-07 | 让步—坚守：先承认代价（配准难），再坚持该路线 | *Despite the challenges associated with using image pairs such as registration, they should still be preferred for super-resolution purpose.*（intro） | 不等审稿人问，自己先把第一个疑问答了 | ✓ | 代价确实大于收益时别硬撑 |
| Z-08 | 把不在卖点里的东西当场摘出去：The focus is not X. Instead, … | *The focus of the paper is not the specific model architecture. Instead, we propose two changes to the methodology of building the training dataset.*（intro） | 提前封死「你这不就是个 SRGAN」的攻击面；正面回应 C&G 的 routine adaptation 质疑 | ✓ | 你的架构确实是核心贡献时不要用 |
| Z-09 | 引言末尾 4 句路线图，不出现公式；Then=Comparison、Finally=Application，与章节顺序严格一致 | *The paper begins by introducing the SRGAN architecture. Next,*（intro） | 期刊读者要地图；顺序一致可当自查清单 | ✓ | 短稿（<6 页）可省；否则段落冗余 |
| Z-10 | 文献综述放引言，按「四波」组织，每波一句优点 + 一句代价，末句落在别人做不到的事 | *Most of these researchers have focused on 2D photos*（intro） | 四波逐层收束到自己的缺口，自然导出方法；全文可不设 Related Work 节 | ✓ | 期刊要求独立 Related Work 时不能硬搬 |

## 4. 缺口 / 矛盾类型（1）

| ID | 技法 | 证据原句 / 位置 | 为什么有效 | 等级 | 何时别用 |
|---|---|---|---|---|---|
| Z-11 | 双缺口并置，编号与双处方一一对应（缺口数 = 处方数 = Highlights 数） | *We overcome these two limitations, by (1)*（abstract） | 这种「可数性」让审稿人一眼看出贡献结构 | ✓ | 只有 1 条缺口时别凑编号 |

## 5. 贡献列表（1）

| ID | 技法 | 证据原句 / 位置 | 为什么有效 | 等级 | 何时别用 |
|---|---|---|---|---|---|
| Z-12 | 不设编号贡献列表，用段落式 two things 声明；每条写成可证伪断言（perform better than / instead of），紧跟一句选型理由 | *In this paper, we attempt to demonstrate two things. First,*（intro） | 不是「我们提出了 X」而是「A 比 B 好」/「应该用 A 而不是 B」；审稿人能检验 | ✓ | 期刊明确要求贡献清单时，改用编号列表 |

## 6. 相关工作（1）

| ID | 技法 | 证据原句 / 位置 | 为什么有效 | 等级 | 何时别用 |
|---|---|---|---|---|---|
| Z-13 | （结构选项）完全不设 Related Work 章节，综述在引言里以 4 波完成 | 〔headings/结构锚〕章节列表：Introduction→SRGAN→Proposed methodology→Comparison→Application→Conclusions（无 Related Work 节） | C&G 2022 可接受；省下约 400 词给 Results | ✓ | 多数期刊仍期待 §2；换刊前先确认惯例 |

## 7. 方法叙事（3）

| ID | 技法 | 证据原句 / 位置 | 为什么有效 | 等级 | 何时别用 |
|---|---|---|---|---|---|
| Z-14 | 方法节第一句自报「这一节提的是什么」 | *In this section, we propose new method to build training dataset for rock micro-CT super resolution.*（method） | 读者立刻知道本节边界；句式与本稿一致（可保留） | ✓ | 别照抄原句的语法瑕疵 |
| Z-15 | 把对照实验命名为「方法学比较」并在首句写明检验 (1)(2) 两个假设 | *In this section, we investigate (1) the impact of the choice of the rule used to group*（comparison） | 审稿人看到的是在检验假设，而不是在评价跑分 | ✓ | 纯 benchmarking 论文不适用 |
| Z-16 | 一句「为什么用它」：We chose X because it is relatively well studied and easy to implement. | *We chose SRGAN as the model architecture because it is relatively well studied and easy to implement.*（intro） | 把「为什么用现成模型」在贡献处就答了 | ✓ | 自研架构是核心贡献时不适用 |

## 8. 实验（3）

| ID | 技法 | 证据原句 / 位置 | 为什么有效 | 等级 | 何时别用 |
|---|---|---|---|---|---|
| Z-17 | 2×2 因子对照：分组规则（voxel size vs N 值）× 数据（真实配准 vs 合成 SLR） | *real micro-CT images versus down-sampled synthetic images*（comparison） | 两个因子各自对应引言的一条缺口；规则包 S7 的现成模板 | ✓ | 贡献不是数据构造时不必做 |
| Z-18 | 三档阶梯 + 真实应用：单分散球堆 → 多分散球堆 → 储层砂岩 → 真实样品（无 GT） | 〔application/结构锚〕比较/应用节含 球堆→砂岩→真实样品 的阶梯（可见文本未逐句核） | 先人造后天然，球堆有解析对照可用来验证 | ◐ | 没有解析对照时，阶梯要另设计 |
| Z-19 | 无 GT 时先明说：apply … where we don't have ground truth high-resolution images. | *Here we apply our proposed methodology to real super resolution cases where we don't have ground truth high-resolution images.*（application） | 把证据等级自陈在句首，读者不会误以为你在宣称与真值一致 | ✓ | 有 GT 的对照实验不适用 |

## 9. 图表（1）

| ID | 技法 | 证据原句 / 位置 | 为什么有效 | 等级 | 何时别用 |
|---|---|---|---|---|---|
| Z-20 | （未核）图数、表数、图注风格、是否 booktabs 都在付费墙内，不下结论 | 〔figures/tables/结构锚〕付费墙内，未见图表；不下结论 | 只确认 Fig. 1 是 SRGAN 架构图 | ✗ | — |

## 10. 语言 / 结论（2）

| ID | 技法 | 证据原句 / 位置 | 为什么有效 | 等级 | 何时别用 |
|---|---|---|---|---|---|
| Z-21 | 用引号把被质疑的做法钉在纸上：'learning' the down-sampling algorithm | *this may result in 'learning' the down-sampling algorithm rather than how to enhance the relevant features in the microstructure.*（intro） | 反讽式引号一句话把批评说准，不骂人 | ✓ | 非正式期刊慎用反讽；引号只给一个词 |
| Z-22 | 结论写成「建议」而不是「总结」：We recommend two improvements… First… Second… | *We recommend two improvements to train Generative Adversarial Network for super resolution.*（conclusions） | Conclusion 变成给别人怎么做的清单，超越摘要（Z-S.10 正例） | ✓ | 有强 implications 讨论时仍需讨论，不要只写清单 |

## 11. 亮点技法（2）

| ID | 技法 | 证据原句 / 位置 | 为什么有效 | 等级 | 何时别用 |
|---|---|---|---|---|---|
| Z-23 | 把「评价单位」当贡献：N = 主孔喉尺寸/体素尺寸，一个可算的数，改变哪些图该一起训 | *the dominant pore throat size-to-voxel size ratio as the definition for image quality*（method） | 不是发明新指标，而是把领域里模糊的「质量」换成可算的量——改判据比提指标更被喜欢 | ✓ | 新单位不能被算出来、或不能改变决策时，不成立 |
| Z-24 | Highlights 每条都是对比句或事实句（A is used instead of B），没有一条是「我们提出了」 | *Registered real low- and high-resolution micro-CT images are used instead of synthetically down-sampled images.*（highlights） | 把「替换了什么」写在最前面，审稿人一眼看到 delta | ✓ | Highlights 有字数上限（≤85 字符）时优先给硬结果 |

## 12. 避坑（3）

| ID | 技法 | 证据原句 / 位置 | 为什么有效 | 等级 | 何时别用 |
|---|---|---|---|---|---|
| Z-25 | （别照抄）可见文本里没有任何定量指标名与数值，评价词是 better sharpness and contrast | *better sharpness and contrast*（abstract/conclusions） | 2023 可接受；2026 会被 V1/V2/C1 卡死 → 现稿要走的是补数字表，而不是学它只说视觉 | ◐ | — |
| Z-26 | （别照抄）全文无 Limitations 段，也没提分割不确定度与 2D/3D 局限 | 〔headings/结构锚〕章节列表无 Limitations 节 | C4 / I4 是 2026 年现行标准，别拿历史范本当借口 | ✓ | — |
| Z-27 | （别照抄）金标准自己也有硬伤：methodlogy 拼写错、registration … pairs are 主谓不一致 | *Application of proposed methodlogy*（headings） | 范本 ≠ 无错；Z-L.3（零拼写错）永远该守 | ✓ | — |
