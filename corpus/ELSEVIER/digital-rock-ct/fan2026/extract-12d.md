# 12 维抽取：fan2026

> 本文件由 `tools/render_extract.py` 从 `extract-12d.yaml` 自动生成，**请勿手改**；改 yaml 后重跑。
> 论文：Dual-domain latent diffusion framework with multi-modal conditioning for controllable porous media reconstruction ｜ Computational Materials Science 2026 ｜ tier：T3
> 证据范围：Zotero 全文缓存（.zotero-ft-cache）：摘要 / 正文 / 图表题注 / 结论 / 附录 / 后置声明；版式（booktabs、加粗）不可判
> 抽取时间：2026-12-31 ｜ 抽取器：paper-reviewer ｜ 条目数：28

## 1. 标题（1）

| ID | 技法 | 证据原句 / 位置 | 为什么有效 | 等级 | 何时别用 |
|---|---|---|---|---|---|
| F26-01 | 标题：三个定性词叠加（Dual-domain / latent diffusion / multi-modal conditioning）+ 对象 + 目标；13 词，无 novel、无冒号 | *Dual-domain latent diffusion framework with multi-modal conditioning for controllable porous media reconstruction*（title） | 标题把三个卖点按『架构 → 机制 → 目标』排成一条线，读者能直接说出贡献 | ✓ | 卖点多于三个时标题会变成关键词堆砌；选一个最硬的当主，其余压进副句 |

## 2. 摘要（2）

| ID | 技法 | 证据原句 / 位置 | 为什么有效 | 等级 | 何时别用 |
|---|---|---|---|---|---|
| F26-02 | 摘要：一句总困境 + In particular 拆三点 → To address these issues 一句转折 → 方法三件套 | *To address these issues, this paper proposes*（abstract） | 转折句主句用 this paper proposes，避免通篇 we…we…；同组三篇都以此句为轴 | ✓ | 缺口与做法一一对应时（三对三），可改成编号式 To address (1)…(2)… |
| F26-03 | 避坑：摘要 7 句，无任何指标数值（只有 accurately consistent / monotonic regulation 这类定性词） | *Experimental results demonstrate that the features of the generated samples*（abstract） | 定性词只有与数字同现才有信息量；只有定性词，审稿人会以为没有可报的数 | ✓ | 你有 IoU / MAE / R² 等现成数字时，摘要末段必须给至少一组 |

## 3. 引言段落功能（2）

| ID | 技法 | 证据原句 / 位置 | 为什么有效 | 等级 | 何时别用 |
|---|---|---|---|---|---|
| F26-04 | 引言首句：把问题抬到学科层面（microstructure–property 映射是核心问题），再收到 MCR | *the mapping between microstructure and macroscopic properties is a central problem*（intro） | 先给一个更大的问题，读者才会接受你的小方法有意义 | ✓ | 期刊读者都做同一小题时，抬太高会显得空；首句直接给对象与缺口 |
| F26-05 | 引言/相关工作把已有工作按『统计法 → 深度生成（VAE / GAN / 扩散）→ 频域』分族，逐族给代价 | *researchers relied on statistical- or process-based reconstruction methods*（intro） | 按方法族推进（而非按年份），读者能看出你的方法占的是哪一格 | ✓ | 综述已把分类做透时，可直接引综述并只批评最近两年 |

## 4. 缺口 / 矛盾类型（1）

| ID | 技法 | 证据原句 / 位置 | 为什么有效 | 等级 | 何时别用 |
|---|---|---|---|---|---|
| F26-06 | 缺口用 In particular 一句拆三点：体素空间建模贵 / 长程结构一致性难保 / 单模态条件控制弱 | *In particular, high-dimensional voxel-space modeling is computationally expensive*（abstract） | 三缺口对三模块（KL-VAE / 频域分支 / 跨模态条件），读到方法时能逐条对号 | ✓ | 缺口写三条而方法只有两块时，会显得第三条没解决 |

## 6. 相关工作（1）

| ID | 技法 | 证据原句 / 位置 | 为什么有效 | 等级 | 何时别用 |
|---|---|---|---|---|---|
| F26-07 | 结构：独立 Related work 节，三小节按『2D→3D / 扩散与潜扩散 / 频域模块』分，每节收在『所以我们用…』 | 〔2. Related work/结构锚〕2.1 从 2D 到 3D 微结构生成 / 2.2 扩散与潜扩散 / 2.3 频域模块；每小节末句都回落到本文选择 | 小节命名的口径与方法章模块一致，读者按同一套词读下来 | ✓ | 相关工作不足两段时并进引言，别为凑结构硬开一节 |

## 7. 方法叙事（2）

