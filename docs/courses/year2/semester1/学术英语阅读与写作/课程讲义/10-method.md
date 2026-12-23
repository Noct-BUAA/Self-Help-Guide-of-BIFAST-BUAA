---
title: Lecture 10 Method
comments: true
---

<style>
.md-typeset table:not([class]) td:first-child,
.md-typeset table:not([class]) th:first-child { white-space: normal; }
</style>

# Lecture 10 · Method

<div class="lecture-hero">
<p class="lecture-hero__fr">Top-journal Method writing · Mathematical reasoning · QLoRA / Centaur / Scientific Reports</p>
<p class="lecture-badge">LECTURE 10 · 方法</p>
<p class="lecture-hero__meta">学术英语阅读与写作 · 课件来源：Lecture10 Method_副本.pptx（20 张，Lingxi Fan）</p>
</div>

!!! info "阅读说明"

    本讲课件由 Lingxi Fan 编写，以三篇顶刊/顶会论文为案例：Binz et al. (*Nature*, 2025, Centaur)、Saeed et al. (*Scientific Reports*, 2023, EMS)、Dettmers et al. (NeurIPS, 2023, QLoRA)。课件原文为中文讲解配英文术语与原文句式；本讲义逐页保留课件要点、英文原文与公式，补充 Method 段落组织与写作分析。

!!! tip "本讲学习目标"

    - 从论文中定位研究材料、步骤、模型与评价方式，拆解一段英文 Method 的组织顺序。
    - 比较三类论文的 Method 写法：原创方法（QLoRA）——从零推导；应用工具（Centaur）——精炼引用、把篇幅留给科学发现；系统建模（Scientific Reports）——系统图 + 算法流程图 + 数学方程。
    - 掌握英文公式写作四步法、时态/语态分工、理由句式（*to avoid / thereby ensuring / because…*）与坦诚试错。
    - 完成课堂演练：诊断并改写一段学生 Method 初稿。

## 1. 案例导入：Scientific Reports (2023) 与算法流程图

### Slide 2 · 案例一导入：Scientific Reports (2023) 与算法流程图

- 研究问题：10 栋智慧建筑用电随机波动，无协调时日均浪费电力 227.45 kW。
- 核心方法：用雾计算与合作博弈分配富余电力，日均减少浪费最高 141 kW。
- 为何先画流程图：右图（原文 Fig. 2）把时间循环、供需分支与公式 (8) 串联，直观清晰。
- 写作借鉴：算法含多分支条件时，流程图 + 伪代码胜过大段冗长英文。

<span class="lecture-figure lecture-figure--wide"><img class="fig-raster" src="../../../../../../assets/images/lectures/academic-english/lecture10/s02.png" alt="Scientific Reports 原文 Fig. 2 算法流程图"></span>

<p class="lecture-caption">原课件第 2 页：原文 Fig. 2 算法流程图（时间循环、供需分支与 Shapley 分配）</p>

讲解：Method 不只写“我们提出了一种方法”，而是要让读者能<strong>复现</strong>。当算法包含循环、条件分支与多步计算时，流程图能先给读者一张“地图”，正文再逐块展开数学细节。课件强调“为什么先画流程图”：它把时间循环（t = 1…T）、供需分支（盈余/缺口）和 Eq. (8) 的 Shapley 值计算串在一起，避免用大段英文描述控制流。
{: .zh }

### Slide 3 · Scientific Reports：系统架构图如何衔接数学建模

<span class="lecture-figure lecture-figure--wide"><img class="fig-raster" src="../../../../../../assets/images/lectures/academic-english/lecture10/s03.png" alt="Scientific Reports 原文 Fig. 1 系统架构图"></span>

<p class="lecture-caption">原课件第 3 页：原文 Fig. 1 系统架构（Fog Server、Smart Buildings、Solar/Wind/Energy Storage 与两个 Scenario）</p>

- 图文对应：左图（原文 Fig. 1）先分清捐赠方与接收方，再引出两类调度场景。
- 公式链条：由总盈余 Eq. (1) 与总缺口 Eq. (4) 得差额 D_T，缺电时用 Shapley 值 Eq. (8) 公平分配。
- 语态特征：偏重被动语态（*is modeled as* / *is expressed as*），突出系统客观流程。

