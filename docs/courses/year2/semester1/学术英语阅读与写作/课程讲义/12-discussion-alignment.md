---
title: Lecture 12 Writing the Discussion II (Alignment)
comments: true
---

<style>
.md-typeset table:not([class]) td:first-child,
.md-typeset table:not([class]) th:first-child { white-space: normal; }
</style>

# Lecture 12 · Writing the Discussion II (Alignment)

<div class="lecture-hero">
<p class="lecture-hero__fr">Workshop on Gao et al. (2025): control checks · null results · reconciling conflicts · rhetorical moves</p>
<p class="lecture-badge">LECTURE 12 · 讨论 II</p>
<p class="lecture-hero__meta">学术英语阅读与写作 · 课件来源：Lecture12 Writing the Discussion - Matching Results with Literature II (Alignment).pptx（21 张）</p>
</div>

!!! info "阅读说明"

    本讲是 [Lecture 11](11-discussion.md) 的续讲与工作坊，以 Gao et al. (*Nature Computational Science*, 2025) 为唯一案例。Lecture 11 已系统讲过 Discussion 的基本结构、支持/反驳文献匹配、OLS 示例、Centaur 的讨论结构与 Alignment 的初步结果；本讲只展开<strong>新增内容</strong>：Fig. 2 控制检查、如何讨论 null result（零结果）、三类冲突调和策略、修辞 Moves 标注、Language Toolkit、弱稿改写，以及结合原文对 alignment 等术语的准确解释。课件中的 Alignment 案例即 [Brain Alignment 论文精读](../期末复习/03-brain-alignment.md) 一文。

!!! tip "本讲学习目标（Learning Objectives）"

    - Map empirical findings and control checks onto a Discussion structure：把实证结果与控制检查映射到 Discussion 结构。
    - Classify cited literature by rhetorical role: *support, challenge, nuance, or gap*：按修辞功能给引用文献分类。
    - Practice reconciling conflicting studies and rewriting weak Discussion drafts：练习调和冲突研究与改写薄弱 Discussion 草稿。

## 0. 与 Lecture 11 的分工

| Lecture 11 已覆盖 | Lecture 12 新增展开 |
|---|---|
| Discussion 四步模板（陈述结果—连接支持—回应对比—hedge 局限） | 用一个完整工作坊把四步变成可操作的阅读与写作任务 |
| OLS 三结果 + 虚构/真实文献练习 | Gao et al. 的 Fig. 2 控制检查：微调确实改变权重，却为何未提升脑对齐？ |
| Centaur Discussion 结构（p. 1008）与 Pattern A/B | How to discuss a null result：先 steelman 预期，再 pivot 并佐证 |
| Alignment 案例的初步结果（scaling wins / tuning no gain） | 三类调和策略、五类 rhetorical moves、Language Toolkit、三份弱稿改写 |
| Matching Results with Literature 模板 | Discussion Writing Checklist 与 “null results are valuable when framed against strong literature” |

## 1. 工作坊议程与实验流程

### Slide 3 · Workshop Agenda & Reading Roadmap (45 min)

| Workshop Part | Slides | Original Paper Section to Read (Gao et al., 2025) | Time |
|---|---|---|---|
| Part 1: Results & Control Check | 4–6 | Results & Methods (pp. 1081–1084, Figs. 1–4) | 16 min |
| Part 2: Discussion Map & Task 1 | 7–9 | Discussion Intro & References (pp. 1084–1085, 1088–1089) | 20 min |
| Part 3: Deep Dives & Task 2 | 10–14 | Discussion Paras 1–4 Full Text (pp. 1084–1085) | 30 min |
| Part 4: Language, Task 3 & Wrap-Up | 15–20 | Discussion Paras 3–4 & Closing (p. 1085) | 24 min |
| Total Workshop Time | 4–21 | Full Results-to-Discussion Walkthrough + 3 Practice Tasks | 90 min |

工作坊四个部分：结果与控制检查 → 讨论结构与任务 1 → 深入阅读与任务 2 → 语言工具、任务 3 与总结。表中列出每部分对应原论文页码（pp. 1081–1085）与建议时长。阅读原文时可直接对照 [Brain Alignment 论文精读](../期末复习/03-brain-alignment.md) 的章节分页。
{: .zh }

### Slide 4 · 1. Study Overview & Experimental Pipeline

<span class="lecture-figure lecture-figure--wide"><img class="fig-raster" src="../../../../../../assets/images/lectures/academic-english/lecture12/s04.png" alt="Gao et al. 实验流程与分析 pipeline"></span>

<p class="lecture-caption">原课件第 4 页：Gao et al. 原文 Fig. 1（实验流程、注意力提取与眼动/fMRI 对齐 pipeline）</p>

**Study Design**: Compared 14 LLMs (GPT-2 124M–1.5B, LLaMA 7B–65B, Alpaca, Vicuna, Gemma-Instruct, Mistral-Instruct) against human eye-tracking (n = 51) and fMRI (n = 50) on 5 STEM articles, plus a 20-min Chinese audiobook fMRI test.

研究设计：比较 14 个 LLM（GPT-2 124M–1.5B、LLaMA 7B–65B、Alpaca、Vicuna、Gemma-Instruct、Mistral-Instruct）与人类在 5 篇 STEM 文章上的眼动（n = 51）和 fMRI（n = 50），另加一个 20 分钟中文有声书 fMRI 测试。
{: .zh }

