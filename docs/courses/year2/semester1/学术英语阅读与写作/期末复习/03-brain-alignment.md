---
title: 论文精读 · Brain Alignment
comments: true
---

<style>
.md-typeset table:not([class]) td:first-child,
.md-typeset table:not([class]) th:first-child { white-space: normal; }
</style>

# Increasing alignment of large language models with language processing in the human brain

<div class="lecture-hero">
<p class="lecture-hero__fr">Changjiang Gao, Zhengwu Ma, Jiajun Chen, Ping Li, Shujian Huang, Jixing Li · Nature Computational Science 5, 1080–1090 (2025)</p>
<p class="lecture-badge">FINAL · 论文精读</p>
<p class="lecture-hero__meta">DOI 10.1038/s43588-025-00863-0 · published online 16 Sep 2025 · 15 页 PDF（正文 pp.1080–1090）</p>
</div>

!!! info "阅读说明"

    本页依据论文全文（正文、Methods 与参考文献）整理，并核对 Lecture 11/12 对本文的引用。本文是 Lecture 12 的 Alignment 案例，也是 Lecture 11 的 Case Study 2；课件中的 “alignment” 均指本文定义的 <strong>model–brain alignment</strong>，不是 AI 安全意义上的 alignment。数字、统计量与引文回查原文；标为“教学评述/自拟”的为本页补充。

## 1. 论文档案

| 项目 | 内容 |
|---|---|
| 完整题名 | *Increasing alignment of large language models with language processing in the human brain* |
| 作者 | Changjiang Gao¹²⁴、Zhengwu Ma¹⁴、Jiajun Chen²、Ping Li³、Shujian Huang²⁵、Jixing Li¹⁴⁵（⁴共同一作：Changjiang Gao, Zhengwu Ma, Jixing Li；⁵共同通讯：Shujian Huang, Jixing Li） |
| 机构 | ¹Department of Linguistics and Translation, City University of Hong Kong；²Department of Computer Science and Technology, Nanjing University；³Department of Language Science and Technology, The Hong Kong Polytechnic University |
| 发表 | *Nature Computational Science*, Volume 5, November 2025, pp. 1080–1090；Received 20 September 2024；Accepted 7 August 2025；Published online 16 September 2025；Open access (CC BY-NC-ND 4.0) |
| DOI | <https://doi.org/10.1038/s43588-025-00863-0> |
| 数据 / 代码 | Reading Brain dataset：<https://openneuro.org/datasets/ds003974/versions/3.0.0>；听力/理解 fMRI：<https://openneuro.org/datasets/ds005345>；代码与 attention matrices：<https://github.com/RiverGao/scaling_finetuning>；Zenodo：<https://zenodo.org/records/15788717> |
| 论文类型 | 实证/计算神经科学论文（大规模模型比较 + 行为与神经对齐） |

## 2. 研究背景与问题

### 2.1 领域争论

- 自回归 Transformer 被用于语言认知神经科学：词在上下文中的概率与自然聆听时的脑活动相关，提示语言模型与人脑共享某些计算原则（如 next-word prediction）（p.1080 引言）。
- 早期研究多用较小模型（GPT-2、BERT），而新 LLM（GPT-4、LLaMA）在参数、数据、算力上大得多，遵循 NLP 的 power-law scaling。
- <strong>争议</strong>：一方面，较大模型在语言理解中与人类脑活动相关性更强（Antonello et al. [20]、Hong et al. [21]）；另一方面，较大模型训练数据巨大、可访问数千词上下文，远超人类能力，其作为认知模型的有效性受到质疑：Oh & Schuler [22] 发现更大模型的 surprisal 与阅读时间对齐更差；Kuribayashi et al. [23, 25] 指出最低 perplexity 不一定是最好的认知模型、限制上下文反而让模型更像人。
- <strong>另一因素</strong>：instruction tuning（如 RLHF、reasoning LLMs 如 DeepSeek-R1）在 NLP 任务上提升明显，但尚不清楚它对 brain encoding 表现的影响。

### 2.2 研究问题

> Does scaling (124M to 65B) or instruction tuning (Alpaca, Vicuna, Gemma, Mistral) better align LLMs with human eye-tracking (n = 51) and fMRI (n = 50) during naturalistic reading?（Lecture 11/12 概括）

即：在自然阅读范式中，是<strong>模型规模扩展（scaling）</strong>还是<strong>指令微调（instruction tuning）</strong>更能提升 LLM 与人类眼动和 fMRI 的对齐？此外还考察模型注意力对指令与 trivial patterns 的敏感性，以及结果在中文听书与理解题 fMRI 上的泛化。

## 3. 核心概念：什么是本文的 “alignment”？

!!! info "定义（务必区分）"

    本文的 <strong>model–brain alignment</strong>（模型—大脑对齐）指：用模型内部的自注意力矩阵（self-attention matrices）通过 ridge regression 预测人类在阅读时的<strong>回归眼动（regressive saccades）</strong>与<strong>全脑 fMRI BOLD 活动</strong>的拟合程度；以 normalized $R^2$（眼动）与 normalized Pearson $r$（fMRI）衡量。它衡量的是<strong>预测性对齐</strong>（predictive alignment），不是 AI safety 的“模型符合人类价值观”，也不是“模型与人脑使用相同计算机制”的因果证明。

### 3.1 测量方式