!!! note "Method 的信息顺序：系统 → 场景 → 方程"

    Saeed et al. 的 Method 顺序很典型：先描述系统组成（Fog server、smart buildings、renewable sources、energy storage），再定义两类场景（Scenario 1 协调调度；Scenario 2 一对一交易 + 电池储能），然后用公式定义盈余（Eq. 1）、缺口（Eq. 4）、差额 $D_T$ 与 Shapley 分配（Eq. 8），最后给出算法流程（Fig. 2）。写作时，<strong>图给结构，公式给定义，伪代码/流程给执行顺序</strong>，三者各司其职。

## 2. 三篇顶刊/顶会 Method 写法对比

### Slide 4 · 三篇顶刊/顶会 Method 写法对比

| 对比维度 | Nature (2025) Centaur | NeurIPS (2023) QLoRA | Sci. Rep. (2023) EMS |
|---|---|---|---|
| 文内位置 | 文末独立 Methods | 正文核心 Sec. 2–3 | 正文前置建模章节 |
| 图示辅助 | 模型架构 + 发现流程图 | 显存对比架构图 | 系统图 + 算法流程图 |
| 公式策略 | 精炼引用 + 演进推导 | 从零推导 6 个方程 | 目标约束 + Shapley 值 |
| 语态习惯 | 高频主动 (We…) | 主动为主 (We propose) | 偏多被动 (is modeled) |

三种 Method 布局对应三种论文性质：
{: .zh }

- <strong>Nature（应用性/发现型论文）</strong>：核心科学发现（行为预测、神经对齐、模型引导发现）在正文；Method 放到文末独立部分，采用“精炼引用 + 必要的演进推导”策略，工具细节外链原始论文（QLoRA [16]）。
- <strong>NeurIPS（原创方法论文）</strong>：Method 是贡献核心，放在正文 Sec. 2–3，从零推导 NF4、Double Quantization、Paged Optimizers 与 QLoRA 公式，主动语态突出作者贡献（We propose）。
- <strong>Scientific Reports（系统/应用建模论文）</strong>：正文前置建模章节，先给系统架构与场景，再给目标约束与 Shapley 值，偏被动语态突出系统客观流程。

## 3. QLoRA 简明导读：5 分钟读懂

### Slide 5 · NeurIPS (2023) 简明导读

- Dettmers et al. (NeurIPS 2023) · *QLoRA: Efficient Finetuning of Quantized LLMs*
- 大模型如何“瘦身”微调，以及顶会 Method 如何把复杂技术讲清楚。

### Slide 6 · 一、解决什么痛点？把 65B 模型塞进单张显卡

<span class="lecture-figure lecture-figure--wide"><img class="fig-raster" src="../../../../../../assets/images/lectures/academic-english/lecture10/s06.png" alt="全量微调、LoRA 与 QLoRA 的显存结构对比"></span>

<p class="lecture-caption">原课件第 6 页：Full Finetuning / LoRA / QLoRA 的显存组成与 CPU 换页示意（原文 Fig. 1 相关图）</p>

- 原来的痛点：常规 16-bit 微调 65B 大模型需要 >780 GB 显存，成本极高。
- QLoRA 的突破：显存降至 <48 GB（单卡可训），且效果不输 16-bit 全量微调。
- 实际成果：单卡训练 24 小时得到 Guanaco 65B，达到 ChatGPT 99.3% 的表现。

讲解：论文开头用一组反差数字建立方法的必要性（>780 GB → <48 GB），这是 Method/Introduction 常见的“problem–solution”开篇。注意“效果不输 16-bit 全量微调”是论文在特定基准上的主张，严格边界见 QLoRA 精读页（作者并未证明 33B/65B 上追平 16-bit 全量微调）。
{: .zh }

### Slide 7 · 二、核心思路：压缩冻住主模型 + 只训小插件

> <strong>Y = X·W（4-bit 冻结底座）+ s·X·L₁L₂（16-bit 可训练插件）</strong>

- 压缩底座（省空间）：把庞大的原模型权重 W 从 16 位压成 4 位，训练时冻结不更新。
- 外挂插件（省计算）：只给模型加很小的低秩插件 L₁, L₂（LoRA），训练时只调插件参数。
- 存算分离（保精度）：平时按 4-bit 存储，算的时候临时解压成 16-bit 计算，两全其美。

讲解：这个式子把 QLoRA 的两项核心创新浓缩成一行——<strong>存储用 4-bit 底座，计算用 16-bit LoRA 适配器</strong>。课件强调“存算分离”：权重以 4-bit 存储（省显存），前向/反向计算时反量化为 16-bit（保精度）。这与 Lecture 10 Slide 14 的公式写法一致：先用一句英文引出公式，再定义符号与维度。
{: .zh }

