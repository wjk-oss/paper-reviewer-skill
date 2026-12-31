# 12 维抽取：zhao2026

> 本文件由 `tools/render_extract.py` 从 `extract-12d.yaml` 自动生成，**请勿手改**；改 yaml 后重跑。
> 论文：Connectivity-aware three-dimensional fracture segmentation method for core computed tomography images ｜ Engineering Applications of Artificial Intelligence 2026 ｜ tier：T3
> 证据范围：Zotero 全文缓存（.zotero-ft-cache）：摘要 / 正文 / 图表题注 / 结论 / 后置声明；版式（booktabs、加粗）不可判
> 抽取时间：2026-12-31 ｜ 抽取器：paper-reviewer ｜ 条目数：33

## 1. 标题（1）

| ID | 技法 | 证据原句 / 位置 | 为什么有效 | 等级 | 何时别用 |
|---|---|---|---|---|---|
| Z26-01 | 标题：把卖点（Connectivity-aware）放最前，再接 三维 + 对象 + 任务；10 词，无 novel | *Connectivity-aware three-dimensional fracture segmentation method for core computed tomography images*（title） | 形容词放在最前就是给审稿人的第一句主张：别人没做的正是『保连通』 | ✓ | 卖点是数据或评估而非机制时，别把形容词顶到最前，会显得只是命名 |

## 2. 摘要（3）

| ID | 技法 | 证据原句 / 位置 | 为什么有效 | 等级 | 何时别用 |
|---|---|---|---|---|---|
| Z26-02 | 摘要：两条 However/Furthermore 缺口后，To address the above problems 一句转折接方法；同组三篇同构 | *To address the above problems, a novel fracture segmentation method*（abstract） | 转折句是摘要里唯一承上启下的位置；缺它，读者会以为你在直接报方法 | ✓ | 本句里的 novel 是 zlab 明令的虚词；转写时把 novel 换成具体机制（如 connectivity-aware） |
| Z26-03 | 摘要：Firstly… Then… Subsequently… Finally… 四个序数词把四个模块串成一条流水线 | *Firstly, we introduced a 3D multi-layer Transformer*（abstract） | 模块多时，序数词是唯一能让审稿人数清『你有几个模块』的写法 | ✓ | 模块是并列关系（可任意顺序）时别用先后序数词，改用『由三部分组成』 |
| Z26-04 | 避坑：摘要只有 superiority，没有指标名、没有数值（9 句里 6 个数字全是 3D/2D） | *the experiment results demonstrate the superiority of our method*（abstract） | superiority 没有数字支撑，审稿人必须回表里找；找不到就按『夸大』处理 | ✓ | 你有 Dice/MCC/CI 三个指标的数字时，摘要必须给至少一组 |

## 3. 引言段落功能（2）

| ID | 技法 | 证据原句 / 位置 | 为什么有效 | 等级 | 何时别用 |
|---|---|---|---|---|---|
| Z26-05 | 引言首句：研究对象 + 两个学科（地质 / 石油）+ 带引用，不写『随着…的发展』 | *The study of fracture structures carries significant importance*（intro） | 开门就点对象与学科归属，读者立刻知道这篇投给谁看 | ✓ | 跨学科读者为主时，首句要给对象是什么，而不是只给重要性 |
| Z26-06 | 引言第 2 段：把现有方法分成四族（阈值 / 区域生长 / 混合 / 深度学习），再逐族给『能做但…』 | *Currently, the fracture segmentation methods mainly include thresholding*（intro） | 分类 + 逐族批评，既证明你读全了，也让每条缺口都有出处 | ✓ | 某族只有一两篇时别硬凑成一族；合到相邻族并注明代表工作 |

## 4. 缺口 / 矛盾类型（1）

| ID | 技法 | 证据原句 / 位置 | 为什么有效 | 等级 | 何时别用 |
|---|---|---|---|---|---|
| Z26-07 | 缺口两条并列：岩性非均质 → 阈值法分不清模糊边界；拓扑复杂 → 逐片法抓不到连通性 | *However, the heterogeneity within the rocks makes it difficult for threshold-based methods*（abstract） | 两条缺口各对一组模块（3D 分支 / 2D 分支），读者能顺着缺口读方法 | ✓ | 缺口写了后文没有对应处方时，多一条就是多一个把柄 |

