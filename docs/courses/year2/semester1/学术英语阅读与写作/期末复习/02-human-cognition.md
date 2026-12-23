---
title: 论文精读 · Human Cognition (Centaur)
comments: true
---

<style>
.md-typeset table:not([class]) td:first-child,
.md-typeset table:not([class]) th:first-child { white-space: normal; }
</style>

# A foundation model to predict and capture human cognition

<div class="lecture-hero">
<p class="lecture-hero__fr">Marcel Binz et al. · Nature 644, 1002–1009 (2025) · Centaur / Psych-101</p>
<p class="lecture-badge">FINAL · 论文精读</p>
<p class="lecture-hero__meta">DOI 10.1038/s41586-025-09215-4 · 22 页 PDF（正文 pp.1–8；Methods pp.9–10；Extended Data pp.11–18）</p>
</div>

!!! info "阅读说明"

    本地文件名「A foundation model to predict and capture.pdf」在末尾被截断；论文完整题名为 <em>A foundation model to predict and capture human cognition</em>。本页依据全文（含 Methods 与 Extended Data 图注）整理，数字与引文回查原文；标注“教学评述/自拟”的内容为本页补充。相关讲次：[Lecture 10 Method](../课程讲义/10-method.md)（本讲以此文为 Method 案例）、[Lecture 11 Writing the Discussion](../课程讲义/11-discussion.md)、[Lecture 12 Discussion II (Alignment)](../课程讲义/12-discussion-alignment.md)、[QLoRA 论文精读](01-qlora.md)（Centaur 用 QLoRA 微调）。

## 1. 论文档案

| 项目 | 内容 |
|---|---|
| 完整题名 | *A foundation model to predict and capture human cognition* |
| 作者 | Marcel Binz✉、Elif Akata、Matthias Bethge、Franziska Brändle、Fred Callaway、Julian Coda-Forno、Peter Dayan、Can Demircan、Maria K. Eckstein、Noémi Éltető、Thomas L. Griffiths、Susanne Haridi、Akshay K. Jagadish、Li Ji-An、Alexander Kipnis、Sreejan Kumar、Tobias Ludwig、Marvin Mathony、Marcelo Mattar、Alireza Modirshanechi、Surabhi S. Nath、Joshua C. Peterson、Milena Rmus、Evan M. Russek、Tankred Saanum、Johannes A. Schubert、Luca M. Schulze Buschoff、Nishad Singhi、Xin Sui、Mirko Thalmann、Fabian J. Theis、Vuong Truong、Vishaal Udandarao、Konstantinos Voudouris、Robert Wilson、Kristin Witte、Shuchen Wu、Dirk U. Wulff、Huadong Xiong、Eric Schulz（通讯作者：Marcel Binz） |
| 机构 | Institute for Human-Centered AI, Helmholtz Center, Munich；University of Tübingen；University of Oxford；Max Planck Institute for Biological Cybernetics 等 |
| 发表 | *Nature*, Vol. 644, 28 August 2025, pp. 1002–1009；Received 26 October 2024；Accepted 29 May 2025；Published online 2 July 2025；Open access |
| DOI | <https://doi.org/10.1038/s41586-025-09215-4> |
| 数据 / 模型 | Psych-101：<https://huggingface.co/datasets/marcelbinz/Psych-101>；Centaur：<https://huggingface.co/marcelbinz/Llama-3.1-Centaur-70B-adapter>；代码：<https://github.com/marcelbinz/Llama-3.1-Centaur-70B> |
| 论文类型 | 实证/计算建模论文（foundation model + 大规模行为预测 + 神经对齐 + 方法案例） |

## 2. 研究背景与问题

### 2.1 从 domain-specific 到 unified theory

论文开篇承认人类心智的惊人通用性（“The human mind is remarkably general”），但现有计算模型大多是 **domain-specific**：AlphaGo 只会下围棋，prospect theory 只解释选择而不解释学习、规划或探索（p.1）。作者引用 Newell (1990) 的目标：建立统一的认知理论；第一步是构建一个能在广泛情境中预测和模拟人类行为的计算模型。

### 2.2 研究问题

1. <strong>预测</strong>：在大规模人类行为数据上微调的 LLM（Centaur），能否比现有认知模型更好地预测留出参与者的行为？
2. <strong>泛化</strong>：它能否泛化到未见过的实验、修改后的故事外壳（cover story）、修改后的任务结构、甚至完全新的领域？
3. <strong>神经对齐</strong>：只训练预测行为，内部表征是否也会更接近人类神经活动？
4. <strong>科学发现</strong>：Psych-101 与 Centaur 能否帮助研究者发现可解释、可检验的认知模型？

!!! note "与 Lecture 10/11/12 的对应"

    本文是 Lecture 10 的“应用工具型 Method”案例（数据 → 模型微调 → 评估指标 → 基线 → 神经对齐 → 发现流程），也是 Lecture 11/12 讨论“如何与文献对话、如何写局限、如何预判批评”的范文。文中用 QLoRA 微调 Llama 3.1 70B，具体技术细节可对照 [QLoRA 论文精读](01-qlora.md)。