### Slide 8 · 三、法宝 1：NF4 — 按权重分布“量身切格子”

<span class="lecture-figure lecture-figure--wide"><img class="fig-raster" src="../../../../../../assets/images/lectures/academic-english/lecture10/s08.png" alt="NF4 按正态分布分位数量化示意"></span>

<p class="lecture-caption">原课件第 8 页：正态分布下 NF4 的 16 个量化值（负 7 + 正 8 + 精确 0）</p>

- 为什么普通 4-bit 不准：权重多集中在 0 附近，均匀切分浪费刻度。
- NF4 的巧思：顺着正态分布“中间密、两边疏”，每格落入等量权重。
- 精确保留 0：用非对称切分（负 7 个 + 正 8 个 + 精准 0），用满 16 个值。

讲解：NF4（4-bit NormalFloat）基于分位数量化（quantile quantization）：把理论标准正态分布的 $2^k$ 个分位点作为量化值，使每个量化区间包含等量权重。因为权重通常以 0 为中心的近似正态分布，这比均匀间隔的 Int4/FP4 更贴合权重分布。为精确表示 0（padding 等），采用非对称切分：负半区 $2^{k-1}$ 个值 + 正半区 $2^{k-1}+1$ 个值，合并去掉重复的 0，共 16 个值。
{: .zh }

### Slide 9 · 四、法宝 2 & 3：二次压缩“比例尺” + 借用 CPU 内存

<strong>法宝 2：双重量化 (DQ)</strong>

- 问题：每 64 个权重配一个 32 位“比例尺”，额外占 0.5 bit/参数。
- 办法：把“比例尺”本身再压成 8 位，开销降至 0.127 bit。
- 效果：65B 模型再省约 3 GB 显存，且不掉精度。

<strong>法宝 3：分页优化器</strong>

- 问题：遇到超长文本时，显存瞬间飙升导致程序崩溃。
- 办法：借用电脑 CPU 内存当“临时仓库”，自动换出换入。
- 效果：彻底避免显存溢出，且训练速度基本不变。

讲解：Double Quantization 对“量化常数”再量化一次：原 blocksize 64 用 32-bit 常数 → 32/64 = 0.5 bit/param；二次量化用 FP8、blocksize 256 → 8/64 + 32/(64×256) = 0.127 bit/param，节省约 0.373 bit/param（65B 模型约 3 GB）。Paged Optimizers 利用 NVIDIA unified memory 在显存不足时把 optimizer states 自动换页到 CPU RAM，再在需要时换回，解决长序列/梯度检查点导致的显存尖峰。这是 Method 中“问题→办法→效果”的典型三句式。
{: .zh }

### Slide 10 · 五、实验结果：省显存且不掉精度（Fig. 2 & 8）

<span class="lecture-figure lecture-figure--wide"><img class="fig-raster" src="../../../../../../assets/images/lectures/academic-english/lecture10/s10.png" alt="QLoRA 精度与显存实验结果"></span>

<p class="lecture-caption">原课件第 10 页：左图 4-bit LLaMA 平均零样本准确率（原文 Fig. 3）；右图不同 LLaMA 规模的显存构成（原文 Fig. 8 相关图）</p>

- 精度追平 16-bit（左图）：NF4 显著优于普通 4-bit；MMLU 均分 53.1，追平 16-bit（53.0）。
- 单卡装下 65B（右图）：65B 总显存仅 45.0 GB，轻松放进单张 48 GB 显卡。

讲解：读结果图时要区分“对比对象”和“指标”。左图比较 Float4、NFloat4、NFloat4+DQ 的 zero-shot 准确率随模型 bit 数的变化；右图把 65B 模型的显存拆成 Model、Optimizer、Weight gradient、Input gradient、Adapters 等部分，说明总显存 45.0 GB。注意论文正文说 NF4+DQ 的 MMLU 均分 53.1 与 BF16 的 53.0 基本持平，而 Float4 为 52.2（低约 1 个百分点）——这就是 Lecture 9 所说的“精确指标 + 比较基准”。
{: .zh }

### Slide 11 · 六、写作课启示：如何把复杂方法写得简单好懂？

- 1. 用反差数字开场：开头直接亮出 >780 GB → <48 GB，一眼说明方法价值。
- 2. 先讲人话，再列公式：先用日常逻辑说清痛点，再用 *More formally…* 自然引出方程。
- 3. 配图 + 算账代替空话：用原文 Fig. 1 / Fig. 7 替代大段文字，并用 0.5 → 0.127 bit 直接算清收益。