## 5. 贡献列表（3）

| ID | 技法 | 证据原句 / 位置 | 为什么有效 | 等级 | 何时别用 |
|---|---|---|---|---|---|
| Z26-08 | 贡献：一句 The contribution of this work can be summarized as follows + (a)(b)(c) 编号 | *The contribution of this work can be summarized as follows*（intro） | 引导句 + 编号使贡献可被逐条引用（审稿意见里常写『贡献 (b) 不成立』） | ✓ | 贡献只有一条时不要编号；改成一段话更自然 |
| Z26-09 | 每条贡献以『模块名 + 冒号』起头：(a) Introduction of a 3D Multi-Layer Transformer Network: … | *(a) Introduction of a 3D Multi-Layer Transformer Network*（intro） | 贡献与模块一一对应，读者读完贡献列表就等于拿到方法目录 | ✓ | 模块名是自造缩写且业界不认时，先写全称再给缩写，不要只给代号 |
| Z26-10 | 贡献最后一条写『对比 SOTA + 证明优越』；与同组 ESWA 2025 同句模板 | *We compared our method with other state-of-the-art (SOTA) segmentation methods*（intro） | 把评估也算作贡献，等于声明『我的对比是设计过的』 | ✓ | 只跟一两个基线比时，别把这条写成贡献，放到实验节说明即可 |

## 6. 相关工作（1）

| ID | 技法 | 证据原句 / 位置 | 为什么有效 | 等级 | 何时别用 |
|---|---|---|---|---|---|
| Z26-11 | 结构：不设 Related work 节，四族综述压进引言第 2–3 段（与 Zhao 2022 同做法） | 〔headings/结构锚〕章节：1 Introduction → 2 Materials and methods（2.1 数据采集 / 2.2 网络 / 2.3 损失）→ 3 Experiments → 4 Conclusion；无 Related work 节 | 省下 400–600 词给实验；Elsevier 研究论文常见此写法 | ✓ | 相关工作跨多个领域（需要多节展开）时，压进引言会读成一锅粥 |

## 7. 方法叙事（1）

| ID | 技法 | 证据原句 / 位置 | 为什么有效 | 等级 | 何时别用 |
|---|---|---|---|---|---|
| Z26-12 | 方法节开头把两条缺口原话再点一遍（connectivity / inter-layer consistency → two challenges） | *are two challenges, when analyzing 3D rock core CT images*（method 2.2） | 方法节把缺口复述一次，读者不必翻回摘要对账 | ✓ | 方法节本身很短时，复述会变成重复；可用一句『to handle the two challenges above』带过 |

## 8. 实验（10）