> Read: Results & Methods, pp. 1081–1082 (Fig. 1 & Table 1) | Time: 4 min

### Slide 5 · 1. Control Check: Did Fine-Tuning Change the Models?

<span class="lecture-figure lecture-figure--wide"><img class="fig-raster" src="../../../../../../assets/images/lectures/academic-english/lecture12/s05.png" alt="Gao et al. 控制检查 Fig. 2"></span>

<p class="lecture-caption">原课件第 5 页：原文 Fig. 2 注意力矩阵对比（NWP loss、指令敏感性、trivial patterns）</p>

**Why Fig. 2 Matters for the Discussion**:

- **NWP Loss (a)**: Larger base models lower loss; fine-tuning does not.
- **Trivial Patterns (d)**: Larger models rely less on trivial word-position patterns.
- **Instruction Sensitivity (c)**: Fine-tuned models diverge strongly when instructions are added—base LLaMA does not!
- **Key Puzzle**: Fine-tuning clearly changed model weights—so why didn't brain alignment improve?

为什么 Fig. 2 对 Discussion 重要：① NWP loss（a）——base 模型越大 loss 越低，微调没有降低测试刺激上的 NWP loss；② trivial patterns（d）——较大模型更少依赖“关注前一词/当前词/句首词”等 trivial patterns；③ instruction sensitivity（c）——加入指令后微调的注意力矩阵显著变化，而 base LLaMA 不受影响；④ 关键谜题：微调明明改变了模型权重（甚至让模型对指令敏感），为什么脑对齐没有改善？
{: .zh }

!!! note "控制检查（control check）是什么，为什么关键"

    控制检查是 Method/Results 中用来排除替代解释的辅助分析。这里作者要排除“微调根本没起作用”这一解释：如果微调后模型连指令敏感性都没有变化，那么“brain alignment 没提升”就只是因为它没有被改动。Fig. 2c 证明微调确实重塑了权重并对指令敏感，于是 null result 才成为一个真正需要讨论的发现：<strong>权重变了，但跟自然阅读时的脑活动并没有更对齐。</strong>这就把 Discussion 的焦点从“方法没生效”转到“为什么改了权重仍不对齐”——引出任务不匹配等解释。

> Read: Results: Attention Matrix Comparisons, pp. 1082–1083 (Fig. 2) | Time: 6 min

### Slide 6 · 1. Two Core Findings: Scaling vs. Fine-Tuning

<span class="lecture-figure lecture-figure--wide"><img class="fig-raster" src="../../../../../../assets/images/lectures/academic-english/lecture12/s06.png" alt="Gao et al. 两项核心结果 Fig. 3 与 Fig. 4"></span>

<p class="lecture-caption">原课件第 6 页：原文 Fig. 3（眼动对齐）与 Fig. 4（fMRI 对齐）</p>

**Core Empirical Results**:

- **Finding 1 (Scaling)**: From 774M to 65B, larger LLMs significantly improve eye-saccade (Fig. 3a) and bilateral temporal-parietal fMRI alignment (Fig. 4).
- **Finding 2 (Tuning)**: Instruction-tuned LLMs show no alignment gain over same-size base models—even across reading sections (Fig. 3b) or Q&A fMRI.

核心实证结果：① Finding 1（Scaling）——从 774M 到 65B，更大的 LLM 显著改善眼动（Fig. 3a）与双侧颞顶叶的 fMRI 对齐（Fig. 4）；② Finding 2（Tuning）——指令微调模型相对同尺寸 base 模型没有对齐增益，即使在阅读的不同区段（Fig. 3b）或问答 fMRI 中也是如此。
{: .zh }

> Read: Results: Scaling & Instruction Tuning, pp. 1083–1084 (Figs. 3–4) | Time: 6 min

## 2. Results → Discussion 映射与任务 1

### Slide 7 · 2. Mapping Results to Discussion Structure

| Paragraph | Core Result / Focus | How Literature Is Matched |
|---|---|---|
| Para 1 (pp. 1084–85) | Finding 1: Scaling holds on shorter texts & smaller fMRI | Extends scaling studies [20, 40]; counters ceiling [41, 42] & divergence [25] claims; corroborates with ECoG [21]. |
| Para 2 (p. 1085) | Setup for Finding 2: Why tuning might have helped | Cites efficiency & alignment gains [26–29], next-word prediction [2, 8, 43], and narrative summarization tuning [44]. |
| Para 3 (p. 1085) | Finding 2: Null effect of instruction tuning | Corroborates with Kuribayashi et al. [34]; reconciles conflicting Falcon supervised-tuning result [34]. |
| Para 4 (p. 1085) | Timely relevance & dataset limitation | Connects to reasoning LLMs (DeepSeek-R1 [32]); links back to Fig. 2c weight shift; notes missing task-specific fMRI. |

Results 与 Discussion 的映射：Para 1 对应 Finding 1（短文本/小 fMRI 上 scaling 仍成立）——扩展 scaling 研究 [20, 40]，反驳 ceiling [41, 42] 与 divergence [25] 观点，并用 ECoG [21] 佐证；Para 2 为 Finding 2 做铺垫（为什么微调本可能有帮助）——引用效率与对齐增益 [26–29]、next-word prediction [2, 8, 43]、narrative summarization tuning [44]；Para 3 报告 Finding 2 的 null effect——用 Kuribayashi et al. [34] 佐证，并调和 Falcon supervised tuning 的冲突结果；Para 4 说明时效性与数据局限——联系 DeepSeek-R1 [32]、回扣 Fig. 2c 的权重改变、指出缺少 task-specific fMRI。
{: .zh }