> 一句话记住 QLoRA：4-bit 压缩存底座，16-bit 插件做微调，显存不够借内存。

!!! tip "可迁移的 Method 开篇策略"

    1. <strong>反差数字</strong>：先给 before/after 的量化对比（>780 GB → <48 GB），读者立刻知道解决了什么问题。
    2. <strong>先直觉后形式化</strong>：先用自然语言解释“冻结底座 + 小插件”，再用 *More formally, …* 引出方程，降低认知门槛。
    3. <strong>图表 + 算账</strong>：用架构图/显存构成图代替冗长文字，用 0.5 → 0.127 bit 这种可验证的计算说明收益。

## 4. Nature (2025) Centaur 的 Method 布局

### Slide 12 · 核心范例：Nature (2025) Centaur 的 Method 布局

<span class="lecture-figure lecture-figure--wide"><img class="fig-raster" src="../../../../../../assets/images/lectures/academic-english/lecture10/s12.png" alt="Centaur 模型架构图"></span>

<p class="lecture-caption">原课件第 12 页：Centaur 在 Llama 3.1 70B 的各线性层加入 low-rank adapters（原文 Fig. 1b）</p>

- 数据与微调：交代 Psych-101 三项标准（160 项实验、60,092 人）、Llama 3.1 70B + QLoRA (r=8) 与学习率 5e-5。
- 评估与基线：定义平均负对数似然（NLL），对比 14 个领域认知模型与分布外（OOD）泛化规则。
- 验证与发现：写清 fMRIPrep 24.0、100 ROIs 神经对齐，并用三步公式推演展示科学发现。

讲解：Centaur 的 Method 放在文末（Nature 格式），正文只保留最必要的公式（如 QLoRA 的前向接口方程），其余细节（Psych-101 构建、训练超参数、评估指标、基线模型、神经对齐流程、科学发现流程）在 Methods 中系统交代。Method 的信息块可按“数据 → 模型/微调 → 评估指标 → 基线 → 神经对齐 → 发现流程”拆解；写 Method 时先列信息块，再按逻辑顺序排列，比逐句堆砌更清楚。
{: .zh }

### Slide 13 · Nature (2025) Method 的英文时态、语态与“理由句式”

- 时态分工：实验用过去时（*We fine-tuned*）；公式用现在时（*α controls the trade-off*）。
- 主动优先：高频用 *We*（*We masked out…*），仅标准预处理用被动（*were preprocessed*）。
- 嵌套理由：用 *to avoid* / *thereby ensuring* / *because our hypotheses were directional* 回应质疑。
- 坦诚试错：括号注记 *(we experimented with prolonged training but found that this led to overfitting)*。

可直接套用的 Nature 原文模板：

> *We only back-propagated the loss at [X] and masked out [Y], thereby ensuring that [Z].*

!!! note "为什么这些细节让 Method 更可信"

    - <strong>时态</strong>：具体做过的实验动作用过去时（*We fine-tuned, we masked out*）；公式所描述的客观关系用现在时（*α controls the trade-off*）。
    - <strong>语态</strong>：主动 *We* 明确责任与贡献；标准预处理 *were preprocessed* 用被动突出流程而非作者。
    - <strong>理由句式</strong>：*to avoid*（避免什么）、*thereby ensuring*（从而保证什么）、*because our hypotheses were directional*（为什么用单侧检验）——把每个方法选择与目的连接起来。
    - <strong>坦诚试错</strong>：括号中承认试过 prolonged training 但导致 overfitting，比隐去失败尝试更可信，也帮助读者理解为什么选择 1 epoch。

### Slide 14 · 英文公式写作四步法（以 Nature 2025 为例）

> Each low-rank adapter modifies the forward pass as follows:
>
> **Y = XW + αXL₁L₂ ,    W ∈ R^(h×o);  L₁ ∈ R^(h×r);  L₂ ∈ R^(r×o),**

- 1. 动机引入：用完整英文句加冒号过渡（*modifies the forward pass as follows:*），切忌凭空贴公式。
- 2. 同步维度：在主方程旁明确矩阵空间（h × o, h × r, r × o），杜绝符号歧义。
- 3. 小写 *where* 界定：公式末尾加逗号，下一行不缩进小写 *where* 逐一定义 X, Y, h, o, α, R。
- 4. 精度与外链：交代半精度计算，非原创细节外链原文：*For further details, please see [16].*

讲解：四步法的核心是“<strong>先语言、后符号、再定义、留出处</strong>”：
{: .zh }