| ID | 技法 | 证据原句 / 位置 | 为什么有效 | 等级 | 何时别用 |
|---|---|---|---|---|---|
| F26-08 | 方法节以『Motivated by the need…, we focus on three requirements』起头，把设计写成三条 requirement | *we focus on three requirements in this work*（method 3.1） | 需求 → 模块的映射先摆出来，读者读每个模块时都知道它在满足哪条 | ✓ | 只有一条需求时不必编号；写成一句动机即可 |
| F26-09 | 全流程一句话『两阶段』（KL-VAE 压缩 + 潜空间扩散），并指到 Fig. 1 | *we propose the two-stage latent diffusion model shown in Fig. 1*（method 3.1） | 两阶段的骨架先立，后面 3.2/3.3/3.4 每节都能挂回它 | ✓ | 两阶段之间有迭代耦合（不是流水线）时，别用『两阶段』，会掩盖耦合 |

## 8. 实验（10）

| ID | 技法 | 证据原句 / 位置 | 为什么有效 | 等级 | 何时别用 |
|---|---|---|---|---|---|
| F26-10 | 验收先声明三个互补角度：分布一致性（LPF/TPCF/EDC）/ 条件-物性对应 / 局部形态对齐 | *model is evaluated from three complementary perspectives*（experiment 4.2） | 生成类工作没有唯一指标，先声明评价维度的分工，读者就不会问『凭什么叫真』 | ✓ | 有 ground truth 的重建任务，一个 PSNR/SSIM 就够，不必摆三角度 |
| F26-11 | 数据集三件套：Digital Rock Portal + 公开 DOI + 体素尺寸与样品来源（井位、层位） | *which were obtained from the Digital Rock Portal*（experiment 4.1） | 给到 DOI 与井位，别人能拿到同一块岩心重做你的对照组 | ✓ | 数据受协议限制不能公开时，给扫描参数 + 申请方式 |
| F26-12 | 体素尺寸紧跟扫描写（grayscale scanned with a voxel size of 2.80 μm） | *The core was grayscale scanned with a voxel size of 2.80 μm*（experiment 4.1） | 重建任务里体素尺寸直接决定可分辨的最小孔隙；不给，比较就失效 | ✓ | 多分辨率数据要逐个给，别只写一个代表值 |
| F26-13 | 数据划分写成物理隔离：沿 z 轴切三段、训练/测试分居两侧，中间留隔离带 | *partitioned along the z-axis into three distinct zones*（experiment 4.1） | 相邻切片几乎重复；写明隔离带，等于提前挡住『你的数据泄了』这条意见 | ✓ | 数据是逐样本独立采集（非连续体）时，用『按样品划分』一句即可 |
| F26-14 | 消融声明固定底座（KL-VAE 不动），只改第二阶段，逐个摘模块 | *we conducted an ablation study by modifying the second-stage latent diffusion model*（experiment 4.2） | 固定底座再比，消融才归因得到模块；否则分不清是编码器还是骨干的功劳 | ✓ | 两个阶段的模块强耦合（拆了就训不动）时，改报『变体对比』并说明原因 |
| F26-15 | 频域/空域融合权重 α 单独做敏感性（固定 vs 可学习），给趋势与指标表 | *We further investigated the sensitivity of the spatial–frequency fusion weight*（experiment 4.2） | 一个超参给一格，读者能复现取值；也给『可学习 α 更好』提供了依据 | ✓ | 参数是文献固定惯例时，不必单独做敏感性 |
| F26-16 | 算力单独一节：体素空间基线 vs 三种潜空间骨干，报训练/推理时间、参数与显存可行性 | *To further clarify the computational cost of the proposed model*（experiment 4.2.5） | 『体素空间跑不动（batch 1 也不行）』写成 N/A，比任何形容词都能说明潜空间的必要性 | ✓ | 方法不是靠省算力取胜时，算力压成一句附注，不必独占一节 |
| F26-17 | 物性验收：Avizo 算渗透率与速度场（Stokes 方程 + Darcy 定律），并列流向/边界/黏度参数 | *Permeability and velocity field calculations were performed using Avizo 2020.1*（experiment 4.1） | 把渗流模拟的边界条件与参数全部写出，渗透率才可复算 | ✓ | 生成对象不是孔隙介质（如矿物相图）时，换对应物性量 |
| F26-18 | 把『结构-物性可调』当验收：固定 2D 切片 + 单调升孔隙度，看渗透率是否单调有序 | *cross-modal conditioning enables a more ordered structure–property response*（experiment 4.3） | 从『生成得像』升级到『物性可被指令控制』，一个更硬的验收标准 | ✓ | 生成模型只做无条件采样时，这条无从测；改报分布距离或两点相关 |
| F26-19 | 换一种微结构族再训练，验『跨材料可用』（迁移到结构不同的样品仍单调） | *can be transferred to a structurally different microstructure family*（experiment 4.3） | 单一材料上的单调性容易被说成巧合；换材料还能复现，才叫能力 | ✓ | 只拿到一种材料的数据时，把迁移验证写进 future work，别在摘要暗示普适 |