### Slide 8 · Task 1: Classify Cited Studies by Title

**Instructions**: From each real title cited in Gao et al. (2025), decide: (a) Scaling (F1) or Fine-Tuning (F2)? (b) Support or Challenge? (8 min, in pairs)

1. “Scale matters: large language models with billions (rather than millions) of parameters better match neural representations of natural language” (Hong et al., 2024 [21])
2. “Context limitations make neural language models more human-like” (Kuribayashi et al., 2022 [25])
3. “Training language models to summarize narratives improves brain alignment” (Aw & Toneva, 2023 [44])
4. “Why does surprisal from larger transformer-based language models provide a poorer fit to human reading times?” (Oh & Schuler, 2023 [22])
5. “Lower perplexity is not always human-like” (Kuribayashi et al., 2021 [23])

任务 1：根据题名判断每篇真实文献对应 (a) Scaling（F1）还是 Fine-Tuning（F2）；(b) 支持还是挑战 Gao et al. 的发现。
{: .zh }

### Slide 9 · Task 1: Classification Key & Discussion Role

| Cited Study | Target | Stance | How Gao et al. Use It |
|---|---|---|---|
| 1. Hong et al. (2024) [21] | Scaling (F1) | Supports | Cross-modal ECoG corroboration: billions of parameters match brain data better than millions. |
| 2. Kuribayashi et al. (2022) [25] | Scaling (F1) | Challenges | Argues larger context/scale diverges from humans—Gao et al. counter this with 774M→65B gains. |
| 3. Aw & Toneva (2023) [44] | Fine-Tuning (F2) | Challenges | Shows task-specific narrative summarization tuning helps—contrasts with Gao et al.'s null RLHF result. |
| 4. Oh & Schuler (2023) [22] | Scaling (F1) | Challenges | Larger LLM surprisal fits reading times worse—motivates the debate over cognitive plausibility. |
| 5. Kuribayashi et al. (2021) [23] | Scaling (F1) | Challenges | Lowest perplexity ≠ best cognitive model—frames why scaling needed direct eye/fMRI testing. |

答案与讨论角色：① Hong et al. (2024) [21] 对应 Scaling（F1），<strong>支持</strong>——跨模态 ECoG 证据表明十亿级参数比百万级参数更匹配脑数据；② Kuribayashi et al. (2022) [25] 对应 Scaling（F1），<strong>挑战</strong>——认为更大上下文/规模偏离人类，Gao et al. 用 774M→65B 的提升回应；③ Aw & Toneva (2023) [44] 对应 Fine-Tuning（F2），<strong>挑战</strong>——表明特定任务（叙事摘要）微调有帮助，与 Gao et al. 的 null RLHF 结果对比；④ Oh & Schuler (2023) [22] 对应 Scaling（F1），<strong>挑战</strong>——更大 LLM 的 surprisal 对阅读时间的拟合更差，引出认知合理性争论；⑤ Kuribayashi et al. (2021) [23] 对应 Scaling（F1），<strong>挑战</strong>——最低 perplexity 不等于最好的认知模型，说明为什么需要直接做眼动/fMRI 测试。
{: .zh }

> Read: Discussion Para 1 & Para 3, pp. 1084–1085 | Time: 6 min (Debrief)

## 3. 深入阅读：Scaling 辩论、Null Result 与冲突调和

### Slide 10 · 3. Matching Literature: The Scaling Debate (Para 1)

| Supporting & Extending（支持与扩展） | Skeptical / Contrasting（怀疑与对比） |
|---|---|
| Antonello et al. [20] & Gu et al. [40]: Showed scaling laws with extensive fMRI data | Fedorenko [41] & Pereira [42]: GPT-2 already neared ceiling on some datasets → possible limit |
| Hong et al. [21]: Found similar scaling gains in ECoG during naturalistic listening | Kuribayashi et al. [25]: Argued larger models increasingly diverge from human processing |
| **Gao et al.'s Move**: Extends [20] to shorter STEM texts & smaller fMRI datasets (774M → 65B) | **Gao et al.'s Move**: Answers skepticism with consistent gains and no diminishing returns |

Scaling 辩论（Para 1）：支持与扩展——Antonello et al. [20] 与 Gu et al. [40] 在大规模 fMRI 数据上展示 scaling law；Hong et al. [21] 在自然聆听的 ECoG 中发现类似 scaling 增益；Gao et al. 的推进——把 [20] 扩展到更短的 STEM 文本与更小的 fMRI 数据集（774M→65B）。怀疑与对比——Fedorenko [41] 与 Pereira [42] 指出 GPT-2 在某些数据集上已接近 ceiling，可能达到上限；Kuribayashi et al. [25] 认为更大模型越来越偏离人类处理；Gao et al. 的回应——用持续增益且无收益递减来回应质疑。
{: .zh }

### Slide 11 · 3. How to Discuss a Null Result (Paras 2–3)

**Step 1 — Steelman the Expectation (Para 2)**