1. <strong>动机引入</strong>：用完整英文句说明这个公式在描述什么（*Each low-rank adapter modifies the forward pass as follows:*），不要直接扔出一个无上下文的等式。
2. <strong>同步维度</strong>：在方程旁给出矩阵维度/所属空间，读者才能检查乘法是否合法。
3. <strong>where 定义</strong>：公式后接小写 *where* 逐一定义每个符号；注意 *where* 前用逗号，且与公式同一句逻辑。
4. <strong>精度与外链</strong>：说明计算精度（如 half-precision），非本文原创的细节引用原论文（*For further details, please see [16].*），把篇幅留给自己的贡献。

### Slide 15 · 推多细？QLoRA 在 NeurIPS 与 Nature 的写法对比

<span class="lecture-figure lecture-figure--wide"><img class="fig-raster" src="../../../../../../assets/images/lectures/academic-english/lecture10/s15.png" alt="QLoRA 显存需求示意图与 NeurIPS/Nature 写法对比"></span>

<p class="lecture-caption">原课件第 15 页：NeurIPS 原创方法与 Nature 应用工具在公式详略上的对比</p>

<strong>NeurIPS (2023)：原创方法 → 从零推导</strong>

- 由异常值痛点引出 Eq. (1)–(4) 量化与 NF4 分位数。
- 算清双重量化把开销从 0.5 降至 0.127 bit。

<strong>Nature (2025)：应用工具 → 精炼引用</strong>

- 仅留单条前向接口方程，写清 r=8、0.15% 参数。
- 底层推导外链原文 [16]，篇幅留给自身科学发现。

!!! tip "判断 Method 该写多细"

    一个实用原则：<strong>本论文的贡献在哪里，Method 就在哪里写细。</strong>QLoRA 的贡献是量化与微调方法本身，所以 NF4、DQ、Paged Optimizers 从零推导；Centaur 的贡献是用 QLoRA 训练出的认知模型及其科学发现，所以只保留“适配器如何修改前向传播”这一条接口方程（r=8、0.15% 参数），把 QLoRA 底层细节外链 [16]。

## 5. Nature (2025) 三阶段模型发现与三步公式推理

### Slide 16 · Nature (2025) 三阶段模型发现（原文 Fig. 5）

<span class="lecture-figure lecture-figure--wide"><img class="fig-raster" src="../../../../../../assets/images/lectures/academic-english/lecture10/s16.png" alt="Centaur 模型引导科学发现的三阶段流程图"></span>

<p class="lecture-caption">原课件第 16 页：原文 Fig. 5（a 原始模型对比；b DeepSeek-R1 文字解释形式化；c scientific regret minimization 改进）</p>

- a → b（语言转公式）：将 DeepSeek-R1 文字规则形式化为分段模型，AIC = 181.7（仍落后 Centaur 72.5）。
- b → c（误差改公式）：用 SRM 检视分歧最大的 10 个样本，改用连续加权模型，AIC 降至 71.7（P = 0.83）。

讲解：这三步展示了 Method 中“模型演进”的写法：先列出原始研究的三个基线模型（weighted-additive、equal weighting、take-the-best），再把语言模型给出的文字策略形式化为分段概率模型（AIC 181.7），最后用 scientific regret minimization 找出 Centaur 能预测而新模型预测不了的 10 个样本，据此把“硬切换”改为连续加权（σ），得到 AIC 71.7 的可解释模型。AIC 越低拟合越好，protected exceedance probability P=0.83 表示该模型在组水平模型比较中胜出的概率。
{: .zh }

### Slide 17 · Nature (2025) 三步公式推理与英文衔接动词

<span class="lecture-figure lecture-figure--wide"><img class="fig-raster" src="../../../../../../assets/images/lectures/academic-english/lecture10/s17.png" alt="三步公式推理：WADD/EW/TTB、DeepSeek-R1 分段模型与 SRM 加权模型"></span>

<p class="lecture-caption">原课件第 17 页：三步公式推理（原文 Methods 中的方程与衔接动词）</p>

- <strong>Step 1 统一基线</strong>：*were implemented by the following equations* — 统一形式，方便后续改造。
- <strong>Step 2 规则形式化</strong>：*We then formalized the explanation into…* — 把文字逻辑落成条件公式。
- <strong>Step 3 连续松弛</strong>：*computed the difference … resulted in…* — 用参数 σ 取代硬切换，形成闭环。

讲解：三步公式推理的课文式衔接值得模仿：
{: .zh }