## 3. 数据与模型（Methods）

### 3.1 Psych-101

<span class="lecture-figure lecture-figure--wide"><img class="fig-raster" src="../../../../../../assets/images/lectures/academic-english/centaur/fig1.png" alt="Figure 1：Psych-101 实验示例与 Centaur QLoRA 架构"></span>

<p class="lecture-caption"><span class="caption-fr">Figure 1. Overview of Psych-101 and Centaur. a, Psych-101 comprises trial-by-trial data from 160 psychological experiments with 60,092 participants making 10,681,650 choices in total and involving 253,597,411 text tokens… b, Centaur is … obtained by adding low-rank adapters to a state-of-the-art language model and fine-tuning it on Psych-101.（p.2）</span><br>图 1：Psych-101 与 Centaur 概览。a，Psych-101 包含 160 个心理实验的逐试次数据，60,092 名参与者共做出 10,681,650 次选择，涉及 253,597,411 个文本 token；b，Centaur 通过在 Llama 3.1 70B 各线性层加入低秩适配器并在 Psych-101 上微调得到。</p>

- <strong>规模</strong>：160 个心理实验；60,092 名参与者；10,681,650 次选择；253,597,411 个文本 token（Fig. 1 caption）。
- <strong>领域</strong>：multi-armed bandits、decision-making、memory、supervised learning、Markov decision processes、miscellaneous 等（Fig. 1a）。
- <strong>构建方式</strong>：作者把每个实验逐试次转写为自然语言；每个 prompt 包含单个参与者完整 session 的试次历史；转写由作者人工完成（Methods, ‘Data collection’）。
- <strong>纳入标准</strong>：① 公开可得的 trial-level 数据；② 可在不明显丢失信息的情况下转写为文本；③ 覆盖广泛的领域。
- <strong>Prompt 原则</strong>：尽量贴近原实验指令；适当简化；最大 prompt 长度约 32,768 tokens。

### 3.2 模型与训练

- <strong>基座</strong>：Llama 3.1 70B（Meta AI 预训练的开源语言模型）。
- <strong>微调</strong>：QLoRA；在<strong>所有非嵌入层的线性层</strong>（self-attention 与 feedforward networks）加入 rank $r = 8$ 的低秩适配器；新增参数占基座模型的 <strong>0.15%</strong>；训练 <strong>1 epoch</strong>；标准 cross-entropy loss；<strong>只对 human responses 反传损失</strong>，mask 掉其他 token（“We only back-propagated the loss at human responses and masked out the loss for all other tokens.”）；约 <strong>5 天</strong> on 一个 A100 80GB GPU（Methods, ‘Fine-tuning procedure’）。
- <strong>超参数</strong>：effective batch size 32；learning rate 0.00005；weight decay 0.01；8-bit AdamW；前 100 步线性 warmup；使用 unsloth 实现。
- **Minitaur**：同一配方的较小版本（Llama 3.1 8B），在训练分布内接近 Centaur，但 OOD 泛化较弱（Extended Data Fig. 7）；用于无需特殊硬件（如 Google Colab 免费 GPU）的原型实验。
- <strong>评估指标</strong>：按响应平均的负对数似然（NLL）；多 token 响应先求和再跨响应平均；用单侧 t 检验检验 Centaur 是否优于竞争模型（因为假设有方向性，作者预先设定 Centaur 更好）；大样本下多重比较校正后结果仍显著（Methods, ‘Evaluation metric’）。
- <strong>基线</strong>：14 个领域特定的认知/统计模型（coverage 大多数实验），包括 generalized context model、prospect theory、各种 reinforcement learning 模型等（Methods；Extended Data Table 1）。

## 4. 结果与证据

### 4.1 留出参与者预测（held-out participants）

<span class="lecture-figure lecture-figure--wide"><img class="fig-raster" src="../../../../../../assets/images/lectures/academic-english/centaur/fig2.png" alt="Figure 2：Psych-101 拟合优度与三项开放环路模拟"></span>

<p class="lecture-caption"><span class="caption-fr">Figure 2. Goodness-of-fit on Psych-101. a, Difference in log-likelihood of Centaur and Llama relative to a domain-specific cognitive model for each experiment… b–d, Model simulations on the horizon task, two-step task, and a social prediction game.（p.3）</span><br>图 2：Psych-101 拟合优度与模拟。a，每实验中 Centaur（紫）与 Llama（粉）相对领域认知模型（灰线，0）的 Δ log-likelihood；b–d，horizon task、two-step task 与社会预测游戏中的模型模拟分布。</p>