| 指标 | 定义 | 计算/注意点 |
|---|---|---|
| **Regressive eye saccades** | 阅读时眼球从后面词返回前面词的回归眼动；构建 $n_{word}\times n_{word}$ 矩阵，取 lower triangle（回归眼动部分） | 不包含 forward saccades：模型是单向的，且回归眼动携带更多阅读信息（重新访问前文以理解当前词） |
| **Attention matrix** | 每层每个 attention head 的注意力权重矩阵；取 lower triangle（不含对角线）并 flatten | 所有句子拼接后为 7,388 × $N_{head}$ 的回归矩阵（148 句；每层） |
| **BOLD matrix** | 每个词对的 BOLD 信号和（在眼动从词 l 移到词 m 的时间点）；同样取 lower triangle（不含对角线） | 维度与模型 attention 对齐，使回归可行 |
| **Ridge regression** | 用模型 attention 向量预测每位参与者的眼动/BOLD 向量 | 不是训练深度模型；用于缓解 attention heads 间的共线性（最多 64 heads） |
| <strong>Normalized $R^2$ / $r$</strong> | 模型预测的 $R^2$ / $r$ 除以 <strong>ceiling model</strong> 的对应值；ceiling model = 所有参与者反应的平均 | 相对指标，避免不同参与者/体素尺度差异；ceiling 是参考上限，不是“完美模型” |
| **J–S divergence** | Jensen–Shannon divergence，比较两个注意力矩阵（按行归一化为概率分布）的差异 | 用于模型间比较（大 vs 小、微调 vs base、有指令 vs 无指令），不是对齐指标本身 |

### 3.2 为什么不用 token embeddings 做回归？

论文 Methods（‘Alignment between LLMs and fMRI data’）专门解释：以往研究多把每层 token embeddings 回归到体素时间序列，但本实验不是逐词自定步速呈现，而是整句呈现，阅读顺序由眼动决定且非线性。例如第一位参与者读 “Could humans live on Mars some day?” 的实际注视顺序可能是 “humans humans Could humans on Mars on some some day”。不能把这种乱序序列直接输入 LLM，也不能把按原句顺序的 embeddings 直接回归到按实际阅读顺序记录的神经反应。因此作者使用<strong>基于眼动的 attention/BOLD 矩阵</strong>——这是本文在方法上的重要创新，也是理解“alignment 如何测量”的关键。

## 4. 数据、模型与实验流程

<span class="lecture-figure lecture-figure--wide"><img class="fig-raster" src="../../../../../../assets/images/lectures/academic-english/brain-alignment/fig1.png" alt="Figure 1：实验流程、注意力提取与分析 pipeline"></span>

<p class="lecture-caption"><span class="caption-fr">Figure 1. Experimental procedure of the dataset and the analyses pipeline. a, Participants read five English articles sentence-by-sentence while inside the fMRI scanner with concurrent eye-tracking. b, LLMs of different sizes with and without fine-tuning are employed in the study. c, Analysis pipeline…（p.1081）</span><br>图 1：数据集实验流程与分析 pipeline。a，参与者在 fMRI 扫描仪内逐句阅读 5 篇英文文章并同步记录眼动；b，不同规模、是否微调的 LLM；c，每层注意力矩阵经 ridge regression 与逐句眼动和 fMRI 活动对齐。</p>

### 4.1 数据集

- **Reading Brain dataset**（OpenNeuro ds003974）：公开的眼动 + fMRI 数据；52 名 native English speakers（27 名女性，平均年龄 22.8 ± 4.7 岁）阅读 5 篇 English STEM articles（Materials 来自 NASA science website、GPS.gov、Wikipedia，经修订以保证准确性与风格一致）。
- <strong>样本</strong>：眼动最终 <strong>n = 51</strong>（排除 participant 21：记录不完整；26 名女性，mean 22.6 ± 4.0）；fMRI 最终 <strong>n = 50</strong>（排除 participants 21 与 52：预处理错误；25 名女性、25 名男性，mean 22.5 ± 4.1）（Methods, p.1085；Results 段先报告 50 名参与者）。
- <strong>刺激</strong>：5 篇文章，每篇平均 <strong>29.6 ± 0.68</strong> 句，每句平均 <strong>10.33 ± 0.15</strong> 词；共 148 句。
- <strong>流程</strong>：逐句 self-paced 阅读，按键进入下一句；8,000 ms 无响应自动前进；每篇后 10 道选择题；5 篇呈现顺序在被试间随机化；整场约 1 小时；3T Siemens scanner；EyeLink 1000 Plus 眼动仪（1,000 Hz）；fMRIPrep v25.0.0 预处理，MNI 空间与 fsaverage5 表面（Methods, pp.1085–1086）。

### 4.2 模型（Table 1）

<span class="lecture-figure lecture-figure--wide"><img class="fig-raster" src="../../../../../../assets/images/lectures/academic-english/brain-alignment/table1.png" alt="Table 1：研究所评估的 LLM 配置"></span>

<p class="lecture-caption"><span class="caption-fr">Table 1. Configurations of the LLMs evaluated in the study.（p.1082）</span><br>表 1：所评估 LLM 的参数量、层数、注意力头数、训练数据规模与微调类型。</p>