| ID | 技法 | 证据原句 / 位置 | 为什么有效 | 等级 | 何时别用 |
|---|---|---|---|---|---|
| Z26-13 | 实验节首句：目的 + 数据 + 对比；与 ESWA 2025 的近同构句 | *In this section, to evaluate the efficiency of our proposed method*（experiment） | 同一句式在三篇里复用，读者进实验节就知道该看什么 | ✓ | 实验节很短时，这句可并入第一个小节的表前说明 |
| Z26-14 | 数据集三件套：公开仓库（Digital Rocks）/ 扫描仪型号 / 体素尺寸，逐样本给全（含 X 射线功率、铜滤片厚度） | *came from an open-source project on the Digital Rocks website*（method 2.1） | 把扫描条件给到功率与滤片厚度这一级，别人才能判断你的噪声水平 | ✓ | 数据来自商业库、条件不可披露时，至少给设备型号与体素尺寸 |
| Z26-15 | 体素尺寸紧跟分辨率写（the resolution (voxel size) was approximately 65 μm） | *the resolution (voxel size) was approximately 65 μm*（method 2.1） | 体素尺寸是数字岩心类论文的硬参数；不写，物理结论无从比较 | ✓ | 做的是 2D 切片分析（无 3D 体素）时，写像素尺寸并注明「非等方」即可 |
| Z26-16 | 指标选择给理由：背景像素占绝对多数 → 用 Dice + MCC 而非 Accuracy | *the background class is dominant, and the target breaks are small*（experiment 3.2） | 先讲数据分布再选指标，审稿人不会问『为什么不用 mIoU』 | ✓ | 类别均衡或指标是领域惯例时，不必额外辩护，写出定义即可 |
| Z26-17 | 自定评估维度：把评价拆成『精度』与『连续性』两类，后者的连通性指标（CI）是自己定义的 | *we have defined two categories of fracture detection evaluation metrics*（experiment 3.2） | 把结构连通性变成可算的指标，是把『我要保拓扑』的卖点落成数字的关键 | ✓ | 自定指标必须给公式、参数与效度证据（与物理量或专家标注对齐），否则会被质疑自说自话 |
| Z26-18 | 与基线比较附 p 值（p < 0.001 / p = 0.005），把『高一点』写成『显著高』 | *p-values (p < 0.001), indicating statistically significant differences*（experiment 3.3） | 差异是否显著是审稿人的标准问题；提前给 p 值省一轮返修 | ✓ | 只跑了一两个样本（无法算分布）时，别硬报 p 值；改报重复实验的均值±标准差 |
| Z26-19 | 消融先声明要拆哪几块（(1) 3D Transformer (2) 2D 分支 (3) 多尺度融合 (4) 连通性损失） | *we conducted a set of ablation experiments that isolate the effects*（experiment 3.4） | 消融前先列清单，读者知道每个模块都会被检验，等于提前回应『缺消融』 | ✓ | 模块 >5 个时列全清单会让表失控；改『留一消融 + 只列关键三块』 |
| Z26-20 | 超参敏感性单独成节，交代组合设计与最佳取值（Transformer 层数 × GBDT 迭代数） | *to investigate the impact of hyperparameter sensitivity*（experiment 3.3.3） | 把调参过程写成实验，审稿人不会再问『这参数是拍脑袋定的吗』 | ✓ | 参数由数据规模公式确定时，给公式即可，不必做网格 |
| Z26-21 | 物性验收：分割结果送 Avizo 做渗流模拟，比流线图与绝对渗透率（含样本对比图） | *we conducted seepage simulation experiments and analysis*（experiment 3.3） | 连通性的价值只能由流动证实；图像指标（Dice）看不出连通断裂 | ✓ | 分割对象不是裂缝/孔隙（如矿物相）时，换对应物理量，别硬套渗透率 |
| Z26-22 | 定性对比逐个基线点失败形态并归因（Hessian 法只抓大缝、噪声被误判——二阶导对噪声敏感） | *which only captures fractures with large openings*（experiment 3.3） | 点出对手『为什么失败』而不是只说『我们更好』，审稿人会觉得你想清楚了 | ✓ | 归因没有证据（没做噪声实验）时，别替对手编原因；只描述现象 |

## 9. 图表（2）

| ID | 技法 | 证据原句 / 位置 | 为什么有效 | 等级 | 何时别用 |
|---|---|---|---|---|---|
| Z26-30 | 总览图图注就写 The overview of the proposed Connectivity-Aware Fracture Segmentation Network（只给名，不剧透） | *The overview of the proposed Connectivity-Aware Fracture Segmentation Network*（figure 6 caption） | 结构图图注只标『这张图是什么』，让读者先看图再读说明 | ✓ | 图里含关键结论（如消融数字）时，图注要写结论或给出处，不能只给名 |
| Z26-31 | 用专门图展示基线的具体失败（Broken fracture surfaces in Multiscale Hessian…） | *Broken fracture surfaces in Multiscale Hessian segmentation results*（figure 14 caption） | 把『我的方法保连通、它断了』画成一张图，比三句形容词都有力 | ✓ | 拿不出可定位的失败样例时，别用模糊的对比图，改为在正文描述 |