- Explain why fine-tuning matters: Enhances usability without huge compute [26–29]; fixes intent mismatch [27].
- Cite supportive prior evidence: Aw & Toneva [44] showed narrative-summarization fine-tuning improves brain alignment.
- Formulate the plausible hypothesis: Fine-tuned models *might* contain richer discourse & pragmatic information.

**Step 2 — Pivot & Corroborate (Para 3)**

- Pivot cleanly: “However, our regression results… did not reveal any significant improvement…”
- Rule out counter-explanations: Checked reading progression over time (Fig. 3b) and Q&A fMRI—still no consistent gain.
- Corroborate null result: “Similar findings have been reported by Kuribayashi et al. [34]…”

如何讨论 null result：<strong>Step 1 先强化“预期”</strong>（steelman the expectation）——解释微调为何重要（无需巨大算力即可提升可用性 [26–29]；修正意图不匹配 [27]）；引用支持性先前证据（Aw & Toneva [44] 表明 narrative summarization 微调改善脑对齐）；提出合理假设（微调模型*might* 包含更丰富的语篇与语用信息）。<strong>Step 2 转折并佐证</strong>——用 *However, our regression results… did not reveal any significant improvement…* 干净地转折；排除替代解释（检查随时间推进的阅读进展 Fig. 3b 与 Q&A fMRI，仍无一致增益）；用 Kuribayashi et al. [34] 的类似发现佐证 null result。
{: .zh }

!!! tip "为什么先 steelman 再报告 null result"

    如果你的 null result 看起来像是“本来就没什么好期待的”，读者会认为它没有信息量。先认真说明为什么理性的人会期待微调有效（理论 + 前人证据 + 合理机制），再报告“然而我们的数据没有显示这种效果”，这个 null result 才成为对领域有意义的发现：它挑战了一个有根据的预期，并需要解释（方法不同？任务不匹配？）。这也是 Lecture 11 “Literature is a conversation” 的具体做法。

### Slide 12 · 3. Three Strategies to Reconcile Conflicts

| Reconciliation Strategy | Conflicting Evidence | How Gao et al. Explain Both |
|---|---|---|
| 1. Scope / Data / Boundary | Fedorenko [41] & Pereira [42] (GPT-2 near ceiling on simpler datasets) | Show scaling (774M→65B) still yields gains even on shorter texts and smaller fMRI data—ceiling was not reached. |
| 2. Methodological Difference | Aw & Toneva [44] (narrative tuning) & Falcon [34] (supervised tuning) showed gains | Distinguish fine-tuning techniques: RLHF instruction tuning vs. supervised tuning or narrative summarization. |
| 3. Task / Context Mismatch | Fig. 2c proved fine-tuned weights ARE sensitive to instructions | Naturalistic passive reading does not require instruction-following; task-specific fMRI data may show a different pattern. |

三类调和冲突的策略：① <strong>范围/数据/边界</strong>——针对 GPT-2 已接近 ceiling 的质疑，说明 774M→65B 在更短文本、更小 fMRI 数据上仍有增益，ceiling 并未达到；② <strong>方法差异</strong>——区分微调技术：RLHF instruction tuning vs supervised tuning 或 narrative summarization；③ <strong>任务/语境不匹配</strong>——Fig. 2c 证明微调权重确实对指令敏感，但自然被动阅读不需要 instruction-following，task-specific fMRI 可能出现不同模式。
{: .zh }

!!! note "调和冲突的三步思考模板"

    1. <strong>是数据/范围问题吗？</strong>（样本更小、文本更短、数据集不同、ceiling 效应）
    2. <strong>是方法/操作化不同吗？</strong>（RLHF vs supervised tuning vs narrative summarization；指标/模型层/注意力头）
    3. <strong>是任务/语境不同吗？</strong>（自然阅读 vs 指令跟随；被动观看 vs 主动任务；不同语言/模态）

    写作时可套用：*A possible explanation for this discrepancy is that…* / *These findings may differ because…* / *Unlike X, our study focused on…*，避免简单说 “X is wrong”。

### Slide 13 · Task 2: Annotate Rhetorical Moves (p. 1085)

Label sentences [1]–[5] using: (A) State Null Result (B) Corroborate (C) Concede Exception (D) Hedge Caution (E) Limitation & Future Work (6 min, in pairs)

> [1] However, our regression results with human behavioral and neural patterns did not reveal any significant improvement in alignment for fine-tuned LLMs compared with base models of identical size.
>
> [2] Similar findings have been reported by Kuribayashi et al. [34], who demonstrated that instruction-tuned and prompted LLMs do not provide better estimates than base LLMs when simulating human reading behavior.
>
> [3] However, it is possible that LLMs using different fine-tuning techniques may exhibit a positive effect… Kuribayashi et al. [34] reported that Falcon instruction-tuned LLMs… showed a moderate positive effect.
>
> [4] We acknowledge that caution is needed when interpreting these results… these realigned model weights may better fit brain activity patterns where participants performed instruction-following tasks.
>
> [5] However, due to the lack of such openly available neuroimaging datasets, we cannot evaluate the fine-tuned LLMs on these task-specific brain data. This gap leaves the potential for future research…