- **GPT-2**：base 124M（12 层/12 头）、medium 355M（24/16）、large 774M（36/20）、xlarge 1.5B（48/25）；训练数据 8B；无微调。
- **LLaMA**：7B（32/32）、13B（40/40）、30B（60/52）、65B（80/64）；训练数据 1T；无微调。
- **Alpaca**（7B、13B）：LLaMA 的 instruction 微调版本（52K self-instruct demonstrations）；训练数据 1T + 52K。
- **Vicuna**（7B、13B）：使用 70K 用户共享对话（ChatGPT）微调；1T + 70K；conversation。
- <strong>Gemma-Instruct 7B</strong>（28 层/16 头，6T）与 <strong>Mistral-Instruct 7B</strong>（32/32，8T）：其他 instruction-tuned 模型，用于与 LLaMA 7B 比较。
- 共 14 个 LLM（GPT-2 4 个 + LLaMA 4 个 + Alpaca 2 个 + Vicuna 2 个 + Gemma-Instruct + Mistral-Instruct）。

### 4.3 分析流程

1. 每个句子单独输入 LLM（与屏幕逐句呈现一致）。
2. 提取每层、每个 attention head 的 lower-triangle 注意力矩阵，flatten 并跨句拼接（7,388 维）。
3. 对每位参与者构造眼动（Enum）与 BOLD 矩阵，同样取 lower triangle。
4. 对每一层做 ridge regression，用 attention 矩阵预测眼动/BOLD；眼动用 normalized $R^2$，fMRI 用 normalized Pearson $r$。
5. fMRI：90% 句子（133/148）训练，10%（15/148）测试，10-fold CV；正则参数在 20 个 log-spaced（10–1,000）候选值中用 nested CV/grid search 选择；体素显著性用 10,000 次 permutation；r-map 对比用 cluster-based two-sample one-sided t-tests（10,000 permutations, Maris & Oostenveld）。
6. 辅助分析：NWP loss、J–S divergence、指令敏感性（translate/paraphrase 指令 vs noise prefix）、trivial patterns；随后对分 section 的眼动、中文听书与理解题 fMRI 做扩展分析。

## 5. 结果与证据

### 5.1 控制分析：模型自身发生了什么（Fig. 2）

<span class="lecture-figure lecture-figure--wide"><img class="fig-raster" src="../../../../../../assets/images/lectures/academic-english/brain-alignment/fig2.png" alt="Figure 2：NWP loss、注意力差异、指令敏感性与 trivial patterns"></span>

<p class="lecture-caption"><span class="caption-fr">Figure 2. Comparison between the attention matrices of different LLMs. a, Mean NWP loss for the test stimuli (N = 148). b, J–S divergence between attention matrices… c, … sensitivity to instructions. d, … sensitivity to trivial patterns…（p.1083）</span><br>图 2：不同 LLM 注意力矩阵的比较。a，测试刺激（N = 148）的平均 NWP loss；b，大 vs 小、微调 vs base 的 J–S divergence；c，指令敏感性（instructed vs plain；noise-prefixed vs plain）；d，对 trivial patterns 的敏感性。</p>

- **NWP loss（Fig. 2a）**：base 模型随规模增大 mean NWP loss 下降；fine-tuned 模型在同一测试刺激上没有改善 NWP。
- **Attention divergence（Fig. 2b）**：同尺寸 base 与 fine-tuned 模型的 J–S divergence 在大多数层很小，但 Vicuna 13B vs LLaMA 13B 在高层显著更大（Vicuna 用对话数据微调）；跨规模模型从第一四分位层到最后一个四分位层 J–S divergence 线性增加。
- **Instruction sensitivity（Fig. 2c）**：在句前加 “Please translate this sentence into German:” 或 “Please paraphrase this sentence:” 后，fine-tuned 模型（7B/13B）注意力矩阵显著变化，base LLaMA 不受影响；noise prefix 控制（五个随机英文词）无显著差异。→ 微调确实改变了模型权重/行为。
- **Trivial patterns（Fig. 2d）**：LLaMA 7B→65B 对 trivial patterns（首词、前一词、当前词）的平均回归分数下降；base 与 fine-tuned 无显著差异；人类眼动没有这些模式，因此作者认为其与人类认知过程无关。

### 5.2 眼动对齐（Fig. 3，n = 51）

<span class="lecture-figure lecture-figure--wide"><img class="fig-raster" src="../../../../../../assets/images/lectures/academic-english/brain-alignment/fig3.png" alt="Figure 3：scaling 与 fine-tuning 对回归眼动对齐的影响"></span>

<p class="lecture-caption"><span class="caption-fr">Figure 3. Effects of scaling and fine-tuning on the alignment between LLMs and human regressive eye saccade patterns during naturalistic reading. a, Regression results of the LLMs' best-performing layer… b, Regression results … across experimental sections (N = 51).（p.1083）</span><br>图 3：scaling 与 fine-tuning 对 LLM 与人类回归眼动对齐的影响。a，最佳层的 normalized R² 与 log 参数规模的 scaling 关系；b，按实验五个 section 分段的 normalized R²。</p>

- LLaMA 7B→65B：各层回归分数随规模增大而上升；GPT-2（最小参数规模）回归分数最低，且 GPT-2 内部各规模无显著差异（规模差不够大）。
- 同尺寸 base 与 fine-tuned 模型无显著差异。
- 最佳层 maximum regression scores 与 log parameter size 呈清晰 scaling law（Fig. 3a 右图）。
- 按实验进度分为 5 个 section（Fig. 3b）：base 与 fine-tuned 模型随时间的回归分数均无显著变化，不支持“参与者随着做理解题而改变阅读策略”的解释。

