---
title: Lecture 11 Writing the Discussion
comments: true
---

<style>
.md-typeset table:not([class]) td:first-child,
.md-typeset table:not([class]) th:first-child { white-space: normal; }
</style>

# Lecture 11 · Writing the Discussion: Matching Results with Literature

<div class="lecture-hero">
<p class="lecture-hero__fr">Supporting and contrasting studies · Centaur and Alignment case studies · Hedged interpretation</p>
<p class="lecture-badge">LECTURE 11 · 讨论</p>
<p class="lecture-hero__meta">学术英语阅读与写作 · 课件来源：Lecture11 Writing the Discussion - Matching Results with Literature.pptx（23 张；课件封面写作 Session 12）</p>
</div>

!!! info "阅读说明"

    本讲讨论如何把<strong>自己的实证结果</strong>与<strong>已有文献</strong>匹配：先确认结果方向，再找支持与反驳/差异研究，解释差异来源，用 hedge 限定结论。课件封面标注 “Session 12”，站内按文件序号编为 Lecture 11。下一讲 [Lecture 12](12-discussion-alignment.md) 以 Gao et al. (2025) 为案例，进一步展开 Alignment 专题的工作坊与练习。第 12.1 节的四个研究（Chen & Park 2020 等）为课件明确标注的<strong>虚构教学案例</strong>（fictional），第 7–8 节的五篇题名与文献为真实研究，注意区分。

!!! tip "本讲学习目标（Learning Objectives）"

    - Match empirical results with supporting, contradicting, and nuancing literature：把实证结果与支持、反驳、补充限定（nuancing）的文献匹配。
    - Identify how a Discussion section is structured around key Results (Centaur, 2025)：理解 Discussion 如何围绕关键结果组织。
    - Evaluate how authors reconcile conflicting findings and frame limitations (Alignment, 2025)：评价作者如何调和冲突发现、框定研究局限。

## 1. Revisiting our OLS results　回顾课程 OLS 结果

### Slide 3 · 12.1 Revisiting Our OLS Results

<span class="lecture-figure lecture-figure--wide"><img class="fig-raster" src="../../../../../../assets/images/lectures/academic-english/lecture11/s03.png" alt="课程 OLS 回归结果与散点图（Life_exp、Democracy 及交互项）"></span>

<p class="lecture-caption">原课件第 3 页：课程 OLS 回归结果（N = 152 countries, R² = 0.662）与交互效应散点图</p>

Three Key Findings (N = 152 countries, R² = 0.662):

- **Result 1 (Life_exp)**: β = +0.0774 (p < 0.001) — Higher life expectancy strongly predicts higher happiness.
- **Result 2 (Democracy)**: β = −3.0252 (p = 0.016) — Negative baseline effect at low life expectancy.
- **Result 3 (Interaction)**: β = +0.0466 (p = 0.006) — Democracies show a steeper gain; lines cross near 65 years.

三个关键结果（152 个国家，$R^2$ = 0.662）：
{: .zh }

1. **Result 1（Life_exp）**：β = +0.0774（p < 0.001）——预期寿命越高，幸福感显著越高。
2. **Result 2（Democracy）**：β = −3.0252（p = 0.016）——在低预期寿命条件下，民主的基线效应为负。
3. **Result 3（Interaction）**：β = +0.0466（p = 0.006）——民主国家的斜率更陡；两条回归线在约 65 岁附近交叉。

!!! note "怎样读懂交互效应（Result 3）"

    在主效应模型中，Democracy 的系数表示 *Life_exp = 0* 时的基线差异，因此不能直接说“民主降低幸福感”。加入交互项 *Life_exp × Democracy* 后，民主的效应变为：
    `β_Democracy + β_Interaction × Life_exp = −3.0252 + 0.0466 × Life_exp`。
    当 Life_exp ≈ 3.0252 / 0.0466 ≈ 64.9 岁时效应约为 0；高于 65 岁时民主的效应转为正。所以 Result 2 和 Result 3 要一起解释：<strong>低预期寿命时民主的基线效应为负，但预期寿命升高后民主的正面作用越来越强</strong>——这正是 Discussion 可以拿来与“民主自动提升幸福感”的简单主张对话的地方。

## 2. Matching results with literature　把结果与文献匹配

### Slide 4 · 12.1 Matching Results with Literature (I)

| Supporting Literature（支持性文献） | Contrasting Literature（对比/反驳性文献） |
|---|---|
| Confirms the same direction or pattern found in your data | Reports an opposite, null, or conditional effect |
| Strengthens credibility and external validity | Challenges causal direction (e.g., reverse causality) |
| Often explains the underlying mechanism | Highlights boundary conditions (context, sample, method) |
| Useful frames: *Consistent with… / In line with… / Corroborates…* | Useful frames: *In contrast to… / Unlike… / Extends… by showing…* |

支持性文献：方向或模式与你的数据一致；增强可信度与外部效度；常能解释机制。常用框架：*Consistent with… / In line with… / Corroborates…*。
对比性文献：报告相反、零效应或条件性效应；挑战因果方向（如反向因果）；突出边界条件（情境、样本、方法）。常用框架：*In contrast to… / Unlike… / Extends… by showing…*。
{: .zh }