## 9. 图表（2）

| ID | 技法 | 证据原句 / 位置 | 为什么有效 | 等级 | 何时别用 |
|---|---|---|---|---|---|
| F26-20 | 对比图题注把关键数字写进去（slices IoU:0.9144, slices Recall: 0.9658） | *For Sample1, slices IoU:0.9144, slices Recall: 0.9658*（figure 8 caption） | 图注带数字，读者不回正文也能引用；也把『肉眼像不像』钉在数上 | ✓ | 正文已有同数表格时别重复；图注改指『见表 N』 |
| F26-21 | 总览图图注只写两句：The overview of our proposed method. The framework consists of two phases.（只给骨架） | *The overview of our proposed method*（figure 1 caption） | 图注只标骨架，读者看图时不被剧透；两阶段信息又与 3.1 呼应 | ✓ | 总览图里已含关键结论（如消融对比）时，图注要给结论，不能只给名 |

## 10. 语言 / 结论（5）

| ID | 技法 | 证据原句 / 位置 | 为什么有效 | 等级 | 何时别用 |
|---|---|---|---|---|---|
| F26-22 | 结论末用 Second / Third 列局限与未来工作（材料覆盖面、频域条件注入、轻量化） | *model lightweighting remains important for practical deployment*（conclusion） | 局限与未来工作同列，把『没做完』写成『下一步』；评审读起来是诚实 | ✓ | 篇幅紧时只留最要紧一条，别把局限列成清单 |
| F26-23 | 数据声明给出代码仓 URL、数据 DOI 与运行环境（GPU、Python、PyTorch） | *The source codes are available for downloading at the link*（data availability） | 同组三篇里只有这一篇给了仓；给链接比写『代码已开源』有用 | ✓ | 仓库还没整理好时（许可证、README 缺），别贴链接，先补再投 |
| F26-24 | Elsevier 三件套齐全（CRediT + COI + Data availability），另有附录 A（EDC 定义） | *The authors declare that they have no known competing financial interests*（backmatter） | 把自造指标（EDC）的数学定义放附录，正文只留给主线论证 | ✓ | 附录不是『放垃圾』的地方；放附录的指标也要在正文给直觉解释 |
| F26-25 | 摘要收尾用 hedged 措辞（demonstrates preliminary potential），不抢『首次 / 最优』 | *demonstrates preliminary potential for structure–property-guided porous media design*（abstract） | 只在一种材料上验过就写 potential，审稿人会认为作者知道边界在哪 | ✓ | 你有跨材料 + 多指标证据时，可换断言式（demonstrate）；别一直 hedge |
| F26-26 | 不设 Limitations 节，把局限写在结论段末，用 First / Second / Third 编号 | *Second, although the frequency-domain branch improves structural consistency*（conclusion） | 同组三篇里两种风格（ESWA 2025 设小节 / 本篇并进结论），都说得清 | ✓ | 局限超过三条或涉及方法硬伤时，单独成一节更诚实；藏在结论末会被看成回避 |

## 11. 亮点技法（1）

| ID | 技法 | 证据原句 / 位置 | 为什么有效 | 等级 | 何时别用 |
|---|---|---|---|---|---|
| F26-27 | 缩写随首次出现给全称（KL-VAE / LDM / LPF / TPCF / EDC），附录给指标定义 | *A Kullback– Leibler regularized Variational Autoencoder (KL-VAE)*（abstract） | 指标缩写（LPF/TPCF/EDC）首次出现给全称并给定义，读者不会被缩写堆堵住 | ✓ | 只出现一次的指标别造缩写；直接用全称更省读者记忆 |

## 12. 避坑（1）

| ID | 技法 | 证据原句 / 位置 | 为什么有效 | 等级 | 何时别用 |
|---|---|---|---|---|---|
| F26-28 | 全文 0 次 novel / 0 次 to the best of our knowledge / 0 次 first time——靠机制而不是形容词说话 | 〔fulltext/结构锚〕全文检索：novel=0、to the best of our knowledge=0、first time=0、significantly=1（引用他人）；同组 zhao2026 同一项是 novel=6 | 不给优先权声明，审稿人就少了一次『你凭什么说首次』的攻击；相对同组另两篇更稳 | ✓ | 真的首次提出某机制时，可以在引言写清与最近一条工作的差异，而不是写 novel |