### 5.3 fMRI 对齐（Fig. 4，n = 50）

<span class="lecture-figure lecture-figure--wide"><img class="fig-raster" src="../../../../../../assets/images/lectures/academic-english/brain-alignment/fig4.png" alt="Figure 4：scaling 与 fine-tuning 对 fMRI 对齐的影响及脑区 cluster"></span>

<p class="lecture-caption"><span class="caption-fr">Figure 4. Impact of scaling and fine-tuning on the alignment between LLMs and human fMRI activity patterns during naturalistic reading. a, Regression results of the best-performing layer … b, Significant brain clusters from the contrast of the correlation coefficients of different LLMs with smaller and larger sizes.（p.1084）</span><br>图 4：scaling 与 fine-tuning 对 fMRI 活动对齐的影响。a，最佳层 normalized Pearson r 与 log 参数规模；b，大模型 vs 小模型 r-map 对比的显著脑区 cluster（左/右半球）。</p>

- 最佳层平均预测性能随模型规模增大而上升；同尺寸 base 与 fine-tuned 无显著差异；log 规模上呈现清晰 scaling（Fig. 4a）。
- 大 vs 小模型的 r-map 对比：较大模型在双侧颞顶叶网络（bilateral temporal-parietal network）显示显著更多激活；左半球 Cohen's d 大于右半球（Table 2）。
- Table 2（p.1085）模型对 brain-encoding 结果（cluster-based two-sample one-sided t-tests, 10,000 permutations）：

| Model 1 vs Model 2 | Left N vertices | Left P | Left Cohen's d | Right N vertices | Right P | Right Cohen's d |
|---|---|---|---|---|---|---|
| LLaMA 7B vs GPT-2 large | 1133 | 0.006 | 7.303 | 517 | 0.007 | 3.691 |
| LLaMA 13B vs LLaMA 7B | 1096 | 0 | 18.005 | 622 | 0 | 7.670 |
| LLaMA 30B vs LLaMA 13B | 69 | 0.051 | 2.159 | \ | \ | \ |
| LLaMA 65B vs LLaMA 30B | 1734 | 0.007 | 7.149 | 650 | 0.008 | 3.709 |

→ 需要注意：30B vs 13B 在左半球 P = 0.051（未达 0.05 阈值）、右半球无显著 cluster；并非每一对相邻规模都显著。整体趋势支持 scaling，但写作时不能简化为“每个规模跃升都显著”。

### 5.4 扩展到其他数据集（p.1084）

- <strong>20 分钟中文有声书 fMRI</strong>：用 LLaMA3 8B/70B 与 LLaMA3-Instruct 8B/70B（因中文表现更好），在段落级别回归。结果一致：model scaling 对 model–brain alignment 有显著影响；同尺寸 fine-tuned vs base 无差异（Supplementary Fig. 1a）。
- <strong>听后理解题 fMRI</strong>：LLaMA3 8B 回归分数（mean 0.219 ± 0.004）显著高于 LLaMA3-Instruct 8B（0.211 ± 0.004；t = 58.073，P = 7.47 × 10⁻⁷）；LLaMA3-Instruct 70B（0.259 ± 0.005）高于 LLaMA3 70B（0.243 ± 0.005；t = 80.528，P = 5.76 × 10⁻⁴），但两 70B 模型的 R² map 对比没有显著 brain cluster。注意：这一组结果并非完全一边倒——8B 上 base 更好、70B 上 Instruct 平均更高但无显著脑区差异；作者据此仍强调 fine-tuning 没有一致优势。（教学评述：正文 p.1085 有一处把 LLaMA3 8B 写作 “LLaMA3 7B”，与前面 Results 段和补充材料不一致，应以 8B 结果为准。）

## 6. 讨论的结构与论证

Discussion（pp.1084–1085）共四段，镜像两个主要结果：

| 段落 | 主题 | 与文献/证据的关系 |
|---|---|---|
| Para 1 | Finding 1：scaling 在更短文本/更小 fMRI 数据上成立 | <strong>让步</strong>：承认 past work 已显示 scaling law，但依赖 extensive fMRI data [20, 40]；<strong>gap</strong>：shorter texts 下是否成立不清楚；<strong>反方</strong>：GPT-2 接近 ceiling [41, 42]、larger models diverge [25]；<strong>转折</strong>：Despite much smaller stimuli/fMRI data，仍观察到 774M→65B 持续提升、无 diminishing returns；<strong>支持</strong>：ECoG [21]；<strong>hedged conclusion</strong>：*This suggests that…* |
| Para 2 | Finding 2 的铺垫：为什么微调本可能有效 | 引用效率与对齐增益 [26–29]、意图不匹配 [27]、next-word prediction [2, 8, 43]、narrative summarization [44]；提出假设：fine-tuned models might contain richer discourse & pragmatic information（steelman 预期） |
| Para 3 | Finding 2：instruction tuning 的 null effect | *However, our regression results… did not reveal any significant improvement…*；检查时间进度（Fig. 3b）与 Q&A fMRI 仍无一致增益；*Similar findings have been reported by Kuribayashi et al. [34]…*；例外：Falcon supervised tuning 有 moderate positive effect [34] |
| Para 4 | 时效性、边界与未来研究 | 联系 DeepSeek-R1 [32] 推理 LLM；*We acknowledge that caution is needed…*；re-aligned weights *may* better fit instruction-following 任务脑活动；*due to the lack of such openly available neuroimaging datasets…* 无法评估 task-specific brain data；*This gap leaves the potential for future research…* |