!!! tip "第三类：nuancing literature（补充限定文献）"

    课件 Learning Objectives 提到 supporting, contradicting, and nuancing。除了支持和反驳，还有一类文献指出“在什么条件下成立/不成立”——它不直接否定你的结果，而是把你的结果放进更精确的边界里（如 Alvarez et al. 2022：政治自由只在基本健康需求满足后提升幸福感）。这类文献最适合用来解释交互效应或 crossover。

### Slide 5 · 12.1 Matching Results with Literature (II)

Illustrative fictional studies (intuitive examples to practice matching results with literature):

| Sample Study (Fictional) | Core Finding / Claim | Target Result | Relationship |
|---|---|---|---|
| Chen & Park (2020) | Longer, healthier lives consistently raise national life satisfaction across nations. | Result 1 (Life_exp +0.0774) | Supports |
| Kowalski (2021) | Rising life expectancy brings no happiness gain due to chronic illness in old age. | Result 1 (Life_exp +0.0774) | Contradicts |
| Miller (2019) | Democratic elections automatically boost happiness regardless of living standards. | Result 2 (Democracy −3.0252) | Contradicts |
| Alvarez et al. (2022) | Political freedom raises well-being only after basic health needs are secured. | Result 3 (Interaction +0.0466) | Supports & Explains |

课件明确注明这四个是<strong>虚构研究</strong>，用于练习匹配，不是真实文献，不能引用为证据。
{: .zh }

- **Chen & Park (2020)**：寿命更长、更健康持续提升国民生活满意度 → 支持 Result 1（方向一致）。
- **Kowalski (2021)**：长寿因老年慢性病并未带来幸福增益 → 与 Result 1 矛盾（需要解释为什么不同：样本/测量/条件）。
- **Miller (2019)**：民主选举自动提升幸福感，与生活水平无关 → 与 Result 2 矛盾；用 Result 3 的交互来回应：不是民主自动提升，而是取决于预期寿命这一条件。
- **Alvarez et al. (2022)**：政治自由只有在基本健康需求得到保障后才提升福祉 → 支持并解释 Result 3 的 crossover。

### Slide 6 · 12.1 Sample Discussion Paragraph (OLS Case)

> Consistent with Chen & Park (2020), our OLS model confirms that higher life expectancy strongly predicts greater national happiness (β = 0.0774, p < 0.001), contrasting with Kowalski's (2021) argument that longer lifespans yield no well-being gains. More notably, in contrast to Miller (2019), who claimed democracy universally raises happiness, we find a negative baseline effect (β = −3.0252, p = 0.016) paired with a significant positive interaction (β = 0.0466, p = 0.006). In line with Alvarez et al. (2022), this crossover near 65 years suggests that democratic institutions may enhance happiness primarily once basic health conditions are met.

中文翻译：与 Chen & Park（2020）一致，我们的 OLS 模型证实预期寿命越高越能预测更高的国民幸福感（β = 0.0774，p < 0.001），这与 Kowalski（2021）关于长寿不带来福祉增益的论点形成对比。更值得注意的是，与声称民主普遍提升幸福感的 Miller（2019）相反，我们发现负的基线效应（β = −3.0252，p = 0.016），并伴随显著的正交互效应（β = 0.0466，p = 0.006）。与 Alvarez et al.（2022）一致，约 65 岁附近的交叉表明，民主制度可能主要在基本健康条件满足后才提升幸福感。
{: .zh }

!!! note "段落结构拆解（右侧标注）"

    1. **Match R1**：用支持研究确认 R1，并对比反对观点（*Consistent with…, contrasting with…*）。
    2. **Engage R2 + R3**：用交互结果挑战简单主张（*More notably, in contrast to…, we find… paired with…*）。
    3. **Explain & Hedge**：用理论（Alvarez et al.）+ hedge（*suggests, may*）解释 crossover。

    写作技巧：① 每一句都先把结果数字给出，再连接文献；② 支持与反驳成对出现，不是只挑支持自己的研究；③ 用 *suggests that… may…* 把因果解释降为合理推测；④ *crossover near 65 years* 把统计交互转成可理解的 substantive finding。

### Slide 7 · 12.1 Practice: Judge Real Literature by Title

Task: For each real journal article title below, decide: (a) Which OLS result does it relate to (R1, R2, or R3)? (b) Does it Support, Contradict, or Challenge Causality?

1. “Happy People Live Longer: Subjective Well-Being Contributes to Health and Longevity” (Diener & Chan, 2011)
2. “Happy people live longer because they are healthy people” (Ng et al., 2023)
3. “Happiness Prospers in Democracy” (Frey & Stutzer, 2000)
4. “Democracy Does Not Promote Well-Being Except in Rich Countries With Demanding Climates” (Van de Vliert & Postmes, 2014)
5. “In Pursuit of Happiness: Life Satisfaction Drives Political Support” (Esaiasson, Dahlberg, & Kokkonen, 2020)

任务：根据真实期刊论文题名判断 (a) 它对应哪个 OLS 结果（R1、R2 或 R3）；(b) 它支持、反驳，还是挑战因果方向？
{: .zh }

### Slide 8 · 12.1 Practice: Matching Key & Rationale