任务 2：用 (A) State Null Result（陈述零结果）、(B) Corroborate（佐证）、(C) Concede Exception（承认例外）、(D) Hedge Caution（谨慎限定）、(E) Limitation & Future Work（局限与未来工作）标注 [1]–[5]。
{: .zh }

### Slide 14 · Task 2: Rhetorical Move Analysis & Key

| Sentence | Rhetorical Move | Key Linguistic Signal & Function |
|---|---|---|
| [1] | (A) State Null Result | “However, our regression results… did not reveal…” — Clean pivot from Para 2's expectation to the paper's finding. |
| [2] | (B) Corroborate | “Similar findings have been reported by…” — Anchors the null result in independent peer-reviewed work [34]. |
| [3] | (C) Concede Exception | “However, it is possible that… may exhibit…” — Hedges and notes Falcon's supervised tuning exception. |
| [4] | (D) Hedge Caution | “We acknowledge that caution is needed… may better fit…” — Prevents overgeneralizing beyond passive reading. |
| [5] | (E) Limitation & Future | “due to the lack of… This gap leaves the potential for future research…” — Turns a data constraint into a research call. |

答案与语言信号：[1] **(A) State Null Result**——*However, our regression results… did not reveal…* 从 Para 2 的预期干净转折到本文发现；[2] **(B) Corroborate**——*Similar findings have been reported by…* 把零结果锚定在独立同行评议工作 [34] 上；[3] **(C) Concede Exception**——*However, it is possible that… may exhibit…* 用 hedge 指出 Falcon supervised tuning 的例外；[4] **(D) Hedge Caution**——*We acknowledge that caution is needed… may better fit…* 防止把结论过度推广到被动阅读之外；[5] **(E) Limitation & Future**——*due to the lack of… This gap leaves the potential for future research…* 把数据限制转成研究呼吁。
{: .zh }

## 4. 语言工具、影响扩展与局限框定

### Slide 15 · 4. Language Toolkit: Matching Literature

| Function | Signal Frame (Gao et al.) | Effect on the Reader |
|---|---|---|
| Frame a Gap | “Although past work suggests…, it is still unclear…” | Credits prior studies while justifying why your experiment is needed. |
| Show Convergence | “Similar results have also been reported…” / “contributing to the existing literature on…” | Positions your finding within an established body of evidence. |
| Contrast / Pivot | “It has been argued that…” / “However, our regression results did not reveal…” | Introduces an opposing claim neutrally before presenting your data. |
| Hedge & Limit | “We acknowledge that caution is needed…” / “This gap leaves the potential for future research…” | Signals scientific rigor and turns limitations into forward momentum. |

语言工具箱：① **Frame a Gap**——*Although past work suggests…, it is still unclear…* 先肯定先前研究再说明为什么需要你的实验；② **Show Convergence**——*Similar results have also been reported… / contributing to the existing literature on…* 把发现放进既有证据体系；③ **Contrast / Pivot**——*It has been argued that… / However, our regression results did not reveal…* 先中立地引入对立观点再给出自己的数据；④ **Hedge & Limit**——*We acknowledge that caution is needed… / This gap leaves the potential for future research…* 显示科学严谨性并把局限转化为前进动力。
{: .zh }

### Slide 16 · 4. Broadening Impact & Framing Limits (Para 4)

**Move A: Connect to the Current Landscape**

> “Our findings… are particularly relevant in the current landscape, where reasoning LLMs such as DeepSeek-R1 [32] exhibited superior performance with similar or fewer activated parameters…”

**Takeaway**: Link your lab finding to a timely real-world trend so readers immediately see why it matters beyond your dataset.

**Move B: Explain the Exact Boundary Condition**

> “As instruction tuning effectively realigned the model weights in response to instructions [Fig. 2c]… due to the lack of such openly available neuroimaging datasets, we cannot evaluate fine-tuned LLMs on these task-specific brain data.”

**Takeaway**: Tie your limitation back to your own evidence (Fig. 2c) and define the exact next experiment needed.

<strong>Move A（连接当前研究格局）</strong>：把实验室发现与最新趋势联系——*Our findings… are particularly relevant in the current landscape, where reasoning LLMs such as DeepSeek-R1 [32] exhibited superior performance with similar or fewer activated parameters…* 让读者看到它超越当前数据集的意义。
<strong>Move B（解释确切边界条件）</strong>：把局限回扣自己的证据（Fig. 2c 说明指令微调确实重塑了权重）并明确下一步实验——由于缺乏公开的任务特异性神经影像数据，无法在 task-specific brain data 上评估微调 LLM。
{: .zh }

## 5. 任务 3：改写弱稿与检查清单

### Slide 17 · Task 3: Upgrade Weak Discussion Drafts

**Task**: Each student draft below has a common Discussion flaw. Identify the flaw and rewrite it using Gao et al.'s moves (hedging, reconciliation, and clear literature linking). (10 min, in pairs)

- **Draft 1 (Overclaiming)**: “Our results prove once and for all that instruction tuning is completely useless for modeling the human brain.”
- **Draft 2 (Dismissive Conflict)**: “Aw & Toneva (2023) claimed fine-tuning improves brain alignment, which is wrong because our LLaMA models showed no improvement.”
- **Draft 3 (Laundry-List Citations)**: “Antonello et al. (2023) studied scaling. Hong et al. (2024) studied ECoG. Kuribayashi et al. (2022) studied context limits. Our models improved from 774M to 65B.”