### 6.1 关键句与写作功能

- <strong>Para 1 开头</strong>：*Although past work suggests that the scaling law also applies to LLMs' brain-encoding performance with extensive fMRI data [20, 40], it is still unclear how effective scaling is… when dealing with shorter texts.* — 让步 + gap，对应 Lecture 11/12 的 Frame a Gap。
- <strong>Para 1 转折</strong>：*Despite using experimental stimuli and fMRI data that are much smaller in size compared with previous studies [20], we observed consistent improvements in alignment as the model size increased from 774M to 65B, without any apparent diminishing returns.* — 用 Despite 把“数据更小”的劣势转为更强的证据。
- <strong>Para 3 转折</strong>：*However, our regression results with human behavioral and neural patterns did not reveal any significant improvement in alignment for fine-tuned LLMs compared with base models of identical size.* — 清晰报告 null result（对应 Lecture 12 的 Sentence [1]，Move A: State Null Result）。
- <strong>Para 3 佐证</strong>：*Similar findings have been reported by Kuribayashi et al. [34], who demonstrated that instruction-tuned and prompted LLMs do not provide better estimates than base LLMs when simulating human reading behavior.* — 用独立研究佐证 null result（Move B: Corroborate）。
- <strong>Para 3 例外</strong>：*However, it is possible that LLMs using different fine-tuning techniques may exhibit a positive effect… Falcon instruction-tuned LLMs… showed a moderate positive effect.* — 承认例外并 hedge（Move C: Concede Exception）。
- <strong>Para 4 谨慎</strong>：*We acknowledge that caution is needed when interpreting these results… these realigned model weights may better fit brain activity patterns where participants performed instruction-following tasks.* — hedge caution（Move D）。
- <strong>Para 4 局限/未来</strong>：*However, due to the lack of such openly available neuroimaging datasets, we cannot evaluate the fine-tuned LLMs on these task-specific brain data. This gap leaves the potential for future research…* — 把数据缺口转成未来方向（Move E）。

### 6.2 结论边界（作者自述 + 教学评述）

<strong>作者明确承认的边界</strong>：

1. 本研究用自然阅读（self-paced sentence reading），不是 instruction-following 任务；fine-tuned 权重可能在与指令跟随更匹配的任务 fMRI 中表现更好，但缺少公开数据集无法检验。
2. null result 只针对本研究的范式、样本、模型与指标；不同微调技术（supervised tuning、narrative summarization）可能不同，作者也提到 Kuribayashi et al. [34] 的 Falcon 例外。
3. 自然阅读的文本较短、fMRI 数据量较小；结果支持 scaling law 在此设置下成立，但没有证明所有文本/数据规模都如此。
4. 对齐是预测性的（ridge regression 拟合），不能证明模型使用与人脑相同的神经机制；作者在 Methods 中也强调 attention 矩阵而非 embeddings 的选择是出于设计限制。

<strong>教学评述（本页补充，非作者原话）</strong>：

- 相关性/预测不等同于因果或机制解释；larger models 在双侧颞顶叶有更强预测，说明其 attention 包含更多与语言网络可预测对应的信息，但不等于“更大模型更像大脑”。
- 本文只对齐 attention 矩阵，没有对齐 token embeddings、hidden states 或生成概率；结论应限定为“基于 attention 的 model–brain alignment”。
- 微调模型在 8B 理解题和 70B 平均分数上出现方向不一致且无显著 cluster，提示“fine-tuning 零效应”的结论应谨慎地表述为“无一致优势”。
- 数据来自单一英文阅读数据集（main analysis），跨语言扩展用中文听书，但样本与任务仍有局限。

## 7. 图表精读：Figure 2–4 的读法

| 图 | 横轴 / 纵轴 | 主要比较 | 支持/限定的结论 |
|---|---|---|---|
| Fig. 2a | 模型（GPT-2 124M–1.5B、LLaMA 7B–65B、Alpaca/Vicuna 7B/13B 等） / mean NWP loss | base 随规模下降；fine-tuned 无改善 | 微调没有降低测试刺激上的语言建模损失 |
| Fig. 2b | quarter-layer 或 layer / J–S divergence | 大 vs 小：随层线性增加；fine-tuned vs base：多数很小，除 Vicuna 13B vs LLaMA 13B | 规模改变注意力结构；Vicuna 的对话微调带来更大差异 |
| Fig. 2c | layer / J–S divergence | instructed vs plain；noise-prefixed vs plain（7B、13B） | fine-tuned 模型对指令敏感，base 不敏感；noise prefix 作为控制 |
| Fig. 2d | 模型 / 平均 $R^2$（预测 trivial patterns） | 7B→65B 下降；base vs fine-tuned 无差异 | 更大模型更少依赖 trivial patterns |
| Fig. 3a | 模型或 log parameter scale / normalized $R^2$（眼动，n = 51） | 774M→65B 上升；同尺寸 base vs fine-tuned 无差异 | scaling 而非 fine-tuning 提升眼动对齐 |
| Fig. 3b | sections 1–5 / normalized $R^2$ | base 与 fine-tuned 随时间无显著变化 | 排除阅读策略随时间变化 |
| Fig. 4a | 模型或 log parameter scale / normalized $r$（fMRI，n = 50） | 规模上升；同尺寸 base vs fine-tuned 无差异 | scaling 而非 fine-tuning 提升 fMRI 对齐 |
| Fig. 4b | 脑表面 / Pearson r maps | 大 vs 小模型 contrast | 双侧颞顶叶显著 cluster；左半球效应更大 |