| Real Study | Result | Stance | How to Use It in Discussion |
|---|---|---|---|
| 1. Diener & Chan (2011) | R1 (Life_exp) | Supports + Reverse Arrow | Confirms positive link, but highlights reverse causality (happiness → longevity). |
| 2. Ng et al. (2023) | R1 (Life_exp) | Supports (Mechanism) | Supports positive link and points to physical health as a shared driver. |
| 3. Frey & Stutzer (2000) | R2 & R3 | Contradicts R2 / Partial R3 | Claims democracy boosts happiness broadly—conflicts with negative baseline at low Life_exp. |
| 4. Van de Vliert & Postmes (2014) | R2 & R3 | Supports Interaction | Democracy promotes well-being only under favorable conditions—matches our crossover. |
| 5. Esaiasson et al. (2020) | R2 / R3 | Challenges Causality | Reverses our model: life satisfaction drives political support—a key limitation. |

1. **Diener & Chan (2011)**：确认幸福与长寿的正相关，但强调反向因果（幸福 → 长寿）；可作为支持证据同时提醒因果方向限制。
2. **Ng et al. (2023)**：支持正相关，并指出身体健康是两者的共同驱动（机制解释）。
3. **Frey & Stutzer (2000)**：主张民主广泛提升幸福，与低预期寿命下的负基线效应冲突（反驳 R2，部分涉及 R3）。
4. **Van de Vliert & Postmes (2014)**：民主只在有利条件下促进福祉，与本文 crossover 匹配（支持交互）。
5. **Esaiasson et al. (2020)**：反向模型——生活满意度推动政治支持（挑战因果方向，是重要局限）。
{: .zh }

## 3. Case Study 1: Centaur (Binz et al., 2025)

### Slide 9 · 12.2 Case Study 1: Centaur (Binz et al., 2025)

<span class="lecture-figure lecture-figure--wide"><img class="fig-raster" src="../../../../../../assets/images/lectures/academic-english/lecture11/s09.png" alt="Centaur 与 Psych-101 概览"></span>

<p class="lecture-caption">原课件第 9 页：Psych-101 的领域示例（a）与 Centaur 的 QLoRA 微调架构（b）；原文 Fig. 1</p>

**Paper Goal**: Fine-tune Llama 3.1 70B with QLoRA on Psych-101 (160 experiments, >60,000 participants, >10 million human choices) to create a domain-general foundation model of human cognition (*Nature*, 2025).

论文目标：用 QLoRA 在 Psych-101（160 个实验、60,000+ 参与者、1000 万+ 人类选择）上微调 Llama 3.1 70B，构建一个领域通用的、可预测人类认知的基础模型。
{: .zh }

### Slide 10 · 12.2 Centaur's Core Results (Figs. 3 & 4)

<span class="lecture-figure lecture-figure--wide"><img class="fig-raster" src="../../../../../../assets/images/lectures/academic-english/lecture11/s10.png" alt="Centaur 分布外泛化与神经/行为对齐结果"></span>

<p class="lecture-caption">原课件第 10 页：原文 Fig. 3（分布外泛化）与 Fig. 4（神经与行为对齐）</p>

**Fig. 3 — Out-of-Distribution Generalization**: Centaur outperforms Llama and cognitive models on modified cover stories (0.51), new task structures (0.42), and logical reasoning (1.65).

**Fig. 4 — Neural & Behavioral Alignment**: Fine-tuning on behavior aligns internal representations closer to human fMRI brain activity (two-step & sentence-reading tasks).

解读：Fig. 3 的三个 OOD 设置分别检验“换个故事外壳（modified cover story）”“改任务结构（三臂 bandit）”与“全新领域（逻辑推理）”；数字是平均负对数似然（NLL，越低越好），所以 0.51/0.42/1.65 是 Centaur 的成绩，需要和 Llama 与领域模型对照来看（例如 Maggie's farm：Centaur 0.42 vs Llama 0.62 vs 认知模型 0.98）。Fig. 4 显示微调后内部表征与人类 fMRI 的预测相关性提高。详细数字与图见 [Human Cognition 论文精读](../期末复习/02-human-cognition.md)。
{: .zh }

### Slide 11 · 12.2 Model-Guided Scientific Discovery (Fig. 5)

<span class="lecture-figure lecture-figure--wide"><img class="fig-raster" src="../../../../../../assets/images/lectures/academic-english/lecture11/s11.png" alt="Centaur 模型引导科学发现 Fig. 5"></span>

<p class="lecture-caption">原课件第 11 页：原文 Fig. 5（原始模型对比、DeepSeek-R1 解释形式化与 scientific regret minimization 改进）</p>