## 10. 语言 / 结论（5）

| ID | 技法 | 证据原句 / 位置 | 为什么有效 | 等级 | 何时别用 |
|---|---|---|---|---|---|
| Z26-23 | 结论首句复述任务重要性（与 ESWA 2025 几乎同句），再回顾做法与结果 | *Fracture segmentation in 3D CT images is a crucial task*（conclusion） | 只读结论的读者也能拿到上下文；同组三篇都保留这句 | ✓ | 正文已三次强调重要性时，结论首句可直接给结果 |
| Z26-24 | 未来工作写到具体方法名与目的（半监督 + 对比学习学低对比度特征；自适应权重调多尺度） | *future work intends to adopt a semi-supervised training strategy*（conclusion） | 具体到方法名，等于把『我没做完的部分』变成下一篇文章的路线图 | ✓ | 不打算继续做该方向时，写太具体会被追问进展；改写成方向性一句 |
| Z26-25 | 环境句：框架 + 卡 + Python/CUDA + batch/混合精度等训练细节，一段说全 | *we chose the PyTorch deep learning framework to implement our model*（experiment 3.1） | 混合精度、warm-up 等细节写上，复现者不会在同一处卡两次 | ✓ | 纯推理论文没有训练时，改给推理硬件与耗时 |
| Z26-26 | 数据声明只写 Data will be made available on request.（未给代码仓） | *Data will be made available on request.*（data availability） | EAAI 接受；但若目标是 C&G，这一句等于没有合规件 | ✓ | 投稿要求公开仓时（C&G / AGU 系），必须给 URL + 许可证 + 运行说明 |
| Z26-27 | Elsevier 三件套：CRediT（含各作者角色）+ COI 声明 + Data availability（+ 致谢基金号） | *The authors declare that they have no known competing financial interests*（backmatter） | 三件套写全，技术审查不扣；也顺手把作者贡献与基金号交代清楚 | ✓ | 会议论文不要求 CRediT 与 COI 段；额外加段反而占页数 |

## 11. 亮点技法（2）

| ID | 技法 | 证据原句 / 位置 | 为什么有效 | 等级 | 何时别用 |
|---|---|---|---|---|---|
| Z26-28 | 缩写随首次出现给全称（3D-MLT / 2D-MLT / GBDT / MSCAF），全文统一用缩写 | *introduced a 3D multi-layer Transformer(3D-MLT) network to capture*（abstract） | 缩写体系是读者读方法的导航；同一套名字，摘要与正文不需要翻译 | ✓ | 缩写超过 8–10 个别造全会记不住；只给被反复引用的核心模块缩写 |
| Z26-29 | 把拓扑量（欧拉数 χ、β0/β1/β2）做进消融表，并按体素归一化后再比 | *To quantify the topological properties of the predicted fracture networks*（experiment 3.4） | Dice 相同但拓扑差的结果，只有欧拉数能区分；归一化（χ/V）避免体量偏差 | ✓ | 拓扑无关的任务（超分、去噪）不必硬加欧拉数，改用该任务的结构指标 |

## 12. 避坑（2）

| ID | 技法 | 证据原句 / 位置 | 为什么有效 | 等级 | 何时别用 |
|---|---|---|---|---|---|
| Z26-32 | 避坑：拼写/语法滑落——maked by Luo et al. / Core CT mages(缺 p) / A novel…novel 六次 | *open-source project on the Digital Rocks website, maked by Luo et al*（method 2.1） | 方法节首段的拼写错，比任何审稿意见都更伤可信度 | ✓ | 投前跑一遍拼写与语法检查；同组三篇有两篇带此类滑落（见 ESWA 2025） |
| Z26-33 | 避坑：copy-paste 残留——全文讲 fracture，敏感性分析那句写成 crack segmentation results | *hyperparameter sensitivity on crack segmentation results*（experiment 3.3.3） | 跨文章复用段落留下的词，是『贴自己旧文』最容易被抓的证据 | ✓ | 复用自家段落本身没问题；替换后把关键名词全局搜一遍 |
