# 12 维抽取：zhao2025

> 本文件由 `tools/render_extract.py` 从 `extract-12d.yaml` 自动生成，**请勿手改**；改 yaml 后重跑。
> 论文：Unsupervised domain adaptation based fracture segmentation method for core CT images ｜ Expert Systems with Applications 2025 ｜ tier：T3
> 证据范围：Zotero 全文缓存（.zotero-ft-cache）：摘要 / 正文 / 图表题注 / 结论 / 后置声明；版式（booktabs、加粗）不可判
> 抽取时间：2026-12-31 ｜ 抽取器：paper-reviewer ｜ 条目数：33

## 1. 标题（1）

| ID | 技法 | 证据原句 / 位置 | 为什么有效 | 等级 | 何时别用 |
|---|---|---|---|---|---|
| Z25-01 | 标题：机制前置（Unsupervised domain adaptation based）+ 任务 + 对象；12 词，无 novel、无冒号 | *Unsupervised domain adaptation based fracture segmentation method for core CT images*（title） | 机制放句首，检索与审稿人第一眼就能对上「域适应 + 岩心 CT」；没有形容词堆叠 | ✓ | 机制不是你的卖点（只是通用骨干）时，别把机制顶到标题最前面 |

## 2. 摘要（3）

| ID | 技法 | 证据原句 / 位置 | 为什么有效 | 等级 | 何时别用 |
|---|---|---|---|---|---|
| Z25-02 | 摘要：三四句缺口后一句 To address these problems，再由这一句接出方法 | *To address these problems, we proposed a new UDA method*（abstract） | 缺口与处方之间有一句显式转折，审稿人不用自己拼『你说的这些问题对应哪个模块』 | ✓ | 只有一条缺口时不必套从句，直接给做法更省字 |
| Z25-03 | 摘要：Firstly… Secondly… 用序数词把两阶段与三模块编码 | *Firstly, our method adopts a style transfer mechanism*（abstract） | 模块多于两个时，序数词让读者能数清你在报几件事 | ✓ | 只有一个模块或模块间是并列而非先后时，用序数词反而暗示了不存在的流程 |
| Z25-04 | 避坑：摘要 9 句，零个指标数值、零个增益数字；末句只有 gets close to the state-of-the-art | *show that our approach gets close to the state-of-the-art*（abstract） | 2025 年仍能发表，但现行审稿预期摘要要有量化增益；照抄这条会被问『到底提升多少』 | ✓ | 你手上有 mIoU/F1/渗透率等数字时，一定要写进摘要最后一两段 |

## 3. 引言段落功能（2）

| ID | 技法 | 证据原句 / 位置 | 为什么有效 | 等级 | 何时别用 |
|---|---|---|---|---|---|
| Z25-05 | 引言首句：这项成像能看见什么 → 有哪些应用 → 带引用；不铺陈历史 | *Core CT images provide visual information of the internal structure of rocks*（intro） | 先给『对象是什么、能看什么』，第二句才落到裂缝的重要性，读者不会在没概念时被灌意义 | ✓ | 读者已熟悉该成像时（如本领域专刊），首句可省，直接给争点 |
| Z25-06 | 相关工作：先给三族解法清单（半监督 / GAN / 迁移），再逐族说『能做什么、但哪里不行』 | *The solutions mainly include semi-supervised learning, generative adversarial networks (GANs), transfer learning*（related work 2.1） | 先分类再批评，审稿人知道你不是漏读；每族的『but』正好对应后面的一块缺口 | ✓ | 当已有工作只有一两条同线时，硬凑三族会被看穿；改用逐篇对比更稳 |

## 4. 缺口 / 矛盾类型（1）

| ID | 技法 | 证据原句 / 位置 | 为什么有效 | 等级 | 何时别用 |
|---|---|---|---|---|---|
| Z25-07 | 缺口三条并列：标注贵 → 域间风格差异大 → 只靠对抗对齐难收敛；每条都落到一个模块 | *rely on adversarial learning to achieve feature alignment, making model convergence difficult*（abstract） | 缺口数与模块数一一对应，读者读完方法能回头核账 | ✓ | 列出的缺口后文没有对应处方时，多写的每条缺口都是自证缺陷 |