**Case Study Result**: Using Psych-101 + DeepSeek-R1 + Centaur (scientific regret minimization), the authors discovered an interpretable heuristic model (AIC = 71.7, matching Centaur's 72.5) that outperforms classical strategies.

案例结果：结合 Psych-101、DeepSeek-R1 与 Centaur（scientific regret minimization），作者发现了一个可解释的启发式模型（AIC = 71.7，与 Centaur 的 72.5 相当），优于经典策略。注意：这里的“优于”指在 multi-attribute decision-making 数据集上的拟合（AIC 更低），并且 protected exceedance probability P = 0.83。
{: .zh }

### Slide 12 · 12.2 Structure of Centaur's Discussion (p. 1008)

| Paragraph | Structural Move | Link to Results & Literature |
|---|---|---|
| Para 1 | Summary of Findings | Recaps Centaur, Psych-101, OOD checks (Fig. 3), and neural alignment (Fig. 4); links to LLM cognitive models [13]. |
| Para 2 | Broader Applications | Expands Fig. 5 into a blueprint for automated cognitive science [45, 46] and in silico prototyping [47]. |
| Paras 3–4 | Future Directions | Proposes probing representations (sparse auto-encoders [48], attention maps [49]) and training new architectures [50, 51]. |
| Paras 5–6 | Limitations & Roadmap | Notes domain gaps, missing individual differences, WEIRD bias [56], and text-only selection bias [59]. |
| Conclusion | Critique & Synthesis | Addresses skepticism ('attack of the killer bees' [60]), cites 16 cognitive decathlons, and points to unified theory [2]. |

Centaur Discussion 的结构（原文 p. 1008）：
{: .zh }

1. <strong>Para 1 结果总结</strong>：回顾 Centaur、Psych-101、OOD 检查（Fig. 3）与神经对齐（Fig. 4），连接到把 LLM 变成认知模型的研究 [13]。
2. <strong>Para 2 更广应用</strong>：把 Fig. 5 扩展到自动化认知科学 [45, 46] 与 in silico 实验原型设计 [47]。
3. <strong>Paras 3–4 未来方向</strong>：探测内部表征（sparse auto-encoders [48]、attention maps [49]）与训练新架构 [50, 51]。
4. <strong>Paras 5–6 局限与路线图</strong>：领域缺口、缺少个体差异、WEIRD 偏差 [56]、纯文本选择偏差 [59]。
5. <strong>Conclusion 批评与综合</strong>：回应怀疑（“attack of the killer bees” [60]）、提及 16 个 cognitive decathlons、指向统一认知理论 [2]。

### Slide 13 · 12.2 How Centaur Engages Literature

| Supporting & Building On（支持与推进） | Limits & Skepticism（局限与质疑） |
|---|---|
| LLM cognitive models [13]: Extends prior work turning LLMs into cognitive models | WEIRD sample bias [56]: Cites Henrich et al. (2010) to admit cultural skew |
| Automated science [45–47]: Connects Fig. 5 to in silico study prototyping | Text-only bias [59]: Notes non-verbal tasks require multimodal models |
| Interpretability [48–51]: Links to sparse auto-encoders, attention maps & NeuroAI | Field resistance [60]: Quotes Vere's “attack of the killer bees” critique |
| Benchmarking [57–58]: Complements BIDS & neural benchmarking standards | Unfinished theory [2]: Concedes Centaur is a step toward Newell's unified theory |

<strong>支持与推进</strong>：LLM 认知模型 [13]——把“把 LLM 变成认知模型”的先前工作向前推进；自动化科学 [45–47]——把 Fig. 5 连接到 in silico 研究原型；可解释性 [48–51]——关联 sparse auto-encoders、attention maps 与 NeuroAI；基准测试 [57–58]——补充 BIDS 与神经基准标准。
<strong>局限与质疑</strong>：WEIRD 样本偏差 [56]——引用 Henrich et al. (2010) 承认文化偏差；纯文本偏差 [59]——非语言任务需要多模态模型；领域抵制 [60]——引用 Vere 的“attack of the killer bees”批评；未完成的统一理论 [2]——承认 Centaur 只是迈向 Newell 统一理论的一步。
{: .zh }

### Slide 14 · 12.2 Close Reading: Handling Limits & Critique

**Pattern A: Concession + Limitation (Para 5)**

> “Finally, although we have already included some cross-cultural and meta-studies [52–55], the current iteration still has a strong bias towards a Western, educated, industrialized, rich and democratic (WEIRD) population [56].”

**Why it works**:

- Opens with a qualifying clause (Session 9!) showing effort already made.
- Names the limitation directly using a landmark citation [56].

**Pattern B: Anticipate Critique + Answer with Data**

> “This could lead to an 'attack of the killer bees' [60]… To mitigate these concerns, the concept of a cognitive decathlon was proposed… we applied Centaur to the equivalent of 16 such cognitive decathlons… and consistently won.”

**Why it works**:

- Names the opposing viewpoint before critics raise it.
- Answers skepticism with concrete empirical evidence (160 tasks = 16 decathlons).

解析：
{: .zh }

- <strong>Pattern A（让步 + 局限）</strong>：先用 *although* 引导的限定从句承认“已经纳入了一些跨文化和元研究”，表明作者不是没有意识到问题；再用 *still has a strong bias towards…* 直接点名局限，并引用标志性文献 Henrich et al. [56]（WEIRD 概念来源）。这种写法比简单说 “our study has limitations” 更具体、更可信。
- <strong>Pattern B（预判批评 + 用数据回应）</strong>：先引用 Vere 的 “attack of the killer bees” 比喻，把潜在批评者的话替他们说出来；然后用 cognitive decathlon 框架 + 16 个等价竞赛的具体结果（“consistently won”）回应。这是 *anticipate the objection and answer it with evidence* 的范例，对应 Lecture 9 的 claim–evidence 结构与 hedging 的分寸。

## 4. Case Study 2: LLM–Brain Alignment (Gao et al., 2025)

### Slide 15 · 12.3 Case Study 2: LLM–Brain Alignment (2025)

<span class="lecture-figure lecture-figure--wide"><img class="fig-raster" src="../../../../../../assets/images/lectures/academic-english/lecture11/s15.png" alt="Gao et al. 实验流程与模型-大脑对齐分析 pipeline"></span>

<p class="lecture-caption">原课件第 15 页：原文 Fig. 1（a 实验流程；b 不同规模 base/fine-tuned LLM 的注意力提取；c 与眼动/fMRI 的 ridge regression 对齐）</p>

**Research Question**: Does scaling (124M to 65B) or instruction tuning (Alpaca, Vicuna, Gemma, Mistral) better align LLMs with human eye-tracking (n = 51) and fMRI (n = 50) during naturalistic reading? (Gao et al., *Nature Computational Science*, 2025)

研究问题：模型规模扩展（124M 到 65B）与指令微调（Alpaca、Vicuna、Gemma、Mistral）哪一个更能让 LLM 在自然阅读中与人类眼动（n = 51）和 fMRI（n = 50）对齐？
{: .zh }

### Slide 16 · 12.3 Core Results: Scaling vs. Fine-Tuning

<span class="lecture-figure lecture-figure--wide"><img class="fig-raster" src="../../../../../../assets/images/lectures/academic-english/lecture11/s16.png" alt="Gao et al. 核心结果：scaling 与 fine-tuning 对眼动/fMRI 对齐的影响"></span>

<p class="lecture-caption">原课件第 16 页：原文 Fig. 3（眼动）与 Fig. 4（fMRI）结果</p>

**Two Core Findings**:

1. **Scaling Wins**: Increasing model size (774M → 65B) significantly improves both eye-saccade (Fig. 3) and fMRI alignment (Fig. 4).
2. **Tuning Adds Zero Gain**: Instruction-tuned models show no alignment advantage over base models of the same size.

两项核心发现：① Scaling 胜出——模型规模从 774M 增至 65B，显著提升眼动（Fig. 3）与 fMRI（Fig. 4）对齐；② 微调没有带来增益——同尺寸的指令微调模型相对 base 模型没有对齐优势。
{: .zh }

### Slide 17 · 12.3 Reading Excerpt A: Scaling Debate (p. 1084)

**Discussion — Paragraph 1 (Excerpts)**:

> “Although past work suggests that the scaling law also applies to LLMs' brain-encoding performance with extensive fMRI data [20, 40], it is still unclear how effective scaling is… when dealing with shorter texts. As GPT-2 has been shown to predict more variance relative to the ceiling in some neuroimaging datasets [41, 42]… smaller models may have reached their performance limits… It has been argued that larger models increasingly diverge from human language-processing patterns [25].
>
> Despite using experimental stimuli and fMRI data that are much smaller in size compared with previous studies [20], we observed consistent improvements in alignment as the model size increased from 774M to 65B, without any apparent diminishing returns. Similar results have also been reported for electrocorticography data during naturalistic listening [21]. This suggests that the scaling law of model–brain alignment holds even with shorter text stimuli and smaller fMRI data.”

第一段摘录的中文：尽管过去的工作表明，缩放定律也适用于大量 fMRI 数据下的 LLM 脑编码表现 [20, 40]，但在处理更短文本时，scaling 到底多有效仍不清楚。由于 GPT-2 在某些神经影像数据集中已经相比 ceiling 解释了更多方差 [41, 42]，较小模型可能已经达到性能上限；也有观点认为较大的模型越来越偏离人类的语言处理模式 [25]。尽管本研究使用的实验刺激与 fMRI 数据规模远小于以往研究 [20]，我们仍观察到随着模型规模从 774M 增到 65B，对齐持续改善，且没有明显的收益递减。自然聆听时的 ECoG 数据也有类似结果 [21]。这表明 model–brain alignment 的 scaling law 即使在更短文本与更小 fMRI 数据上也成立。
{: .zh }

!!! note "Excerpt A 的论证拆解"

    1. <strong>让步（Although…）</strong>：承认 past work 已显示 scaling law，但指出它依赖 extensive fMRI data（[20, 40]）。
    2. <strong>提出 gap</strong>：*it is still unclear how effective scaling is… when dealing with shorter texts*——短文本/小数据集下是否成立未知。
    3. <strong>列反方证据</strong>：GPT-2 已接近 ceiling [41, 42]；larger models may diverge [25]。
    4. <strong>转折（Despite…）</strong>：本研究数据更小，但仍观察到 774M→65B 持续改善、无 diminishing returns。
    5. <strong>外部支持</strong>：ECoG 研究 [21] 有类似结果。
    6. **Hedged conclusion**：*This suggests that…* 把结论限制为“支持 scaling law 在短文本/小 fMRI 数据上成立”，而非绝对断言。

### Slide 18 · 12.3 Reading Excerpt B: Fine-Tuning Debate (p. 1085)

**Discussion — Paragraphs 2–4 (Excerpts)**:

> “…research also showed that fine-tuning language models for narrative summarization can enhance model–brain alignment [44]. However, our regression results… did not reveal any significant improvement for fine-tuned LLMs compared with base models of identical size… Similar findings have been reported by Kuribayashi et al. [34], who showed instruction-tuned LLMs do not beat base LLMs on reading…”
>
> “However, it is possible that different fine-tuning techniques may exhibit a positive effect… Kuribayashi et al. [34] reported that Falcon instruction-tuned LLMs, using supervised tuning rather than RLHF, showed a moderate positive effect…”
>
> “We acknowledge that caution is needed when interpreting these results… realigned weights may better fit brain activity during instruction-following tasks… due to the lack of such openly available neuroimaging datasets, we cannot evaluate fine-tuned LLMs on task-specific brain data.”

中文：…研究还表明，为叙事摘要微调语言模型可增强 model–brain alignment [44]。然而，我们的回归结果……并未发现微调 LLM 相比同尺寸 base 模型有显著提升……Kuribayashi et al. [34] 也报告了类似发现，即指令微调的 LLM 在阅读模拟上并不优于 base LLM。……然而，不同微调技术也可能产生正向效应……Kuribayashi et al. [34] 报告，使用 supervised tuning（而非 RLHF）的 Falcon instruction-tuned LLM 表现出中等程度的正向效应。……我们承认解释这些结果时需要谨慎……重新对齐的权重可能在参与者执行 instruction-following 任务时更好地拟合脑活动；但由于缺乏公开可用的此类神经影像数据集，我们无法在任务特异性脑数据上评估微调 LLM。
{: .zh }

### Slide 19 · 12.3 Guided Reading Questions

- **Structure**: How do the four Discussion paragraphs mirror the paper's two main results (scaling vs. instruction tuning)?
- **Support vs. Contrast**: In Excerpts A & B, which cited studies support Gao et al.'s findings, and which contradict them?
- **Reconciling Conflicts**: How do the authors explain why their null result differs from Aw & Toneva [44] and Falcon [34]?
- **Hedging & Limitations**: Which hedging expressions do the authors use in Para 4 when framing the missing neuroimaging datasets?

引导阅读问题：① 结构——四个 Discussion 段落如何镜像论文的两大结果（scaling vs instruction tuning）？② 支持与对比——摘录 A & B 中哪些引用研究支持/反驳 Gao et al.？③ 调和冲突——作者如何解释其 null result 与 Aw & Toneva [44] 及 Falcon [34] 的差异？④ Hedging 与局限——第四段使用了哪些 hedge 来框定神经影像数据缺失？
{: .zh }

### Slide 20 · 12.3 Guided Reading: Analysis & Key

| Question Focus | Key Evidence from Gao et al. (2025) Discussion |
|---|---|
| Q1. Structure | Para 1 covers Finding 1 (scaling on shorter texts); Paras 2–3 cover Finding 2 (fine-tuning null result); Para 4 links to reasoning LLMs (DeepSeek-R1 [32]) & states dataset limits. |
| Q2. Support vs. Contrast | Supports: Antonello [20] & Hong [21] (scaling); Kuribayashi [34] (no RLHF gain). Contrasts: Fedorenko [41] & Pereira [42] (ceiling); Kuribayashi [25] (divergence); Aw & Toneva [44]. |
| Q3. Reconciling Conflicts | Attributes differences to (a) tuning method (supervised Falcon vs. RLHF vs. narrative summarization) and (b) task mismatch (naturalistic reading vs. instruction-following). |
| Q4. Hedging & Limitations | Uses cautious framing: “We acknowledge that caution is needed…”, “may better fit…”, “it is possible that…”, turning the data gap into a future research direction. |

参考答案：
{: .zh }

1. <strong>结构</strong>：Para 1 对应 Finding 1（短文本上的 scaling）；Paras 2–3 对应 Finding 2（fine-tuning null result）；Para 4 联系推理 LLM（DeepSeek-R1 [32]）并说明数据局限。
2. <strong>支持 vs 对比</strong>：支持——Antonello [20] 与 Hong [21]（scaling）、Kuribayashi [34]（无 RLHF 增益）；对比——Fedorenko [41] 与 Pereira [42]（ceiling）、Kuribayashi [25]（divergence）、Aw & Toneva [44]（narrative summarization 微调有效）。
3. <strong>调和冲突</strong>：归因于 (a) 微调方法不同（supervised Falcon vs. RLHF vs. narrative summarization）与 (b) 任务不匹配（自然阅读 vs instruction-following）。
4. <strong>Hedge 与局限</strong>：*We acknowledge that caution is needed…*、*may better fit…*、*it is possible that…*，并把数据缺口转化为未来研究方向。

## 5. 模板、要点与来源

### Slide 21 · Matching Results with Literature (Template)

1. **State the Core Result**: Recap one key finding concisely without repeating raw table numbers.
2. **Connect Supporting Studies**: Show convergence (*Consistent with…*, *Similar findings were reported by…*) and highlight shared mechanisms.
3. **Engage Contrasting Studies**: Address conflicting findings (*In contrast to…*, *However…*) and explain why they differ (sample, task, method, or condition).
4. **Hedge & Frame Limitations**: Acknowledge boundaries candidly (e.g., WEIRD bias, reverse causality, missing datasets) and propose concrete next steps.

四步模板：① 陈述核心结果（简洁回顾，不重复原始表格数字）；② 连接支持研究（*Consistent with…*, *Similar findings were reported by…*）并指出共同机制；③ 回应对比研究（*In contrast to…*, *However…*）并解释差异（样本、任务、方法或条件）；④ 用 hedge 框定局限并给出具体的下一步。
{: .zh }

### Slide 22 · Points to Note in Writing the Discussion

- mirror the order of your core Results in the Discussion
- engage both supporting and contradicting studies
- explain discrepancies through mechanisms or conditions
- use hedging to frame limitations and future work

> ➤ **Results report what happened; Discussion explains why it matters.**
>
> ➤ **Literature is a conversation, not a list of summaries.**
>
> ➤ **Connect every citation to a specific finding or limitation.**

要点：Discussion 的顺序与核心 Results 对应；同时回应支持与反驳研究；用机制或条件解释分歧；用 hedge 框定局限与未来工作。Results 报告发生了什么，Discussion 解释为什么重要；文献是一场对话，不是摘要清单；每条引用都要连接到具体发现或局限。
{: .zh }

### Slide 23 · Sources

- Binz, M., Akata, E., Bethge, M., et al. (2025). A foundation model to predict and capture human cognition. *Nature*, 644, 1002–1009.
- Gao, C., Ma, Z., Chen, J., Li, P., Huang, S., & Li, J. (2025). Increasing alignment of large language models with language processing in the human brain. *Nature Computational Science*, 5, 1080–1090.
- Diener, E., & Chan, M. Y. (2011). Happy People Live Longer: Subjective Well-Being Contributes to Health and Longevity. *Applied Psychology: Health and Well-Being*, 3(1), 1–43.
- Ng, T. P., et al. (2023). Happy people live longer because they are healthy people. *BMC Geriatrics*, 23, 444.
- Frey, B. S., & Stutzer, A. (2000). Happiness Prospers in Democracy. *Journal of Happiness Studies*, 1(1), 79–102.
- Van de Vliert, E., & Postmes, T. (2014). Democracy Does Not Promote Well-Being Except in Rich Countries With Demanding Climates. *Journal of Cross-Cultural Psychology*, 45(8), 1179–1195.
- Esaiasson, P., Dahlberg, S., & Kokkonen, A. (2020). In pursuit of happiness: Life satisfaction drives political support. *European Journal of Political Research*, 59(1), 25–44.
- Course OLS Regression & Visualization Dataset (Session 12 Attachments: Happiness, Life_exp, Democracy; N = 152).

## 写作方法总结：Discussion 的“匹配—解释—限定”链

| 步骤 | 功能 | 常用句型 | 常见错误 |
|---|---|---|---|
| 1. 回顾核心结果 | 让读者记起你要讨论哪个 R | *Our results show that…; Consistent with X, we find…* | 重复整张表数字 |
| 2. 连接支持文献 | 表明结果与领域共识一致/提供机制 | *Consistent with…; In line with…; Corroborates…* | 只列文献不说明关系 |
| 3. 回应反驳/差异 | 显示你认真对待不同证据 | *In contrast to…; Unlike…; Whereas…* | 把前人研究一句“wrong”打发 |
| 4. 解释差异 | 从样本、任务、方法、条件找原因 | *This discrepancy may be due to…; A possible explanation is…* | 不解释，或归因于“对方错了” |
| 5. 用 hedge 限定 | 把结论限制在证据允许范围 | *suggests, may, it is possible that…* | Results 说“证明”，Discussion 说“可能”前后矛盾 |
| 6. 局限与未来 | 把限制转成下一步 | *We acknowledge that…; Due to the lack of…, future work should…* | 空泛 *more research is needed* |

## 自测与解析（自拟练习）

以下为<strong>自拟练习（非课件原题）</strong>；答案折叠。

### 练习 1 · 匹配文献立场

假设你的研究发现“睡眠时长与考试成绩呈倒 U 型关系，7–8 小时最佳”。判断下列（虚构）研究属于支持、反驳还是 nuancing，并写出一个连接句：
A. “Sleep deprivation impairs cognitive performance.”
B. “Longer sleep always improves academic outcomes.”
C. “The benefit of sleep depends on task type and age.”

??? note "参考答案"

    A：<strong>支持</strong>（可写 *Consistent with A, we find that shorter sleep is associated with lower performance.*）
    B：<strong>反驳</strong>（可写 *In contrast to B, our results show that beyond 8 hours, longer sleep does not improve—and may reduce—performance.*）
    C：<strong>nuancing / 条件限定</strong>（可写 *In line with C, our inverted-U pattern suggests that the optimal sleep duration may depend on task and age.*）

### 练习 2 · 识别 Discussion 段落中的 Move

阅读 Lecture 11 Slide 6 的 OLS 段落，标出每句的 Move（Match R1 / Engage R2+R3 / Explain & Hedge），并指出至少两处 hedge。

??? note "参考答案"

    第 1 句：Match R1（Consistent with Chen & Park… contrasting with Kowalski…）；第 2 句：Engage R2+R3（More notably, in contrast to Miller…, we find… paired with…）；第 3 句：Explain & Hedge（In line with Alvarez…, this crossover… suggests that… may…）。Hedge：*suggests*、*may enhance*；另外 *contrasting with* 是礼貌的对比框架。

### 练习 3 · 改写“打发式”冲突

把下面的弱句改写为学术、建设性的对比：
> Aw & Toneva (2023) claimed fine-tuning improves brain alignment, which is wrong because our LLaMA models showed no improvement.

??? note "参考答案"

    *Whereas Aw & Toneva (2023) observed gains from narrative-summarization tuning, our instruction-tuned models showed no advantage, suggesting that the type of fine-tuning may matter.*（先承认对方发现，再报告自己的 null result，用 *suggesting that… may* 解释差异而非宣称对方错误。）

### 练习 4 · 解释一个 null result

为什么 Gao et al. 在自然阅读任务中没有发现 instruction tuning 的优势？请从 (a) 微调方法 (b) 任务匹配 两个角度各写一句解释（使用 hedge）。

??? note "参考答案"

    (a) *It is possible that different fine-tuning techniques—such as supervised tuning or narrative summarization—may affect brain alignment differently from RLHF-based instruction tuning.*
    (b) *Naturalistic passive reading does not require instruction-following, so instruction-tuned weights may better fit brain activity in task-specific instruction-following paradigms.*

### 练习 5 · 写局限并指向未来

为一项“只在 WEIRD 大学生样本上、仅用文本实验”的认知研究写 2 句局限 + 1 句未来方向，要求使用 *although* 让步与至少一个 hedge。

??? note "参考答案（不唯一）"

    *Although our sample provides a controlled test of learning, it is biased toward Western, educated, industrialized, rich and democratic (WEIRD) participants. Moreover, the text-only design may miss non-verbal aspects of cognition. Future studies should include more diverse populations and multimodal tasks to test whether these findings generalize.*（用了 although 让步、may miss 的 hedge，以及具体未来方向。）

### 练习 6 · 模板应用

用 Slide 21 的四步模板，为“Brain Alignment”写一段 80–120 词的 Discussion 开头，要求包含 1 个支持研究、1 个对比研究和 1 个 limitation。

??? note "参考答案（不唯一）"

    *We found that alignment with human eye movements and fMRI activity improved consistently as model size increased from 774M to 65B, whereas instruction tuning yielded no additional gain. Consistent with Antonello et al. [20] and Hong et al. [21], this suggests that scaling laws extend to shorter texts and smaller fMRI datasets. In contrast to Aw & Toneva [44], who reported gains from narrative-summarization tuning, our RLHF instruction-tuned models showed no advantage, possibly because naturalistic reading does not require instruction-following. We acknowledge, however, that the lack of task-specific neuroimaging data limits our ability to evaluate fine-tuned models in instruction-following settings.*

## 重点词汇 · Key Vocabulary

| English | 中文 | 说明 / 搭配 |
|---|---|---|
| Discussion | 讨论 | 解释结果意义、与文献对话 |
| core result / finding | 核心结果/发现 | mirror the order of core Results |
| supporting literature | 支持性文献 | confirms same direction/pattern |
| contrasting literature | 对比/反驳性文献 | opposite, null, or conditional effect |
| nuancing literature | 补充限定文献 | boundary conditions |
| external validity | 外部效度 | strengthens credibility and external validity |
| boundary condition | 边界条件 | context, sample, method |
| reverse causality | 反向因果 | happiness → longevity |
| causal direction | 因果方向 | challenge causal direction |
| null result | 零结果 | no significant effect |
| reconcile | 调和 | reconcile conflicting findings |
| discrepancy | 差异；不一致 | explain discrepancies through mechanisms or conditions |
| corroborate | 佐证 | Similar findings have been reported by… |
| converge / convergence | 汇聚；一致 | show convergence |
| hedge | 模糊限制语 | suggests, may, it is possible that |
| overclaim / overclaiming | 过度断言 | Draft 1: prove once and for all |
| dismissive | 轻率否定的 | Dismissive Conflict |
| laundry-list citations | 罗列式引用 | Listing Instead of Synthesizing |
| synthesis | 综合 | synthesize, don't list |
| limitation | 局限 | WEIRD bias, reverse causality, missing datasets |
| future direction | 未来方向 | concrete next steps |
| steelman | 钢人论证（先强化对方立场） | steelman opposing expectations before pivoting |
| cognitive decathlon | 认知十项全能 | 10 experiments benchmark framework |
| in silico prototyping | 计算机模拟原型设计 | automated cognitive science |
| sparse auto-encoder | 稀疏自编码器 | probing representations |
| ECoG | 皮层脑电 | electrocorticography |
| ceiling | 上限；天花板 | noise ceiling for model fit |
| diminishing returns | 收益递减 | without apparent diminishing returns |
| model–brain alignment | 模型—大脑对齐 | ridge regression prediction of brain/behavior |
| instruction tuning | 指令微调 | RLHF, supervised tuning |
| RLHF | 人类反馈强化学习 | reinforcement learning from human feedback |
| naturalistic reading | 自然阅读 | self-paced sentence reading |
| paraphrase | 改写 | instruction “Please paraphrase this sentence” |

## 相关页面

- [Lecture 9 主张与证据](09-claims-and-evidence.md)：hedging、图表描述与 Results/Discussion 模板
- [Lecture 10 Method](10-method.md)：Methods 的写法与公式推理
- [Lecture 12 Discussion II (Alignment)](12-discussion-alignment.md)：Gao et al. 工作坊、null result、冲突调和与修辞 Moves
- [Human Cognition 论文精读](../期末复习/02-human-cognition.md)：Centaur 的完整讨论与局限
- [Brain Alignment 论文精读](../期末复习/03-brain-alignment.md)：Gao et al. 完整原文、alignment 定义与边界
- [QLoRA 论文精读](../期末复习/01-qlora.md)：方法论文的 Limitations/Discussion 写法
- [期末复习讲义总览](../期末复习讲义.md)