- 每个实验按 90% 参与者训练、10% 留出测试；指标为响应平均 NLL。
- <strong>Centaur vs Llama</strong>：平均差异 0.14（Centaur NLL 0.44 vs Llama 0.58；单侧 t(1,985,732) = −144.22，P ≤ 0.0001；Cohen's d = 0.20）；微调<strong>总是</strong>改善拟合。
- <strong>Centaur vs 领域认知模型</strong>：平均差异 0.13（认知模型 NLL 0.56；t(1,985,732) = −127.58，P ≤ 0.0001；d = 0.18）；Centaur 在<strong>除一个实验外</strong>全部优于领域模型（Fig. 2a；Extended Data Table 1）。
- 注意：跨实验预测力差异很大（Centaur 0.49；Llama 0.47），作者如实报告了这种方差。
- 排除“任何微调都会更拟合人类”的解释：在非认知任务微调的 Llama 变体（Nemotron、Hermes、Reflection）都没有比基座模型更好地预测人类行为（Extended Data Fig. 2）。
- 噪声天花板分析：在两个可估计 ceiling 的数据集（choices13k 与 intertemporal choice）中，Centaur 甚至超过基于独立响应的传统 noise ceiling；作者解释是因为 Centaur 利用了上下文依赖模式；当强制独立预测时（后缀 “ind.”），Centaur 与领域模型相当、约为 ceiling 的一半（Extended Data Fig. 3）。这是“高拟合不等于魔法”的诚实补充。

### 4.2 开放环路模拟（open-loop / falsification）

- **Horizon task**：Centaur（mean 54.12，s.d. 2.89）与人类（mean 52.78，s.d. 2.90）表现相当；等价检验（two one-sided t-tests, ±3 分 margin）P = 0.02；Centaur 也表现出类似的不确定性引导的定向探索（Fig. 2b）。
- **Two-step task**：Centaur 与人类一样产生纯 model-free、纯 model-based 及混合轨迹（Fig. 2c 的双峰分布）。
- **Social prediction game**：Centaur 准确预测人类反应（64%），但难以预测人工代理（35%；t(230) = 20.32，P ≤ 0.0001；Fig. 2d）——说明它不是通用“预测任何智能体”，而是更像人。

### 4.3 分布外泛化（OOD）

<span class="lecture-figure lecture-figure--wide"><img class="fig-raster" src="../../../../../../assets/images/lectures/academic-english/centaur/fig3.png" alt="Figure 3：修改封面故事、修改任务结构与全新领域的分布外评估"></span>

<p class="lecture-caption"><span class="caption-fr">Figure 3. Evaluation in different held-out settings. a, Negative log-likelihoods averaged over responses (n = 9,702) for the two-step task with a modified cover story. b, … three-armed bandit experiment (n = 510,154). c, … logical reasoning (n = 99,204). Centaur outperforms both Llama and domain-specific cognitive models…（p.4）</span><br>图 3：不同留出设置的评估。a，修改封面故事（magic-carpet）的两步任务；b，三臂老虎机（Maggie's farm）；c，基于 LSAT 的逻辑推理任务（无领域模型，标 N/A）。误差棒为 s.e.m.，随机猜测线为虚线。</p>

| 设置 | 与训练集关系 | Centaur NLL | Llama NLL | 领域模型 NLL | 统计检验（Centaur vs Llama / 领域模型） |
|---|---|---|---|---|---|
| Modified cover story（magic-carpet two-step，n=9,702） | 故事外壳未出现；结构相同 | **0.51** | 0.63 | 0.61 | t(9,701) = −24.7 / −20.7，P ≤ 0.0001 |
| Modified problem structure（Maggie's farm 三臂 bandit，n=510,154） | 三臂结构未出现 | **0.42** | 0.62 | 0.98 | t(510,153) = −204.2 / −559.8，P ≤ 0.0001 |
| Entirely new domain（逻辑推理 LSAT，n=99,204） | 训练集故意排除逻辑推理 | **1.65** | 1.92 | N/A | t(198,406) = −50.39，P ≤ 0.0001；d = 0.23 |

- 逻辑推理任务未与领域模型比较，作者说明原因：很难从没有任何相关问题的训练数据构造有意义的迁移模型（p.5）。
- 另外 6 个 OOD 范式（moral decision-making、economic games、naturalistic category learning、naturalistic reward learning、behavioural propensities、deep sequential decision task）整体上 Centaur 仍优于基线，但 Extended Data Fig. 4 的 deep sequential decision task 差异不显著（t(6092) = −1.06，p = 0.144）——阅读时要看到这一例外，不能只记“全部显著”。
- <strong>反应时预测</strong>：从 Psych-101 子集提取近 4,000,000 个反应时，按 Hick's law 用 log RT 对 log response entropy 做线性混合模型：Centaur 的 conditional $R^2$ = 0.87，高于 Llama 0.75（log BF = 53,773.5）与认知模型 0.77（log BF = 14,995.5）（p.5）。
- <strong>其他基准</strong>：metabench 性能保持（部分提升，如 TruthfulQA z = 2.312，p = 0.021；Extended Data Fig. 5a）；CogBench 的十项行为指标向人类偏移（Fig. 4a；Extended Data Fig. 5c）。

### 4.4 神经对齐

<span class="lecture-figure lecture-figure--wide"><img class="fig-raster" src="../../../../../../assets/images/lectures/academic-english/centaur/fig4.png" alt="Figure 4：CogBench 行为嵌入与 fMRI 神经对齐"></span>