## 5. 贡献列表（3）

| ID | 技法 | 证据原句 / 位置 | 为什么有效 | 等级 | 何时别用 |
|---|---|---|---|---|---|
| Z25-08 | 贡献：一句引导（The main contributions … as follows）后接 1./2./3. 编号列表 | *The main contributions of this paper can be summarized as follows*（intro） | 引导句是列表的『招牌』，编辑与审稿人据此定位你的贡献段 | ✓ | 期刊明确不鼓励编号列表（部分会场/刊）时，改写成两段 prose |
| Z25-09 | 每条贡献写成『For the problem of X，提出 Y』：问题在上、方案在下 | *For the problem of large visual differences in images between domains*（intro） | 贡献自带对应缺口，读者不必猜这模块为什么存在 | ✓ | 当一条贡献同时解决多个问题时，按问题拆条会显得注水；改按机制写 |
| Z25-10 | 贡献最后一条固定是『与 SOTA 对比证明优越』——与同组 EAAI 2026 论文同一句模板 | *We compared our method with other state-of-the-art (SOTA) segmentation methods*（intro） | 把『评估』也算作贡献，暗示实验不是走过场；审稿人能看到你比了什么 | ✓ | 只是小幅改进时，这一条要写成『在 X 设定下对比』，别空喊 superiority |

## 6. 相关工作（1）

| ID | 技法 | 证据原句 / 位置 | 为什么有效 | 等级 | 何时别用 |
|---|---|---|---|---|---|
| Z25-11 | 结构：设独立 Related work 节，三个小节各对应一条缺口（2.1 数据稀缺 / 2.2 UDA / 2.3 协同学习） | 〔2. Related work/结构锚〕有独立 Related work 节；三小节与引言三条缺口一一对应，每小节末尾回落到「所以需要 X」 | 小节与缺口同构，相关工作就不是文献罗列而是论证的一部分 | ✓ | 相关工作很短（<2 段）或版面紧时，可并进引言（同组 EAAI 2026 就没设该节） |

## 7. 方法叙事（2）

| ID | 技法 | 证据原句 / 位置 | 为什么有效 | 等级 | 何时别用 |
|---|---|---|---|---|---|
| Z25-12 | 方法节首句自报『这一节讲什么』，下一句指到 Fig. 1 总览 | *we introduce our proposed method based on a collaborative learning framework*（method 3.1） | 读者一进方法节就知道读到的是框架级描述还是模块细节 | ✓ | 方法只有一个小模块时不必自报家门，直接给定义 |
| Z25-13 | 全流程用『两阶段』一句话交代（style transfer + 多源域适应），再展开各模块 | *It involves two stages: style transfer and multisource domain adaptation learning*（abstract） | 先给两级颗粒度，后面每节都能挂回这个骨架 | ✓ | 模块之间没有先后、是并联时，用『两阶段』会误导；改『三部分』并配图 |

## 8. 实验（8）