任务 3：每份学生草稿都有典型 Discussion 缺陷，请指出并利用 Gao et al. 的 moves（hedging、调和、清晰文献连接）改写。
{: .zh }

### Slide 18 · Task 3: Suggested Academic Rewrites

| Draft | Main Flaw | Improved Academic Rewrite |
|---|---|---|
| Draft 1 | Overclaiming / No Hedging | “Our findings indicate that instruction tuning did not enhance alignment during naturalistic reading, though it may still benefit task-specific instruction-following paradigms.” |
| Draft 2 | Dismissing a Conflict | “Whereas Aw & Toneva [44] observed gains from narrative-summarization tuning, our RLHF instruction-tuned models showed no advantage—suggesting fine-tuning method matters.” |
| Draft 3 | Listing Instead of Synthesizing | “Consistent with fMRI [20] and ECoG [21] scaling laws—and countering divergence claims [25]—alignment improved steadily from 774M to 65B even on shorter texts.” |

参考改写：Draft 1 的问题是<strong>过度断言/没有 hedge</strong>——改为 *Our findings indicate that… did not enhance… though it may still benefit…*，用 indicate 替代 prove，加 though 例外；Draft 2 的问题是<strong>轻率否定冲突</strong>——改为 *Whereas Aw & Toneva [44] observed gains…, our RLHF instruction-tuned models showed no advantage—suggesting fine-tuning method matters.* 先承认对方发现，再解释差异；Draft 3 的问题是<strong>罗列而非综合</strong>——改为 *Consistent with fMRI [20] and ECoG [21] scaling laws—and countering divergence claims [25]—alignment improved steadily from 774M to 65B even on shorter texts.* 把文献按支持/反驳关系编织进一句话。
{: .zh }

### Slide 19 · Discussion Writing Checklist (From Gao et al.)

1. **Mirror Your Results**: Dedicate separate Discussion paragraphs to each major finding (Scaling → Tuning).
2. **Synthesize, Don't List**: Group supporting studies together and pair them directly with contrasting claims.
3. **Reconcile Conflicts Constructively**: Explain discrepancies via data scope, method, or task mismatch—never by dismissing prior work.
4. **Hedge & Close with Direction**: Tie limitations back to control results (Fig. 2c) and define concrete next experiments.

Discussion 写作检查清单：① 镜像结果——每个主要发现对应一个 Discussion 段落（Scaling → Tuning）；② 综合而非罗列——把支持研究分组，并与对比主张直接配对；③ 建设性调和冲突——用数据范围、方法或任务不匹配解释分歧，绝不通过否定先前研究来解决；④ Hedge 并以方向收尾——把局限回扣控制结果（Fig. 2c），并明确具体的下一步实验。
{: .zh }

### Slide 20 · Points to Note in Matching Literature

- steelman opposing expectations before pivoting to a null result
- distinguish data scope, method, and task when reconciling conflicts
- use control results to explain boundary conditions
- connect lab findings to current debates in the field

> ➤ **Null results are valuable when framed against strong literature.**
>
> ➤ **Explain why studies disagree—never just say they are wrong.**
>
> ➤ **Every limitation should point to a concrete next study.**

要点：在转向 null result 之前先 steelman 对方预期；调和冲突时区分数据范围、方法与任务；用控制结果解释边界条件；把实验室发现连接到领域当前争论。零结果在与强文献对照时才显得有价值；解释研究为何不一致，而不是只说它们错了；每个局限都应指向具体的下一步研究。
{: .zh }

### Slide 21 · Sources

- Gao, C., Ma, Z., Chen, J., Li, P., Huang, S., & Li, J. (2025). Increasing alignment of large language models with language processing in the human brain. *Nature Computational Science*, 5, 1080–1090.
- Antonello, R., Vaidya, A., & Huth, A. (2023). Scaling laws for language encoding models in fMRI. *NeurIPS 2023*, 21895–21907. [Ref. 20]
- Hong, Z., et al. (2024). Scale matters: large language models with billions (rather than millions) of parameters better match neural representations of natural language. *eLife*. [Ref. 21]
- Oh, B.-D., & Schuler, W. (2023). Why does surprisal from larger transformer-based language models provide a poorer fit to human reading times? *TACL*, 11, 336–350. [Ref. 22]
- Kuribayashi, T., et al. (2021). Lower perplexity is not always human-like. *ACL-IJCNLP 2021*, 5203–5217. [Ref. 23]
- Kuribayashi, T., Oseki, Y., Brassard, A., & Inui, K. (2022). Context limitations make neural language models more human-like. *EMNLP 2022*, 10421–10436. [Ref. 25]
- Kuribayashi, T., Oseki, Y., & Baldwin, T. (2024). Psychometric predictive power of large language models. *Findings of NAACL 2024*, 1983–2005. [Ref. 34]
- Aw, K. L., & Toneva, M. (2023). Training language models to summarize narratives improves brain alignment. *ICLR 2023*. [Ref. 44]

## 术语精解：结合 Gao et al. 原文