1. <strong>基线统一</strong>：*The three models from the original study were implemented by the following equations:* 先给出 WADD、EW、TTB 的统一概率形式

    $$p(a=A\mid\mathbf{x}_A,\mathbf{x}_B,\text{WADD})\propto\exp\!\left(\beta\,\mathbf{w}^\top\mathbf{x}_A\right)$$

    权重分别为 [0.9,0.8,0.7,0.6]、[1,1,1,1]、[1,0.5,0.25,0.125]，为后续比较建立共同基础。
2. <strong>规则形式化</strong>：*We then formalized the explanation shown in Fig. 5b into the following computational model:* 把 DeepSeek-R1 的“先看正评多数，平局看最高有效性专家”写成分段公式。
3. <strong>连续松弛</strong>：*We computed the difference in log-likelihoods between Centaur and the DeepSeek-R1-discovered model… This process resulted in the following computational model:* 用 σ ∈ [0,1] 把两种启发式加权平均：

    $$
    \begin{aligned}
    &p(a=A\mid\mathbf{x}_A,\mathbf{x}_B,\text{SRM})\\
    &\quad\propto \exp\bigl(\beta\cdot(\sigma\,\mathbf{w}_{\text{TTB}}^\top\mathbf{x}_A\\
    &\qquad +(1-\sigma)\,\mathbf{w}_{\text{EW}}^\top\mathbf{x}_A)\bigr)
    \end{aligned}
    $$

    衔接动词 *were implemented by / We then formalized… into / computed… resulted in…* 让读者清楚每一步在做什么、为什么做。

## 6. 课堂演练：诊断并改写 Method 初稿

### Slide 18 · 课堂演练（Ask）

<strong>待诊断的学生初稿</strong>

> First, we use QLoRA to train Llama-70B on our dataset. The formula is Y = XW + αXL₁L₂. We trained it for 1 epoch and batch size is 32, learning rate is 0.00005. We also mask the loss of instruction tokens. Then we use one-sided t-tests to compare the results.

<strong>改写任务（限时 5 分钟）</strong>

- 修正时态：统一实验动作过去时，区分公式客观规律的现在时。
- 规范公式：用冒号引出方程，并以小写 *where* 界定关键符号。
- 补充理由：为 1 epoch、loss mask 与单尾 t 检验各补一句辩护。

### Slide 19 · 精修对照（Reveal）：学生初稿 vs. Nature 风格范本

| 原初稿核心问题 | Nature 风格精修范本 |
|---|---|
| 时态混乱：*use / trained / is / mask* 混用 | *Each adapter modifies the forward pass as follows: Y = XW + αXL₁L₂, where α controls the trade-off.* |
| 公式孤立：*The formula is* 生硬，缺 *where* 定义 | *We fine-tuned for one epoch (prolonged training led to overfitting), batch size 32, lr 0.00005.* |
| 缺少理由：未解释为何 1 epoch、mask 与单尾检验 | *We masked out non-response tokens, thereby ensuring focus on human behaviour.* |
| 句式零碎：连续简单句，缺乏逻辑连接 | *We used one-sided t-tests because our hypotheses were directional.* |

!!! note "逐句看改写逻辑"

    - 初稿 *we use QLoRA to train* → 过去时 *We fine-tuned*；初稿 *The formula is* → 完整引出句 *Each adapter modifies the forward pass as follows:* + 公式 + *where α controls the trade-off.*
    - *batch size is 32, learning rate is 0.00005* → 名词短语并列 *batch size 32, lr 0.00005*，避免多个 be 动词。
    - *We also mask the loss of instruction tokens.* → *We masked out non-response tokens, thereby ensuring focus on human behaviour.* 用 *thereby ensuring* 补上目的。
    - *Then we use one-sided t-tests to compare the results.* → *We used one-sided t-tests because our hypotheses were directional.* 用 *because* 补上统计选择理由。
    - 括号补充试错：*(prolonged training led to overfitting)* 解释为什么只训练 1 epoch。

### Slide 20 · 参考文献与原文出处 (Sources)

- Binz, M., Akata, E., Bethge, M., et al. (2025). A foundation model to predict and capture human cognition. *Nature*, 644, 1002–1009. <https://doi.org/10.1038/s41586-025-09215-4>
- Saeed, M. A., Eladl, A. A., Alhasnawi, B. N., et al. (2023). Energy management system in smart buildings based coalition game theory with fog platform and smart meter infrastructure. *Scientific Reports*, 13, 2023. <https://doi.org/10.1038/s41598-023-29209-4>
- Dettmers, T., Pagnoni, A., Holtzman, A., & Zettlemoyer, L. (2023). QLoRA: Efficient Finetuning of Quantized LLMs. *NeurIPS 2023*. <https://doi.org/10.52202/075280-0441>