## 8. 学术词汇、搭配与句型

| English | 音标 / POS | 中文 | 搭配 / 例句 |
|---|---|---|---|
| alignment | /əˈlaɪnmənt/ n. | 对齐 | model–brain alignment; alignment with human eye movement |
| model–behavior alignment | n. phr. | 模型—行为对齐 | alignment with regressive eye saccades |
| model–brain alignment | n. phr. | 模型—大脑对齐 | measured by ridge regression |
| encode / encoding model | v. / n. | 编码 / 编码模型 | brain-encoding performance; encoding models |
| regress / regression | v. / n. | 回归 | regress attention matrices against eye movements |
| ridge regression | n. phr. | 岭回归 | used ridge regression to predict BOLD |
| regressive saccade | n. phr. | 回归眼动 | number of regressive eye saccades |
| fixation | n. | 注视 | eye fixation moving from word l to word m |
| BOLD | n. | 血氧水平依赖信号 | BOLD vector; BOLD signals |
| voxel | n. | 体素 | predict each voxel's BOLD vector |
| region of interest (ROI) | n. phr. | 感兴趣区 | 100 ROIs |
| normalized $R^2$ / $r$ | n. phr. | 归一化 R² / r | normalized by the ceiling model |
| ceiling model | n. phr. | 天花板模型 | mean of all patients' vectors |
| scaling law | n. phr. | 缩放定律 | scaling law of model–brain alignment |
| instruction tuning | n. phr. | 指令微调 | instruction-tuned LLMs; RLHF vs supervised tuning |
| RLHF | abbr. | 人类反馈强化学习 | reinforcement learning from human feedback |
| supervised tuning | n. phr. | 监督微调 | Falcon supervised tuning |
| narrative summarization | n. phr. | 叙事摘要 | fine-tuning for narrative summarization |
| divergence | n. | 差异；分歧 | J–S divergence; attention divergence |
| Jensen–Shannon (J–S) divergence | n. phr. | J–S 散度 | mean J–S divergence for each pair |
| instruction sensitivity | n. phr. | 指令敏感性 | fine-tuned models show instruction sensitivity |
| trivial pattern | n. phr. | 平凡模式 | attend to first/preceding/current word |
| null result / null effect | n. phr. | 零结果 | no significant improvement |
| boundary condition | n. phr. | 边界条件 | exact boundary condition |
| caution | n. | 谨慎 | We acknowledge that caution is needed… |
| generalize / generalization | v. / n. | 泛化 | generalize to a broader spectrum |
| naturalistic reading | n. phr. | 自然阅读 | during naturalistic reading |
| self-paced reading | n. phr. | 自定步速阅读 | sentence-by-sentence self-paced manner |
| naturalistic listening | n. phr. | 自然聆听 | ECoG data during naturalistic listening |
| ECoG | abbr. | 皮层脑电 | electrocorticography |
| hearing / listening | n. | 听书/聆听 | 20-min Chinese audiobook |
| dimension | n. | 维度 | dimensionality of the regressor |
| collinearity | n. | 共线性 | mitigate collinearity among regressors |
| permutation | n. | 置换检验 | 10,000 permutations |
| cluster-based | adj. | 基于 cluster 的 | cluster-based two-sample t-tests |
| feasible / plausibility | adj./n. | 可行 / 合理性 | cognitive plausibility of LLMs |
| diminish | v. | 递减 | without any apparent diminishing returns |

<strong>可套用句型：</strong>

1. *Although past work suggests that…, it is still unclear how effective… when dealing with…*
2. *Despite using… that are much smaller in size compared with previous studies, we observed consistent improvements…*
3. *However, our regression results… did not reveal any significant improvement… compared with…*
4. *Similar findings have been reported by [Author], who demonstrated that…*
5. *It is possible that… may exhibit a positive effect…*
6. *We acknowledge that caution is needed when interpreting these results… may better fit…*
7. *Due to the lack of such openly available…, we cannot… This gap leaves the potential for future research…*
8. *Our findings… are particularly relevant in the current landscape, where…*

## 9. 写作技巧与 Lecture 9–12 的对应