| Term | 本课/原文中的准确含义 | 常见误解 / 注意点 |
|---|---|---|
| **alignment / model–brain alignment** | 用模型内部表征（本文是每层自注意力矩阵）预测人类眼动（regressive saccades）或 fMRI BOLD 信号的拟合程度；用 ridge regression 的 normalized $R^2$ / Pearson $r$ 衡量 | 不是 AI safety 的 “alignment”（模型符合人类价值观）；也不是“模型与人脑机制相同”的因果证明，只是预测性对齐 |
| **regressive saccades** | 阅读时眼球从后面的词返回前面词的回归眼动；本文把其计数构造成词×词矩阵，取 lower triangle | 不包含 forward saccades（模型是单向的，且回归眼动信息更丰富） |
| **attention matrix** | 每层每个 attention head 的 $n_{word}\times n_{word}$ 权重矩阵；取 lower triangle 并拼接（去对角，共 7,388 维） | 本文对齐的是 attention 矩阵而不是 token embeddings（因为整句呈现、阅读顺序非线性） |
| **ridge regression** | 带 L2 正则的线性回归，用于从注意力矩阵预测每位参与者的眼动/fMRI 向量；正则参数由 nested cross-validation 在 20 个候选值中选择 | 不是深度模型训练；防止共线性、提高预测精度（attention heads 多达 32–64） |
| **normalized $R^2$ / $r$** | 模型预测的 $R^2$ 除以 ceiling model 的 $R^2$（ceiling = 所有参与者反应的平均） | ceiling 是数据中可预测方差的上界参考，不是“完美模型” |
| **scaling** | 模型参数量从 124M（GPT-2）到 1.5B，以及 7B、13B、30B、65B（LLaMA）增大 | 本文发现 GPT-2 内部规模差异不显著（差异不够大），不等于否定 scaling |
| **instruction tuning** | 在预训练模型上用指令-响应对微调，如 Alpaca（52K self-instruct）、Vicuna（70K 对话）、Gemma-Instruct、Mistral-Instruct | 不等于所有 fine-tuning：Aw & Toneva [44] 的 narrative summarization tuning、Falcon 的 supervised tuning 是不同技术 |
| **RLHF** | 基于人类反馈的强化学习微调（Vicuna 等使用对话数据；Gao et al. 将其与 supervised tuning 区分） | 本文测试的 instruction-tuned 模型未显示脑对齐增益，不等于所有微调都无效 |
| **NWP loss** | next-word prediction loss：负对数似然按序列长度归一化，衡量模型在测试句子上预测下一词的损失 | 微调后 NWP loss 未改善，但指令敏感性显著变化——说明“语言建模损失”与“指令行为”不是同一维度 |
| **trivial patterns** | 注意力只关注句首词、前一个词或当前词等所有 LLM 共有的模式 | 与脑对齐无关且人类眼动无此模式；较大模型依赖更少，可能有助于其认知合理性 |
| **J–S divergence** | Jensen–Shannon divergence，用来比较两个概率分布（此处为两个模型注意力矩阵的行分布）；值越大差异越大 | 注意 J–S divergence 同步衡量“注意力矩阵差异”，不是对齐指标本身 |
| **control check** | 验证微调确实改变了模型行为（Fig. 2：NWP loss、指令敏感性、trivial patterns）的辅助分析 | 它不直接证明与脑对齐的关系，而是让 null result 更有解释力 |
| **null result** | 统计上未发现显著效应（本文：fine-tuned vs same-size base 无显著对齐提升） | 不是“证明没有任何效果”，而是“在当前范式/样本/指标下未检测到显著差异” |
| **boundary condition** | 结论成立的条件限制，如自然被动阅读 vs 指令跟随任务、短文本 vs 长文本、fMRI 数据量 | 写法：*We acknowledge that caution is needed…* / *may better fit…* / *due to the lack of…* |

## 自测与解析（自拟练习）

以下为<strong>自拟练习（非课件原题）</strong>；答案折叠。

### 练习 1 · 术语判断正误

判断并改正：
1. 在 Gao et al. 中，alignment 指 LLM 的价值观与人类一致。
2. 本文用模型的 token embeddings 预测 fMRI BOLD。
3. 模型对回归眼动的拟合用 ridge regression 计算，并以 ceiling model 的 $R^2$ 归一化。
4. J–S divergence 用于衡量模型注意力矩阵与人类眼动的对齐程度。

??? note "答案"

    1. <strong>错</strong>。本文 alignment 指 model–brain alignment：模型注意力矩阵对眼动/fMRI 信号的预测拟合程度，不是 AI safety 对齐。
    2. <strong>错</strong>。本文用每层 attention matrices（lower triangle），因为阅读顺序非线性、整句呈现，token embeddings 无法直接对应实际阅读时序。
    3. <strong>对</strong>。
    4. <strong>错</strong>。J–S divergence 用于比较两个模型注意力矩阵的差异（如 base vs fine-tuned、有无指令前缀）；对齐指标是 ridge regression 的 normalized $R^2$/$r$。

### 练习 2 · 标注 Rhetorical Moves

用 (A) State Null Result / (B) Corroborate / (C) Concede Exception / (D) Hedge Caution / (E) Limitation & Future 标注下列句子（摘自或改写自原文）：
1. “However, our regression results with human behavioral and neural patterns did not reveal any significant improvement in alignment for fine-tuned LLMs compared with base models of identical size.”
2. “Similar findings have been reported by Kuribayashi et al. [34]…”
3. “Still, different fine-tuning techniques could in principle yield positive effects; Falcon instruction-tuned models with supervised tuning showed a moderate positive effect.”
4. “We acknowledge that caution is needed when interpreting these results.”
5. “Because openly available task-specific neuroimaging datasets are lacking, future studies are needed to test this possibility.”