<p class="lecture-caption"><span class="caption-fr">Figure 4. Human alignment. a, Multidimensional scaling embedding of the ten behavioural metrics in CogBench for different models. b, Pearson correlation coefficients indicating how well human neural activity in the two-step task can be decoded using Centaur's internal representations extracted from different layers. c, … in a sentence-reading task…（p.5）</span><br>图 4：人类对齐。a，CogBench 十项行为指标的多维尺度嵌入；b，two-step task fMRI（n = 11,374）中各层表征解码神经活动的 Pearson 相关；c，句子阅读任务（5 名参与者 × 1,000 句）的神经预测，峰值约在 layer 20，虚线上方为 noise ceiling。</p>

- **Two-step task fMRI**（原文 p.5；Methods ‘Neural alignment’）：94 名参与者各做 300 次选择；magic-carpet 或 abstract cover story（均不在训练集）；提取模型 residual stream 在每次选择前与反馈后的表征；以 Schaefer atlas 划分 100 个 ROI，fMRIPrep 24.0 预处理，PCA 保留 95% 方差；对每位参与者/每个 ROI 用 ridge regression 预测聚集后的神经活动。
- 结果：Centaur 在各层预测神经活动均优于 Llama（所有 pairwise one-sided t-tests，P ≤ 0.001）；传统认知模型表征表现大幅下降（Fig. 4b 虚线）。作者强调这种分析“possible only because of the expressivity of Centaur's representations”。
- <strong>Sentence-reading fMRI</strong>（p.6）：5 名参与者被动阅读 1,000 个简单句（20 runs，2 sessions）；预测语言网络聚集活动；峰值约 layer 20；对 Centaur 与 Llama 的相关差异做 inverse-weighted meta-analysis，合并各层后显著（β = 0.007，95% CI [0.0002, 0.013]，P = 0.045），但<strong>任何单独一层都不显著</strong>。这是一个典型的“整体显著、单层不显著”的边界，写作与阅读时都要准确表述。

### 4.5 模型引导的科学发现

<span class="lecture-figure lecture-figure--wide"><img class="fig-raster" src="../../../../../../assets/images/lectures/academic-english/centaur/fig5.png" alt="Figure 5：模型引导科学发现的三阶段"></span>

<p class="lecture-caption"><span class="caption-fr">Figure 5. Model-guided scientific discovery. a, Models considered in the original study. b, We asked DeepSeek-R1 to generate an explanation for the human responses and formalized the resulting verbal strategy into a formal computational model. c, We refined this model through scientific regret minimization using Centaur as a reference model…（p.6）</span><br>图 5：模型引导的科学发现。a，原始研究的三个模型（weighted-additive、equal weighting、take-the-best）；b，把 DeepSeek-R1 的文字解释形式化为分段模型（AIC = 181.7）；c，用 Centaur 做 reference 的 scientific regret minimization 改进为连续加权模型（AIC = 71.7，与 Centaur 72.5 相当）。</p>

1. <strong>任务</strong>：multi-attribute decision-making（两名产品、四项专家评分，专家 validity 分别为 90%、80%、70%、60%；参与者二选一）。
2. <strong>DeepSeek-R1 解释</strong>：先比较正评（1s）的多数；若平局，则看最高 validity 专家的评分来破平。作者认为这是两种已知启发式（take-the-best 与 equal weighting）的新组合。
3. <strong>形式化</strong>：把该文字策略写成条件模型，AIC = 181.7，仍落后 Centaur 的 72.5。
4. **Scientific regret minimization**：找 Centaur 预测得好但新模型预测不了的 10 个分歧样本；发现这些样本中参与者选择了总体正评更少、但最高 validity 专家给正评的选项；于是把“硬切换”改为两策略的加权平均（权重 σ ∈ [0,1]）。
5. <strong>结果</strong>：新模型 AIC = 71.7，与 Centaur 72.5 相当且仍可解释；group-level model selection 的 protected exceedance probability P = 0.83；与原始研究的模型比较结论相反，表明人们依赖启发式组合而非单一 weighted-additive 策略。

## 5. 讨论、贡献与局限

### 5.1 作者总结的贡献（Discussion, p.7）

- 提出 Centaur：在 Psych-101 上微调 LLM 得到的认知基础模型；能预测留出参与者、泛化到新故事/结构/领域、并提升神经对齐。
- 提供 Psych-101 数据集与一套可复制的分析流程（行为拟合、OOD、神经对齐、model-guided discovery）。
- 展示 Centaur 与 Psych-101 可作为自动化认知科学（automated cognitive science）与 in silico 实验原型设计的工具。

### 5.2 作者自述局限（Discussion, p.7；Conclusion, p.7）