| 讲次 | 在本文中的体现 | 观察 |
|---|---|---|
| [Lecture 9](../课程讲义/09-claims-and-evidence.md) | Results 报告 NWP loss、J–S divergence、normalized R²/r、Cohen's d、P 值；Discussion 使用 *suggests, may, it is possible that, acknowledge* 等 hedge；Fig. 2–4 描述遵循“测什么—比较—结果—限定” | claim 与 evidence 严格对应；遇到 null result 不夸大也不回避 |
| [Lecture 10](../课程讲义/10-method.md) | Methods 的流程：数据（n=51/50、148 句）→ 模型（14 个 LLM，Table 1）→ 对齐（ridge regression、90/10、10-fold CV、10,000 permutations）→ 扩展数据集（中文听书/理解题） | 方法细节可复现；说明为什么不用 embeddings 做回归（p.1087），主动回应潜在质疑 |
| [Lecture 11](../课程讲义/11-discussion.md) | Discussion 四段镜像两个发现；同时参与支持（Antonello、Hong、Kuribayashi [34]）与对比（Fedorenko、Pereira、Kuribayashi [25]、Aw & Toneva）文献；解释差异来自方法（RLHF vs supervised vs narrative summarization）与任务（自然阅读 vs instruction-following） | 支持/对比/解释/hedge 的完整链条 |
| [Lecture 12](../课程讲义/12-discussion-alignment.md) | Lecture 12 直接引用 Gao et al. (2025)：Task 1 的五篇题名（Hong [21]、Kuribayashi [25]、Aw & Toneva [44]、Oh & Schuler [22]、Kuribayashi [23]）、Task 2 的 [1]–[5] 五类 rhetorical moves（State Null Result / Corroborate / Concede Exception / Hedge Caution / Limitation & Future）、三类调和策略、Language Toolkit、Task 3 弱稿改写 | 课件的句子 [1]–[5] 与原文 Discussion Para 3–4 对应；原文 p.1085 一处写作 LLaMA3 7B（与 Results/补充材料的 8B 不一致），引用时以原文 8B 为准，课件未涉及这一细节；课件的 “Para 4 links to DeepSeek-R1” 对应原文 p.1085 |

!!! note "核对：Lecture 12 的引用是否准确"

    - <strong>直接引用</strong>：是。Lecture 12 的 Case Study 就是 Gao et al. (2025)，Task 2 与 Language Toolkit 的句子出自原文 Discussion pp.1084–1085；Task 1 的五篇题名来自原文参考文献（pp.1088–1089）；Sources 列出 Gao et al. 及 Antonello [20]、Hong [21]、Oh & Schuler [22]、Kuribayashi [23, 25, 34]、Aw & Toneva [44]。
    - <strong>结构表</strong>：Lecture 12 说 Para 1 对应 Finding 1、Paras 2–3 对应 Finding 2、Para 4 联系 DeepSeek-R1 并说明数据局限——与原文四段结构一致。
    - <strong>需注意的细节</strong>：① 原文 Results 段写 50 名 native English speakers（fMRI 样本），Fig. 3 标 n = 51（眼动），Methods 开头写数据集原有 52 名（排除后为 51/50）；② 原文 p.1085 一处写 “fine-tuned LLaMA3 7B”，与 Results/补充材料的 8B 不一致；③ 课件把细调结果概括为 “Tuning Adds Zero Gain”，原文更精确的表述是“同尺寸指令微调模型相比 base 无显著提升，且在某些理解任务中结果不一致”，且作者承认缺少 task-specific fMRI 数据。阅读课件时应回到原文核对边界。

## 10. 自测与解析（自拟练习）

以下为<strong>自拟练习（非论文原题）</strong>；答案折叠。

### 练习 1 · 定义与测量

1. 本文的 alignment 是什么？用什么指标衡量？和 AI 安全的 alignment 有何区别？
2. 为什么本文用 attention matrices 而不是 token embeddings 做回归？请用“阅读顺序”解释。
3. normalized $R^2$ 的分母是什么？为什么要归一化？

??? note "参考答案"

    1. 本文 alignment 指用模型每层自注意力矩阵通过 ridge regression 预测人类回归眼动与 fMRI BOLD 的拟合程度，以 normalized $R^2$（眼动）与 normalized Pearson $r$（fMRI）衡量；它是预测性 model–brain alignment，不是模型价值观与人类一致的安全 alignment，也不是机制相同的证明。
    2. 实验整句呈现，参与者按自己的眼动顺序阅读（可能回头重读），不是逐词顺序；token embeddings 对应原句顺序，无法对齐实际阅读时序的神经活动，因此作者构造与眼动顺序一致的 lower-triangle attention/BOLD 矩阵。
    3. 分母是 ceiling model 的 $R^2$（ceiling model = 所有参与者反应的平均）；归一化后不同参与者/数据集之间可比，表示“相对可预测上限”的拟合比例。

### 练习 2 · 结果核对

判断正误并改正：
1. 从 GPT-2 124M 到 LLaMA 65B，眼动与 fMRI 对齐都显著提升。
2. GPT-2 内部各规模之间也观察到显著的眼动对齐提升。
3. LLaMA 30B vs 13B 在双侧颞顶叶均有显著 cluster。
4. Fine-tuned 模型在自然阅读中相对同尺寸 base 没有显著对齐提升，但微调确实改变了模型权重与指令敏感性。

??? note "答案与解析"

    1. <strong>对</strong>（总体 scaling 趋势成立；具体每对相邻规模并非都显著，见第 3 题）。
    2. <strong>错</strong>。GPT-2 各规模之间无显著差异，作者解释是规模差异不够大（如 774M vs 1.5B 不如 7B vs 65B 明显）。
    3. <strong>错</strong>。LLaMA 30B vs 13B 仅在左半球 69 vertices、P = 0.051（未显著），右半球无显著 cluster。
    4. <strong>对</strong>。Fig. 2c 显示 fine-tuned 模型加指令后注意力显著变化（base 不敏感）；但 Fig. 3/4 显示同尺寸 base 与 fine-tuned 对齐无显著差异。