??? note "答案"

    1. **A**；2. **B**；3. **C**；4. **D**；5. **E**。

### 练习 3 · 改写弱稿（自拟）

改写下面句子，要求：承认前人发现 + 说明差异来源 + 使用 hedge：
> Our study proves that scaling is the only thing that matters for brain alignment, and fine-tuning is useless.

??? note "参考答案"

    *Our findings suggest that scaling is a stronger driver of model–brain alignment than instruction tuning in naturalistic reading, although the null effect of fine-tuning may reflect the specific tuning method and the mismatch between passive reading and instruction-following tasks.*（用 suggest 替代 proves；承认 scaling 的较强作用但加 in naturalistic reading 限定；用 although 与 may 保留微调技术/任务差异的可能。）

### 练习 4 · 把文献列表改成综合句

将下列“流水账”改写为一句话，按支持/反驳关系组织：
> Antonello et al. (2023) studied scaling. Hong et al. (2024) studied ECoG. Kuribayashi et al. (2022) studied context limits. Our models improved from 774M to 65B.

??? note "参考答案"

    *Consistent with fMRI [20] and ECoG [21] scaling laws—and countering divergence claims [25]—alignment improved steadily from 774M to 65B even on shorter texts.*（课件 Slide 18 的 Draft 3 改写。）

### 练习 5 · 解释 null result 的写作顺序

为什么 Gao et al. 在报告 null result 之前先写 Para 2（解释微调为何可能有效、引用 Aw & Toneva）？如果删掉 Para 2 会怎样？

??? note "参考答案"

    Para 2 先 steelman 预期：微调能提升可用性、修正意图不匹配、已有 narrative summarization 改善脑对齐的证据。有了这个有根据的预期，Para 3 的 null result 才显得有信息量——它挑战了领域预期，而不是“本来就没指望有发现”。删掉 Para 2 会让读者觉得 null result 无关紧要，Discussion 也失去对话对象。

### 练习 6 · 应用检查清单

对照 Slide 19 的四条清单，检查你自己的 Discussion 段落（或练习 3 改写），逐条写“是/否”并给出修改建议。

??? note "检查清单"

    1. **Mirror Your Results**：每个主要发现是否单独成段？——否的话补充段落主题句。
    2. **Synthesize, Don't List**：支持研究是否分组、与对比主张配对？——否的话把流水账改为 *Consistent with…, whereas…*。
    3. **Reconcile Conflicts Constructively**：是否解释差异来自 data scope / method / task？——否的话加 *One possible explanation is…*。
    4. **Hedge & Close with Direction**：是否回扣控制结果并给出具体下一步？——否的话把 *more research is needed* 改成具体实验设计。

## 重点词汇 · Key Vocabulary

| English | 中文 | 说明 / 搭配 |
|---|---|---|
| control check | 控制检查 | Fig. 2: NWP loss, instruction sensitivity, trivial patterns |
| instruction sensitivity | 指令敏感性 | fine-tuned models diverge when instructions are added |
| trivial pattern | 平凡模式 | attend to first/preceding/current word |
| steelman (an expectation) | 先强化对方立场 | steelman opposing expectations before pivoting |
| null result / null effect | 零结果/零效应 | no significant improvement |
| pivot | 转折 | pivot cleanly to the paper's finding |
| corroborate | 佐证 | Similar findings have been reported by… |
| concede exception | 承认例外 | it is possible that… may exhibit… |
| hedge caution | 谨慎限定 | We acknowledge that caution is needed… |
| limitation & future work | 局限与未来工作 | This gap leaves the potential for future research… |
| reconcile conflicts | 调和冲突 | data scope / method / task mismatch |
| boundary condition | 边界条件 | close with exact boundary condition |
| scope / data boundary | 范围/数据边界 | ceiling was not reached |
| methodological difference | 方法差异 | RLHF vs supervised tuning vs narrative summarization |
| task/context mismatch | 任务/语境不匹配 | passive reading vs instruction-following |
| current landscape | 当前研究格局 | DeepSeek-R1 reasoning LLMs |
| overclaiming | 过度断言 | prove once and for all |
| dismissive conflict | 轻率否定冲突 | say prior work is wrong |
| laundry-list citation | 罗列式引用 | list studies without synthesis |
| synthesize | 综合 | synthesize, don't list |
| mirror results | 镜像结果 | mirror the order of core Results |
| concrete next experiment | 具体下一步实验 | every limitation points to a next study |
| directionality | 方向性 | directional hypotheses justify one-sided t-tests |

## 相关页面

- [Lecture 11 Writing the Discussion](11-discussion.md)：Discussion 基础模板、OLS 案例与 Centaur 讨论结构
- [Lecture 10 Method](10-method.md)：Method 组织与公式写作
- [Lecture 9 主张与证据](09-claims-and-evidence.md)：claims、hedging、图表描述
- [Brain Alignment 论文精读](../期末复习/03-brain-alignment.md)：Gao et al. 全文精读、alignment 定义、图表与局限
- [Human Cognition 论文精读](../期末复习/02-human-cognition.md)：Centaur 的 Discussion 与局限
- [期末复习讲义总览](../期末复习讲义.md)