| ID | 技法 | 证据原句 / 位置 | 为什么有效 | 等级 | 何时别用 |
|---|---|---|---|---|---|
| Z25-14 | 实验节首句：目的 + 数据 + 对比对象，一句话把这一节的活说完 | *to evaluate the effectiveness of the proposed method, we used CT images*（experiment） | 实验章开头不先报目的，读者会以为你在续写方法 | ✓ | 实验节很短（只有一张表）时，这一句可并入表前一句 |
| Z25-15 | 数据集写成三件套：公开来源仓库 + 扫描仪 + 体素尺寸（逐样本给，而不是一句『公开数据』） | *obtained from an open source project on the Digital Rocks website*（experiment 4.1） | 三件套缺一，审稿人就无法判断你的图像能否复现；同组三篇都这么写 | ✓ | 数据是自采且不能公开时，改给『采集单位 + 协议 + 可申请方式』 |
| Z25-16 | 目标域用三个不同地质来源的岩心，先声明来源多样性再报指标 | *we used CT images of core samples from three different sources*（experiment） | 先立『跨岩性』的设定，读者才会把你的三套结果读成泛化证据而不是三次巧合 | ✓ | 只有一种岩性时别暗示多样性；老实写 single lithology 并列入局限 |
| Z25-17 | 消融按『单模块 / 两模块组合』的 2×2 配置逐数据集报（Tables 8–10） | *The ablation studies reveal the impact of each individual module*（experiment 4.3.5） | 2×2 配置能同时看到单模块收益与叠加收益，比只摘掉一块信息多一倍 | ✓ | 模块超过 3 个时 2^k 表会失控；改『留一消融』并在正文补一句叠加讨论 |
| Z25-18 | 超参敏感性单独成节（α/γ/λ 三条曲线），既给趋势也给定值 | *a parameter sensitivity analysis was conducted by varying the parameters*（experiment 4.3.3） | 把『参数是调出来的』摆到台面上，用一段换掉审稿人两条质疑 | ✓ | 参数是固定惯例（如 Adam 默认值）时不必单独成节，写到设置里即可 |
| Z25-19 | 算力对比：GFLOPs / 参数量(M) / 训练时长(h) 三列，并坦白自己不占优的那一列 | *a comparative analysis of model performance across three primary dimensions*（experiment 4.3.4） | 三列里有一列落后还照报，反而提高其余两列的可信度 | ✓ | 算力不是你的卖点且差距很大时，把它压成一句话，不必占一节 |
| Z25-20 | 物性验收：把分割结果送 Avizo 做单相渗流模拟，报绝对渗透率与流线图 | *we conducted flow simulation experiments and analyses*（experiment 4.3.6） | 图像指标好不等于物理量对；补一层渗流验收，把『好看』变成『能用』 | ✓ | 分割对象不是孔隙/裂缝（如矿物相分类）时，换该对象对应的物理量，别硬套渗透率 |
| Z25-32 | 体素尺寸随样本逐个写（Mancos 约 65 μm / Carbonate-rich 约 25 μm），并附样品体素规模 | *The image resolution (voxel size) is about 65 μm*（experiment 4.1） | 不同岩心分辨率不同，逐个写才能解释为什么三套数据不能直接混算 | ✓ | 同批数据同一分辨率时，在数据段首句统一给一次即可，不必逐句重复 |

## 9. 图表（2）

| ID | 技法 | 证据原句 / 位置 | 为什么有效 | 等级 | 何时别用 |
|---|---|---|---|---|---|
| Z25-26 | 每个数据集一张消融表（Table 8 / 9 / 10 分别对应三个数据集），不把三套数挤进一张 | *Evaluation metrics for ablation studies of each module on Mancos shale dataset*（table 8 caption） | 逐数据集分表，读者能单独引用某一套；合并成一张大表反而要看列头猜 | ✓ | 数据集很多（>4）时分表会占版面；改成一张表加『Dataset』列 |
| Z25-33 | 总览图图注写成两句：The overview of our proposed method, which consists of two stages.（先给骨架） | *The overview of our proposed method, which consists of two stages*（figure 1 caption） | 图注第一句就把『两阶段』钉住，读者看图前就知道该按两段读 | ✓ | 图注接着把整个流程逐段复述（本篇就是）时，篇幅会超过正文一段；可改为指章节号 |

## 10. 语言 / 结论（6）