- <strong>领域覆盖</strong>：Psych-101 目前主要集中学习与决策，计划纳入心理语言学、社会心理学、经济博弈等。
- <strong>个体差异</strong>：缺少个体信息（年龄、人格、社会经济地位）；理想情况是把这些信息放进 prompt 以捕捉个体差异。
- <strong>WEIRD 偏差</strong>：虽然已纳入一些跨文化与元研究 [52–55]，当前版本仍有强烈的 Western, educated, industrialized, rich and democratic (WEIRD) 样本偏差 [56]。
- <strong>纯文本选择偏差</strong>：自然语言格式虽然能表达大量实验范式，但对无法用自然语言表达的实验存在选择偏差；长期目标应转向多模态数据格式 [59]。
- <strong>仍是预测模型</strong>：Centaur 是基础模型/预测模型，不是统一的认知理论；下一步是把 domain-general model 转化为 unified theory of human cognition [2]。
- <strong>教学评述</strong>：① 模型对“人类行为”的拟合指标以 NLL 为主，与认知科学常用于检验机制的模型比较（如 AIC/BIC、参数可解释性）目标不完全相同；② 神经对齐是预测性（ridge regression），不是机制性证明；③ 神经对齐效应量（sentence-reading 合并 β = 0.007）虽统计显著但较小，且按层不显著；④ 数据污染虽用 LogProber 检查未发现证据，但 70B 基座的预训练数据规模仍带来潜在污染担忧（作者做了检查，这一点值得肯定）。

### 5.3 论证与写作的亮点

- <strong>预判批评</strong>：Conclusion 引用 Vere 的 “attack of the killer bees” 比喻，承认认知科学界可能抵制新模型，然后用 “cognitive decathlon”（10 个实验的严格评测框架）说明 Centaur 相当于参加了 16 个这样的十项全能并“consistently won”（p.7）。
- <strong>让步 + 局限的写法</strong>：*Finally, although we have already included some cross-cultural and meta-studies [52–55], the current iteration still has a strong bias towards a Western, educated, industrialized, rich and democratic (WEIRD) population [56].*（p.7）
- <strong>坦诚试错</strong>：Methods 中括号注明 *(we experimented with prolonged training but found that this led to overfitting)*（p.9）。

## 6. 关键段落精读

### 段落 1 · Introduction（p.1）：从领域到统一的论证

> “If we want to understand the human mind in its entirety, we must move from domain-specific theories to an integrated one. … An important step towards a unified theory of cognition is to build a computational model that can predict and simulate human behaviour in any domain.”

<strong>中文翻译</strong>：如果我们想完整理解人类心智，就必须从领域特定的理论走向整合的理论。……迈向认知统一理论的重要一步，是构建一个能在任何领域预测和模拟人类行为的计算模型。

<strong>写作功能与语法分析</strong>：

- *If we want to…, we must move from A to B.* 用条件句提出领域转向的必要性；*An important step towards X is to…* 把宏大目标拆成可操作的第一步，为 Centaur 定位。
- 这是典型的“<strong>gap → step</strong>”论证：先承认现有模型 domain-specific 的局限（AlphaGo、prospect theory 例子），再提出 foundation model 作为一步。对应 Lecture 11 的 Frame a Gap。

### 段落 2 · Methods ‘Fine-tuning procedure’（p.9）：方法选择与理由

> “We fine-tuned the model for one epoch on the entire dataset using a standard cross-entropy loss (we experimented with prolonged training but found that this led to overfitting). We only back-propagated the loss at human responses and masked out the loss for all other tokens.”

<strong>中文翻译</strong>：我们在整个数据集上以标准交叉熵损失微调模型 1 个 epoch（我们尝试过延长训练，但发现会导致过拟合）。我们只在人类响应处反向传播损失，并 mask 掉所有其他 token 的损失。

<strong>写作功能与语法分析</strong>：

- 过去时 *fine-tuned / experimented / found / back-propagated / masked out* 对应具体实验动作；*using a standard cross-entropy loss* 交代评价/损失选择。
- 括号中的试错信息 *(we experimented with prolonged training but found that this led to overfitting)* 是 Lecture 10 所说的“坦诚试错”：既解释为什么只训 1 epoch，也让读者看到选择背后的经验证据。
- *We only back-propagated the loss at human responses and masked out the loss for all other tokens* 用 *only* 与 *masked out* 强调训练目标只针对人类行为；若改成被动 *The loss was masked…* 也可以，但主动 *We* 更明确责任。可迁移句式：*We only [did X] and [did Y], thereby ensuring [Z].*

### 段落 3 · Discussion（p.7）：让步 + 局限

> “Finally, although we have already included some cross-cultural and meta-studies [52–55], the current iteration still has a strong bias towards a Western, educated, industrialized, rich and democratic (WEIRD) population [56].”

<strong>中文翻译</strong>：最后，尽管我们已经纳入了一些跨文化与元研究 [52–55]，当前版本仍然对西方、受过教育、工业化、富裕和民主（WEIRD）人群有强烈偏差 [56]。

<strong>写作功能与语法分析</strong>：