## Method 写作方法总结

### 1. 从论文中定位 Method 的五个信息块

| 信息块 | 要回答的问题 | 常见英文信号 |
|---|---|---|
| 数据 / 材料 | 用了什么数据、多少、如何筛选/预处理？ | *We used…, The dataset comprises…, We collected…* |
| 模型 / 算法 | 方法的核心机制是什么？ | *We propose…, The model consists of…, is modeled as…* |
| 训练 / 实验设置 | 超参数、硬件、时长、划分数？ | *We fine-tuned for… epochs, batch size…, learning rate…* |
| 评价指标 / 基线 | 用什么指标、和谁比较？ | *We evaluated… using…, We compared… with…* |
| 验证 / 分析流程 | 如何检验、如何发现？ | *We conducted…, We computed…, This resulted in…* |

### 2. 拆解一段 Method 的组织顺序（拆解练习）

以 Lecture 10 Slide 19 的精修范本为例，按信息块排列：

1. <strong>模型机制</strong>：*Each adapter modifies the forward pass as follows: Y = XW + αXL₁L₂, where α controls the trade-off.*（公式 + where 定义）
2. <strong>训练设置</strong>：*We fine-tuned for one epoch (prolonged training led to overfitting), batch size 32, lr 0.00005.*（过去时 + 括号理由）
3. <strong>损失处理</strong>：*We masked out non-response tokens, thereby ensuring focus on human behaviour.*（做法 + 目的）
4. <strong>统计检验</strong>：*We used one-sided t-tests because our hypotheses were directional.*（做法 + 理由）

由此可总结 Method 段落的常见顺序：<strong>先说明方法机制（是什么）→ 再交代设置（怎么做）→ 最后说明评价/检验（如何判断）</strong>，每一步把“做法”与“理由”绑在一起。

### 3. 时态与语态的常见分工

| 场景 | 常用时态/语态 | 例 |
|---|---|---|
| 具体实验动作 | 一般过去时，主动优先 | *We fine-tuned the model for one epoch.* |
| 公式描述的客观关系 | 一般现在时 | *α controls the trade-off between the two.* |
| 标准预处理流程 | 过去时被动 | *The scans were preprocessed using fMRIPrep.* |
| 系统/模型的一般描述 | 现在时被动 | *The EMS is modeled as a coalition game.* |
| 方法与理由 | 过去时 + 目的/原因从句 | *We masked out…, thereby ensuring…; We used… because…* |

### 4. 公式写作四步法模板

```text
[完整英文句] as follows:
[主方程]
where [符号1] is …,
[符号2] is …, and [符号3] denotes …,
with [维度/范围].
[精度/实现]; for details, see [文献].
```

## 自测与解析（自拟练习）

以下练习为<strong>自拟练习（非课件原题）</strong>；答案折叠。

### 练习 1 · 修正时态与语态

改写下面两句：① *The model is trained on Psych-101 and we mask the loss for instructions.* ② *We use one-sided t-tests to compare the results.*

??? note "参考答案"

    ① *The model was trained on Psych-101, and we masked out the loss for instruction tokens.*（具体实验动作用过去时；若描述数据本身可用一般现在时 *Psych-101 contains…*）
    ② *We used one-sided t-tests because our hypotheses were directional.*（过去时 + 理由）

### 练习 2 · 公式引出与 where 定义

把下面零碎的初稿改写成规范的公式段落：

> The formula is Y = XW + αXL₁L₂. X is input, W is weight, L1 and L2 are low-rank matrices, α is a scalar.

??? note "参考答案"

    *Each low-rank adapter modifies the forward pass as follows: Y = XW + αXL₁L₂, where X is the input to the layer, W is the frozen base weight, L₁ and L₂ are low-rank matrices, and α is a scalar that controls the trade-off between the base transformation and the adapter.*（引出句 + 公式 + 小写 where 逐一定义）

### 练习 3 · 为方法选择补理由

为下列句子各补一个 *because / to avoid / thereby ensuring* 理由句：
1. *We trained for one epoch.*
2. *We masked out non-response tokens.*
3. *We used one-sided t-tests.*

??? note "参考答案（不唯一）"

    1. *We trained for one epoch (prolonged training led to overfitting).*
    2. *We masked out non-response tokens, thereby ensuring that the loss reflects human responses rather than task instructions.*
    3. *We used one-sided t-tests because our hypotheses were directional.*