| ID | 技法 | 证据原句 / 位置 | 为什么有效 | 等级 | 何时别用 |
|---|---|---|---|---|---|
| Z25-21 | 结论首句复述任务重要性（与引言首句几乎同模板），再回顾做法 | *Fracture segmentation in CT images is a crucial task*（conclusion） | 结论开头先给『为什么值得做』，读者即使只读结论也能拿到动机 | ✓ | 版面紧或论文已反复强调重要性时，首句可直接给做法与结果 |
| Z25-22 | 结论末给可执行的未来工作（改哪条算法、补哪类样本），不是『未来将继续研究』 | *Future efforts should focus on refining detection algorithms*（conclusion） | 具体的未来工作等价于自陈局限，能挡掉『作者没意识到』这类意见 | ✓ | 该刊不要求未来工作、或你已有下一篇文章在做时，可压缩成一句 |
| Z25-23 | 环境句：框架 + 显卡 + Python/CUDA 版本，一段说全；超参紧接其后 | *we chose the PyTorch deep learning framework to implement our model*（experiment 4.2） | 复现门槛写清，审稿人少问一轮；同组 EAAI 2026 用的是同一句式 | ✓ | 纯理论或数据论文没有训练环节时，这条整段不需要 |
| Z25-24 | 数据声明只有一句 Data will be made available on request. | *Data will be made available on request.*（data availability） | ESWA 接受这种写法；但 C&G 已要求公开仓，别把这条当通用模板 | ✓ | 目标刊要求代码/数据公开（C&G、AGU 系）时，这句话会被直接要求返修 |
| Z25-25 | Elsevier 三件套：CRediT 贡献表 + Declaration of competing interest + Data availability，各一段 | *The authors declare that they have no known competing financial interests*（backmatter） | 三件套是 Elsevier 的通行配置；缺一段编辑会在技术审查阶段退回 | ✓ | 会议论文或非 Elsevier 期刊不要求 CRediT（CVPR 就没有），别照搬 |
| Z25-27 | 把局限单列成 4.3.7 Limitations 小节，两条局限各写『现象 + 归因 + 未来打算』 | *its inability to effectively detect continuous fractures*（experiment 4.3.7） | 主动认短加归因，把『作者不知道』的批注提前挡掉 | ✓ | 篇幅紧或期刊不设此节时，可把局限并入结论最后一段（同组另两篇的做法） |

## 11. 亮点技法（2）

| ID | 技法 | 证据原句 / 位置 | 为什么有效 | 等级 | 何时别用 |
|---|---|---|---|---|---|
| Z25-28 | 亮点：把有标注的路面裂缝数据集当源域，借它来分割无标注的岩心 CT（跨域借数据） | *leverages knowledge transfer from annotated source data*（intro） | 没有岩心标注时，换个『有标注的相近任务』当源域，是解标注荒的一条硬思路 | ✓ | 源域与目标域目标形态差太远（非裂缝类）时，迁移会变成负迁移，需先给对齐证据 |
| Z25-29 | 缩写随首次出现给全称（UDA / MSDA / SAN），摘要、引言、方法共用同一套名字 | *Unsupervised domain adaptation (UDA) methods are widely used*（abstract） | 同一套缩写贯穿全文，读者不会在三个名字之间来回找 | ✓ | 只出现一两次的术语不要造缩写，缩写本身要占读者一次记忆 |

## 12. 避坑（2）

| ID | 技法 | 证据原句 / 位置 | 为什么有效 | 等级 | 何时别用 |
|---|---|---|---|---|---|
| Z25-30 | 避坑：语言硬伤——Firstly, we utilizes / has a directly impact / It suitable for | *Firstly, we utilizes image style transfer to align stylistic features*（method 3.1） | 同组三篇里两篇都有主谓一致、词性误用；语法错的密度一高，审稿人会连带怀疑数据 | ✓ | 投稿前跑一遍语法检查（LanguageTool / Grammarly），比加一句 limitation 便宜 |
| Z25-31 | 避坑：结论写 presents significant advantages，但不给任何优势量化（差多少、在哪个指标） | *presents significant advantages on different types of core fracture segmentation*（conclusion） | significant 而没有数字，读起来像自夸；审稿人会回表里替你找，找不到就扣分 | ✓ | 若上一句已给具体数字，可保留这类总结句；否则改成『比最强基线高 X%』 |