- *although* 引导让步状语从句，先表明作者已经做出的努力（included some cross-cultural and meta-studies），再在主句用 *still has a strong bias towards…* 直接点出局限；*current iteration* 限定这是“当前版本”的问题，暗示未来会改进。
- 引用 [56] 是 Henrich et al. (2010) 的 WEIRD 概念来源，让局限有权威依据而非泛泛而谈。写作上对应 Lecture 11/12 的 Pattern A: Concession + Limitation。

### 段落 4 · Conclusion（p.7）：预判批评 + 数据回应

> “This could lead to an ‘attack of the killer bees’, in which researchers in more-conventional fields would fiercely critique or reject the new model to defend their established approaches. To mitigate these concerns, the concept of a cognitive decathlon was proposed… In the current work, we applied Centaur to the equivalent of 16 such cognitive decathlons, in which it was tested against numerous established models and consistently won every competition.”

<strong>中文翻译</strong>：这可能导致“杀手蜂的攻击”——更传统领域的研究者会激烈批评或拒绝新模型，以捍卫既有方法。为缓解这些担忧，有人提出了“认知十项全能”的概念……在本研究中，我们把 Centaur 应用于相当于 16 个这样的认知十项全能的评测，与众多成熟模型竞争，并在每场竞赛中持续获胜。

<strong>写作功能与语法分析</strong>：

- *This could lead to…* 用引号引用批评者的比喻（Vere, 1992），先替对方把担忧说出来；*To mitigate these concerns, … was proposed* 引入评测框架；*we applied Centaur to… and consistently won* 用具体数据回应。
- *consistently won every competition* 语气较强，但有 “equivalent of 16 such cognitive decathlons” 的具体事实支撑；引言与 Discussion 中其他强 claim 也被 Limitations 部分限定。可迁移结构：*This could lead to [objection]. To mitigate these concerns, [framework] was proposed. We applied [method] to [scale], and [result].*

## 7. 学术词汇、搭配与句型

| English | 音标 / POS | 中文 | 搭配 / 例句 |
|---|---|---|---|
| foundation model | n. phr. | 基础模型 | a foundation model of human cognition |
| unified theory of cognition | n. phr. | 认知统一理论 | Newell's unified theories of cognition |
| domain-specific / domain-general | adj. | 领域特定的 / 领域通用的 | domain-specific models; a domain-general model |
| trial-by-trial | adj. | 逐试次的 | trial-by-trial data |
| cover story | n. phr. | 封面故事；实验情境包装 | modified cover story; magic-carpet cover story |
| out-of-distribution (OOD) | adj./n. | 分布外 | OOD generalization; six more OOD paradigms |
| held-out | adj. | 留出的 | held-out participants / experiments |
| goodness-of-fit | n. | 拟合优度 | goodness-of-fit to human responses |
| negative log-likelihood (NLL) | n. phr. | 负对数似然 | NLL averaged over responses |
| noise ceiling | n. phr. | 噪声天花板 | noise ceiling analysis |
| open-loop | adj./adv. | 开环的 | open-loop simulation; feeding its own responses back |
| falsification | n. | 证伪 | model falsification |
| generalization | n. | 泛化 | several levels of generalization |
| low-rank adapter | n. phr. | 低秩适配器 | low-rank adapters of rank r = 8 |
| residual stream | n. phr. | 残差流 | extract recordings from models' residual stream |
| region of interest (ROI) | n. phr. | 感兴趣区 | 100 cortical and subcortical ROIs |
| BOLD | n. | 血氧水平依赖信号 | blood-oxygen-level-dependent (BOLD) |
| ridge regression | n. phr. | 岭回归 | regularized linear regression (ridge regression) |
| meta-analysis | n. | 元分析 | inverse-weighted meta-analysis |
| scientific regret minimization | n. phr. | 科学遗憾最小化 | uses a black-box predictive model as a reference |
| Akaike information criterion (AIC) | n. phr. | 赤池信息准则 | AIC = 71.7; AIC = 72.5 |
| heuristic | n. | 启发式 | interpretable heuristic model |
| protected exceedance probability | n. phr. | 保护性超越概率 | P = 0.83 |
| WEIRD | adj./n. | 西方、受教育、工业化、富裕、民主的 | WEIRD population bias |
| selection bias | n. phr. | 选择偏差 | text-only selection bias |
| in silico | adv./adj. | 计算机模拟的 | in silico prototyping of experimental studies |
| automate / automated | v./adj. | 自动化 | automated cognitive science |
| causal / correlation | n./adj. | 因果 / 相关 | correlation does not imply causation |

<strong>可套用句型：</strong>

1. *Establishing [big goal] has been an important goal in [field]. A first step towards such a theory is to create a computational model that can [capability].*
2. *We derived [MODEL] by fine-tuning [BASE] on [DATASET].*
3. *We only back-propagated the loss at [X] and masked out the loss for all other tokens, thereby ensuring that [Y].*
4. *Although we have already included [effort], the current iteration still has a strong bias towards [population].*
5. *This could lead to [objection]. To mitigate these concerns, [framework] was proposed… we applied [MODEL] to [scale] and [result].*
6. *We acknowledge that caution is needed when interpreting these results…*