### 练习 3 · Rhetorical Moves 标注

用 (A) State Null Result / (B) Corroborate / (C) Concede Exception / (D) Hedge Caution / (E) Limitation & Future 标注：
1. “However, our regression results with human behavioral and neural patterns did not reveal any significant improvement in alignment for fine-tuned LLMs compared with base models of identical size.”
2. “Similar findings have been reported by Kuribayashi et al. [34]…”
3. “However, it is possible that LLMs using different fine-tuning techniques may exhibit a positive effect…”
4. “We acknowledge that caution is needed when interpreting these results…”
5. “However, due to the lack of such openly available neuroimaging datasets, we cannot evaluate the fine-tuned LLMs on these task-specific brain data.”

??? note "答案"

    1. **A**；2. **B**；3. **C**；4. **D**；5. **E**。

### 练习 4 · 事实与解释

“Larger LLMs showed more activation in a bilateral temporal-parietal network.” 这句话本身是 evidence 还是 claim？作者用它支持什么主张？又有哪些边界？

??? note "参考答案"

    这是 evidence（报告 r-map 对比得到的显著 cluster）；它支持“scaling 提升 model–brain alignment”的主张（Finding 1）。边界：这是预测性相关（normalized Pearson r 的对比），不是机制证明；LLaMA 30B vs 13B 不显著；效应左半球大于右半球；只基于 attention 矩阵与自然阅读范式。

### 练习 5 · 复盘 Lecture 12 的引用

Lecture 12 把 Gao et al. 的细调结果概括为 “Tuning Adds Zero Gain”。请结合原文写出更精确的表述（包含两个限定）。

??? note "参考答案"

    *In naturalistic sentence reading, instruction-tuned models showed no significant alignment advantage over base models of the same size, although the null result may depend on the specific fine-tuning technique (e.g., supervised vs RLHF tuning) and on the task (passive reading vs instruction-following).*（限定：任务/范式；微调方法；另可加“基于 attention 矩阵的预测指标”。）

### 练习 6 · 写作功能

为什么作者在 Discussion Para 2 先写 “Although the largest LLMs today still do not match the human brain… Fine-tuning LLMs with instructions offers a viable approach…” 然后 Para 3 才说 “However, our regression results… did not reveal any significant improvement…”？删掉 Para 2 会怎样？

??? note "参考答案"

    Para 2 先 steelman 细调的预期：细调是提升性能/可用性的可行方案、能修正意图不匹配、Aw & Toneva [44] 显示 narrative summarization 细调改善脑对齐、细调模型可能含更丰富语篇/语用信息。这样 Para 3 的 null result 才有对话对象与信息量——它挑战了一个有根据的预期。删掉 Para 2 会让读者觉得“本来就没指望细调有用”，null result 失去意义，也违背 Lecture 12 的 “steelman opposing expectations before pivoting to a null result”。

### 练习 7 · 数据快问快答

1. 主分析眼动与 fMRI 的样本量、文章数、句子数、每篇句数与每句词数？
2. 模型对哪两类 fMRI 数据集做了扩展分析？结论是否完全一致？
3. 本文的 attention 回归矩阵维度是多少？为什么是 7,388？

??? note "参考答案"

    1. 眼动 <strong>n = 51</strong>（52 人中排除 1 人）；fMRI <strong>n = 50</strong>（排除 2 人）；<strong>5 篇</strong> STEM 文章；共 <strong>148 句</strong>；每篇平均 <strong>29.6 ± 0.68 句</strong>；每句平均 <strong>10.33 ± 0.15 词</strong>。
    2. 20 分钟中文有声书 fMRI（LLaMA3 8B/70B vs Instruct，段落级：scaling 显著、细调无差异）与听后理解题 fMRI（8B base 均值更高；70B Instruct 均值更高但两 70B 模型 R² map 无显著 cluster）——结论并非完全一边倒，但作者认为没有一致优势。
    3. **7,388 × $N_{head}$**（每层）；7,388 是所有 148 句注意力矩阵 lower-triangle 部分拼接后的总元素数。

## 11. 来源与延伸阅读

- Gao, C., Ma, Z., Chen, J., Li, P., Huang, S., & Li, J. (2025). Increasing alignment of large language models with language processing in the human brain. *Nature Computational Science*, 5, 1080–1090. <https://doi.org/10.1038/s43588-025-00863-0>
- 数据：<https://openneuro.org/datasets/ds003974/versions/3.0.0>；代码：<https://github.com/RiverGao/scaling_finetuning>
- 相关课程页面：[Lecture 10 Method](../课程讲义/10-method.md)、[Lecture 11 Writing the Discussion](../课程讲义/11-discussion.md)、[Lecture 12 Discussion II (Alignment)](../课程讲义/12-discussion-alignment.md)、[Lecture 9 主张与证据](../课程讲义/09-claims-and-evidence.md)、[Human Cognition 论文精读](02-human-cognition.md)、[QLoRA 论文精读](01-qlora.md)、[期末复习讲义总览](../期末复习讲义.md)。
- 说明：本篇为课程论文导读，原论文版权归作者所有；页面仅摘引必要段落与图表用于教学，原始 PDF 未上传。