### 练习 4 · 三篇论文的 Method 策略匹配

将下列特征匹配到 Centaur、QLoRA、Scientific Reports EMS：
A. Method 放在文末独立部分，公式精炼引用
B. 从零推导 6 个方程，突出方法原创性
C. 系统架构图 + 算法流程图 + 被动语态

??? note "答案"

    A → Centaur (Nature, 2025)；B → QLoRA (NeurIPS, 2023)；C → Scientific Reports EMS (2023)。

### 练习 5 · 判断公式该写多细

你的论文使用 QLoRA 微调一个已有的 70B 模型，主要贡献是发现一个新的认知现象。你会详细推导 NF4 与 Double Quantization 吗？为什么？

??? note "参考答案"

    不需要从零推导。应像 Centaur 一样只保留必要的接口公式（如低秩适配器如何修改前向传播、r=8 与可训练参数比例），把 QLoRA 底层推导外链原文（*For further details, please see [16].*），把篇幅留给数据、评估指标、基线与自身科学发现。<strong>本论文贡献在哪里，Method 就在哪里写细。</strong>

### 练习 6 · 拆解 Method 段落的组织顺序

阅读 QLoRA 精读页 §3 的开头段落，标出它包含哪些信息块（数据/模型/设置/指标/原理）及其顺序，并说明这样安排的好处。

??? note "参考答案"

    该段先给出总体目标（“QLoRA achieves high-fidelity 4-bit finetuning via two techniques…”），再列出两项技术（NF4、DQ）与 Paged Optimizers，随后说明存储/计算数据类型分离（4-bit 存储、BF16 计算），最后引出各组件的形式定义。顺序是“总体思路 → 关键技术 → 数据表示 → 形式定义”，好处是读者先建立高层框架，再进入公式细节。

## 重点词汇 · Key Vocabulary

| English | 中文 | 说明 / 搭配 |
|---|---|---|
| method / methodology | 方法 / 方法论 | Method section |
| reproducibility | 可复现性 | Method 写作的核心目标 |
| forward pass | 前向传播 | modify the forward pass |
| back-propagate | 反向传播 | back-propagate the loss |
| mask out | 屏蔽；掩码 | mask out non-response tokens |
| low-rank adapter (LoRA) | 低秩适配器 | low-rank adapters of rank r |
| quantization / dequantization | 量化 / 反量化 | 4-bit quantization |
| quantization constant / blocksize | 量化常数 / 块大小 | blocksize 64 |
| normal distribution | 正态分布 | zero-centered normal distribution |
| quantile | 分位数 | quantile quantization |
| information-theoretically optimal | 信息论意义上最优 | NF4 is information-theoretically optimal |
| outlier | 离群值 | outlier features |
| paged optimizer | 分页优化器 | NVIDIA unified memory |
| hyperparameter | 超参数 | learning rate, batch size |
| baseline | 基线 | compare with baselines |
| evaluation metric | 评价指标 | NLL, accuracy, AIC |
| negative log-likelihood (NLL) | 负对数似然 | averaged over responses |
| ablation | 消融实验 | ablation over LoRA layers |
| trade-off | 权衡 | α controls the trade-off |
| directional hypothesis | 方向性假设 | one-sided t-tests because hypotheses were directional |
| overfitting | 过拟合 | prolonged training led to overfitting |
| thereby ensuring | 从而保证 | thereby ensuring that… |
| for further details | 更多细节 | see [16] |
| algorithmic flowchart | 算法流程图 | multi-branch conditions |
| architecture diagram | 架构图 | system architecture |
| passive voice | 被动语态 | is modeled as |
| tense consistency | 时态一致 | past for experiments, present for equations |

## 相关页面

- [Lecture 9 主张与证据](09-claims-and-evidence.md)：图表描述、hedging 与 Results/Discussion 模板
- [Lecture 11 Writing the Discussion](11-discussion.md)：写完 Method 后如何讨论结果与文献
- [Lecture 12 Discussion II (Alignment)](12-discussion-alignment.md)：Gao et al. 案例分析
- [QLoRA 论文精读](../期末复习/01-qlora.md)：本讲案例一的完整 Method 与实验
- [Human Cognition 论文精读](../期末复习/02-human-cognition.md)：Centaur 的 Method 与科学发现
- [Parallel Control 论文精读](../期末复习/04-parallel-control.md)：系统建模与架构类论文的论证
- [期末复习讲义总览](../期末复习讲义.md)