## 8. 写作技巧与 Lecture 9–12 的对应

| 讲次 | 在 Centaur 中的体现 | 观察 |
|---|---|---|
| [Lecture 9](../课程讲义/09-claims-and-evidence.md) | Results 用 NLL、t、P、Cohen's d 等精确指标报告结果；Discussion 用 *suggests, may, appears* 等 hedge；“This could lead to…” 预判批评 | 结果段客观、紧凑；主张段有证据与限定 |
| [Lecture 9](../课程讲义/09-claims-and-evidence.md) 图表 | Fig. 1 方法+数据总览；Fig. 2 拟合与模拟；Fig. 3 OOD；Fig. 4 神经对齐；Fig. 5 科学发现流程 | 每张图自带完整图注（图注说明子图、n、统计检验与意义） |
| [Lecture 10](../课程讲义/10-method.md) | Method 布局：数据（Psych-101）→ 微调（QLoRA, r=8, 1 epoch）→ 指标（NLL, one-sided t）→ 基线（14 个认知模型）→ 神经对齐（fMRIPrep 24.0, 100 ROIs）→ 发现流程 | 应用工具型论文：公式精炼、工具外链 QLoRA [16]，把篇幅留给数据与科学发现 |
| Lecture 10 公式四步法 | Methods 中的 QLoRA 前向公式：*Each low-rank adapter modifies the forward pass as follows: Y = XW + αXL₁L₂, where…* | 引出句 + 公式 + 小写 where 定义；计算用 half-precision，细节外链 [16] |
| [Lecture 11](../课程讲义/11-discussion.md) | Discussion 结构：总结结果 → 更广应用 → 未来方向 → 局限 → 预判批评与综合；每段对应 Results | 局限具体（WEIRD、text-only、个体差异），并转成未来方向 |
| [Lecture 12](../课程讲义/12-discussion-alignment.md) | Centaur 是 Lecture 12 的 Case Study 1：讨论结构表、如何与文献互动、Pattern A/B | 注意 Lecture 12 把 Centaur 作为“如何写 Discussion 与局限”的范例，而不是 Alignment 实证案例 |
| 与 QLoRA 对读 | QLoRA 是方法论文（从零推导、自建基准）；Centaur 是应用/发现论文（用 QLoRA 当工具，重点在行为预测与神经对齐） | 同一技术在不同论文中的 Method 详略与证据类型完全不同 |

## 9. 自测与解析（自拟练习）

以下题目为<strong>自拟练习（非论文原题）</strong>；答案折叠。

### 练习 1 · 核心数字

1. Psych-101 包含多少个实验、多少名参与者、多少次选择、多少个文本 token？
2. Centaur 用哪个基座模型？用了什么微调方法？新增参数占比多少？
3. 在留出参与者上，Centaur 与 Llama、领域认知模型的平均 NLL 分别是多少？
4. Fig. 3 三个 OOD 设置中 Centaur、Llama、领域模型的 NLL 各是多少？
5. 模型引导科学发现中，DeepSeek-R1 模型、Centaur、最终 SRM 模型的 AIC 分别是多少？

??? note "参考答案"

    1. <strong>160 个实验；60,092 名参与者；10,681,650 次选择；253,597,411 个文本 token</strong>。
    2. <strong>Llama 3.1 70B；QLoRA（rank r=8，加在所有非嵌入线性层）；新增参数 0.15%</strong>。
    3. Centaur <strong>0.44</strong>；Llama <strong>0.58</strong>；领域认知模型 <strong>0.56</strong>（差值分别 0.14、0.13，P ≤ 0.0001）。
    4. Modified cover story：<strong>0.51 / 0.63 / 0.61</strong>；Maggie's farm：<strong>0.42 / 0.62 / 0.98</strong>；逻辑推理：<strong>1.65 / 1.92 / N/A</strong>。
    5. DeepSeek-R1 发现模型 <strong>181.7</strong>；Centaur <strong>72.5</strong>；最终 SRM 模型 <strong>71.7</strong>（P = 0.83）。

### 练习 2 · 概念辨析

1. Centaur 是“统一的认知理论”吗？
2. Centaur 的神经对齐分析能证明它的表征机制和人脑相同吗？
3. 为什么 Centaur 在 sentence-reading fMRI 中“合并各层显著、单层不显著”很重要？

??? note "参考答案"

    1. <strong>不是</strong>。作者说 Centaur 是预测性的 foundation model / 基础模型，是迈向 unified theory 的一步；它预测行为但不自动解释机制。
    2. <strong>不能</strong>。神经对齐是用 ridge regression 从模型表征预测神经活动的相关性；它说明表征包含与神经活动可预测对应的信息，不是机制等价或因果证明。
    3. 它提醒读者不能把统计显著当作强效应：meta-analysis 合并层后 β = 0.007（95% CI [0.0002, 0.013]，P = 0.045），但单独任何一层都不显著；写作时应准确写“pooling across layers 显著”，而不是“每一层都显著”。

### 练习 3 · 方法理解

为什么作者要 mask 掉非人类响应 token 的损失？如果只在人类响应上训练，评估时又如何计算 NLL？

??? note "参考答案"

    Mask 非响应 token 的损失，是为了让模型专注于预测人类行为（选择/响应），而不是学习补全实验指令。评估时 NLL 也是按响应平均：多 token 响应先对响应内 token 求和，再跨响应平均（Methods, ‘Evaluation metric’）。这让训练目标与评估指标一致。

### 练习 4 · 局限与写法

从原文找出至少 3 个作者自述的局限，并说明各自对应的“未来方向”句式。

??? note "参考答案"

    - WEIRD 偏差：*although we have already included some cross-cultural and meta-studies, the current iteration still has a strong bias towards a WEIRD population* → 未来纳入更多跨文化数据。
    - 个体差异缺失：*Experiments with information about individual differences are another source of neglected data…* → 把年龄、人格、社会经济地位放进 prompt。
    - 纯文本选择偏差：*the natural-language format… introduces a selection bias against experiments that cannot be expressed in natural language. The long-term objective should therefore be to move towards a multimodal data format.* → 多模态数据。
    - 领域偏重：当前主要集中在学习与决策 → 未来纳入心理语言学、社会心理学、经济博弈。

### 练习 5 · 与 QLoRA 对读

填表比较 QLoRA 与 Centaur 的研究目标、方法定位、证据类型与主要局限。

??? note "参考答案（要点）"

    | 维度 | QLoRA | Centaur |
    |---|---|---|
    | 研究目标 | 提出高效 4-bit 微调方法 | 构建预测人类认知的基础模型 |
    | 方法定位 | 原创方法，从零推导 NF4/DQ/Paged 与公式 | 用 QLoRA 作为工具（r=8、1 epoch、mask 响应 token），重点在数据、评估与发现 |
    | 证据 | 学术基准（GLUE/T5/MMLU）、Vicuna/OA、Elo、人评 vs GPT-4、定性案例分析 | held-out 参与者、开放环路模拟、OOD 三种设置、fMRI 神经对齐、模型引导发现 |
    | 主要局限 | 未证明 33B/65B 追平 16-bit 全量；基准有限；Responsible AI 评估有限；GPT-4 评估偏差 | WEIRD 偏差；纯文本选择偏差；个体差异缺失；领域偏重；预测模型≠理论；神经对齐效应小、非机制证明 |

### 练习 6 · 写作功能分析

为什么作者在 Conclusion 引用 “attack of the killer bees” 并提到 cognitive decathlon？这体现了 Lecture 11/12 的什么写作策略？

??? note "参考答案"

    作者预判传统认知科学界可能批评/抵制新模型，先把对方担忧用生动比喻说出来（*This could lead to an “attack of the killer bees”*），然后提出 cognitive decathlon 评测框架，并用“相当于 16 个 cognitive decathlon 且持续获胜”的具体证据回应。这对应 Lecture 11/12 的 <strong>Anticipate Critique + Answer with Data</strong> 以及“先 steelman 对方立场再回应”的策略，比直接宣称“我们的模型很厉害”更有说服力。

### 练习 7 · 改写练习

将下面的草稿改写为带让步、hedge 和具体未来方向的学术局限段：

> Our model only tested Western college students and text experiments, so it is limited. More research is needed.

??? note "参考答案（不唯一）"

    *Although Psych-101 covers a broad range of learning and decision-making paradigms, the current iteration still has a strong bias towards a Western, educated, industrialized, rich and democratic (WEIRD) population and relies on text-only experiments that cannot capture non-verbal tasks. Future work should incorporate cross-cultural samples, individual-difference information, and multimodal data formats to test whether Centaur's predictions generalize beyond these boundaries.*（具体点出 WEIRD、text-only，并给出三类具体未来方向，避免空泛的 more research is needed。）

## 10. 来源与延伸阅读

- Binz, M., Akata, E., Bethge, M., et al. (2025). A foundation model to predict and capture human cognition. *Nature*, 644, 1002–1009. <https://doi.org/10.1038/s41586-025-09215-4>
- 数据集：<https://huggingface.co/datasets/marcelbinz/Psych-101>；模型：<https://huggingface.co/marcelbinz/Llama-3.1-Centaur-70B-adapter>；代码：<https://github.com/marcelbinz/Llama-3.1-Centaur-70B>
- 相关课程页面：[Lecture 9 主张与证据](../课程讲义/09-claims-and-evidence.md)、[Lecture 10 Method](../课程讲义/10-method.md)、[Lecture 11 Writing the Discussion](../课程讲义/11-discussion.md)、[Lecture 12 Discussion II (Alignment)](../课程讲义/12-discussion-alignment.md)、[QLoRA 论文精读](01-qlora.md)、[Brain Alignment 论文精读](03-brain-alignment.md)、[期末复习讲义总览](../期末复习讲义.md)。
- 说明：本篇为课程论文导读，原论文版权归作者所有；页面仅摘引必要段落与图表用于教学，原始 PDF 未上传。
