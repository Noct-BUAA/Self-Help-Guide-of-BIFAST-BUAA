---
title: 论文精读 · Parallel Control
comments: true
---

<style>
.md-typeset table:not([class]) td:first-child,
.md-typeset table:not([class]) th:first-child { white-space: normal; }
</style>

# Parallel Control and Management for Intelligent Transportation Systems: Concepts, Architectures, and Applications

<div class="lecture-hero">
<p class="lecture-hero__fr">Fei-Yue Wang, Fellow, IEEE · IEEE Transactions on Intelligent Transportation Systems 11(3), 630–638 (2010)</p>
<p class="lecture-badge">FINAL · 论文精读</p>
<p class="lecture-hero__meta">DOI 10.1109/TITS.2010.2060218 · 9 页 PDF · 概念/架构/应用类论文</p>
</div>

!!! info "阅读说明"

    本页依据 Wang (2010) 全文（9 页，含参考文献）整理。本文不是实证实验论文，而是<strong>概念—架构—平台—应用</strong>类论文，因此按“问题 → 概念（ACP/ATS）→ 架构（PtMS 五组件）→ 平台（TransWorld / iTOP / 实验站）→ 案例（Jinan / Taicang）→ 结论与局限”的结构导读，不硬套实验论文的 RQ—method—results 模板。Lecture 6 已用本文示范 IEEE 引用格式（[Lecture 6](../课程讲义/06-finding-and-using-sources.md) Slide 18–22）。数字与引文回查原文；标为“教学评述/自拟”的为本页补充。

## 1. 论文档案

| 项目 | 内容 |
|---|---|
| 完整题名 | *Parallel Control and Management for Intelligent Transportation Systems: Concepts, Architectures, and Applications* |
| 作者 | Fei-Yue Wang, Fellow, IEEE |
| 机构 | Key Laboratory of Complex Systems and Intelligence Science, Institute of Automation, Chinese Academy of Sciences, Beijing 100190, China |
| 发表 | *IEEE Transactions on Intelligent Transportation Systems*, Vol. 11, No. 3, September 2010, pp. 630–638 |
| 时间线 | Manuscript received February 12, 2008；revised December 23, 2008, September 9, 2009, and February 19, 2010；accepted May 4, 2010；date of current version September 3, 2010 |
| 基金 | NSFC Grants 70890084 and 90920305；MOST Grant 2006CB705500 |
| DOI | 10.1109/TITS.2010.2060218 |
| 论文类型 | 概念/综述/架构与应用类（overview of background, concepts, basic methods, major issues, and current applications of PtMS） |

## 2. 与 Lecture 6 的关系：引用格式案例

Lecture 6 Slide 18–22 直接以本文示范从 IEEE Xplore 记录获取引用信息、文内引用与参考文献条目，并练习把编号引用转成作者—年份格式。本文使用 <strong>IEEE 编号引用</strong>（[1]–[31]）：

- 文内引用：*of the four most active research topics that has emerged in T-ITS over the last decade* [1]–[4]；*ranging from the use of cellular automata in traffic flow modeling [5], [6]*；*agent-based technology for traffic control [12]*。
- 参考文献条目（IEEE 格式，节选）：
    - [1] L. Li, X. Li, Z. Li, D. D. Zeng, and W. T. Scherer, “A bibliographic analysis of the IEEE TRANSACTIONS ON INTELLIGENT TRANSPORTATION SYSTEMS literature,” *IEEE Trans. Intell. Transp. Syst.*, vol. 11, no. 2, pp. 251–255, Jun. 2010.
    - [2] L. Li, X. Li, C. Cheng, C. Chen, G. Ke, D. D. Zeng, and W. T. Scherer, “Research collaboration and ITS topic evolution: 10 Years at T-ITS,” *IEEE Trans. Intell. Transp. Syst.*, vol. 11, no. 3, pp. 517–523, Sep. 2010.
    - [3] F.-Y. Wang, A. Broggi, and C. C. White, “Road to transactions on intelligent transportation systems: A decade's success,” *IEEE Trans. Intell. Transp. Syst.*, vol. 10, no. 4, pp. 553–556, Dec. 2009.
    - [4] F.-Y. Wang, “Publication and impact: A bibliographic analysis,” *IEEE Trans. Intell. Transp. Syst.*, vol. 11, no. 2, p. 250, Jun. 2010.
- 转为作者—年份（参考 Lecture 6 的练习）：(Li et al., 2010a; Li et al., 2010b; Wang et al., 2009; Wang, 2010)。注意 IEEE 编号引用与 APA 作者—年份引用只是格式不同，引用功能相同：给出定义、描述前人研究、建立来源联系、比较自己的结果与同类工作。

<strong>本文引用文献的功能分布（教学评述）</strong>：

| 引用功能 | 例子 | 在文中的位置 |
|---|---|---|
| 提供背景数据 | [1]–[4] 的 T-ITS 文献计量分析（交通类论文占比 60.16% → 22.34%） | Introduction |
| 综述相关方法 | 元胞自动机 [5][6]、数据挖掘 [7]–[11]、agent 交通控制 [12]、AI 交通评估 [13]–[18] | Introduction |
| 定义概念/来源 | ACP 原始提出 [19]–[21]；CPS/CPSS [22]；智能交通空间 [23] | Section II |
| 描述系统/方法 | agent-based control [24]；ATS [25]–[29]；DynaCAS [31] | Section II–IV |
| 项目与期刊出处 | 即将出版的 ATS 专刊、IEEE 国际研讨会 | Section II–IV |

## 3. 研究背景与问题

### 3.1 问题：ITS 的“road bumps”

- ITS 在过去三十年发展迅速，交通研究不再只由土木、机械、运筹等传统学科主导，计算机、控制、通信、互联网、AI、计算智能、网络科学等成为现代交通工程的核心（p.630）。
- 但系统级交通控制与管理出现“road bumps”。作者用 T-ITS 期刊的文献计量数据论证：
    - 四个最活跃主题中，两个交通相关主题（management and surveillance）在 2005 年前领先，随后被两个 vehicle- and vision-related 主题取代；
    - 交通相关论文占比从 <strong>60.16%（2000–2004）</strong> 降到 <strong>22.34%（2005–2009）</strong>；vehicle 和 vision 相关论文从 <strong>27.64%</strong> 升到 <strong>35.10%</strong>；
    - 更严重的是，2008 年后发表的 118 篇论文中只有 <strong>24 篇</strong>交通相关，且<strong>没有一篇</strong>涉及系统级交通控制或管理（p.630）。
- 作者认为：车辆技术研发固然重要，但城市拥堵已成为经济、社会与环境问题，必须加强系统级交通控制与管理研究，需要新思维与多学科方法。
- 核心追问：“**Where is the Intelligence in ITS?**”（ITS 的智能在哪里？）

### 3.2 论文结构与主张

论文 Section II 介绍 ACP 与人工交通系统（ATS）；Section III 介绍 PtMS 的架构与运行；Section IV 介绍软硬件平台（TransWorld、iTOP、实验站）；Section V 给出 Jinan 计算实验与 Taicang 实地测试；Section VI 结论与未来方向。作者同时说明：本文一些结果已在中国或非交通领域的文献 [19]–[31] 中报告过。

!!! note "概念论文的 Introduction 写法（对应 Lecture 9/11）"

    本文 Introduction 的论证链：① 领域发展 → ② 用期刊数据指出结构性问题（<strong>evidence</strong>：60.16→22.34、27.64→35.10、118 篇中 24 篇/0 篇系统级）→ ③ 提出需要新方法（<strong>claim</strong>）→ ④ 综述已有尝试 [5]–[18] → ⑤ 提出 ACP/PtMS 的总体框架。这与实证论文不同：没有“假设—实验”开头，而是用文献计量与领域综述建立问题的重要性。

## 4. 核心概念：ACP、ATS 与 PtMS

### 4.1 什么是 “parallel”？

> “…the term implies the parallel interaction between an actual transportation system and its corresponding artificial or virtual counterparts (one or often more) and not parallelism in the sense of parallel computing, where tasks or calculations are simultaneously divided and carried out. Of course, parallel computing can play an important role in the implementation of parallel control and management.”（p.631）

中文：这里的 “parallel” 指实际交通系统与其对应的一个或多个虚拟/人工系统之间的<strong>并行互动</strong>，而不是并行计算意义上把任务或计算同时拆分执行。当然，并行计算可以在实现中发挥作用。
{: .zh }

!!! warning "易混点：parallel ≠ parallel computing"

    本文的 “parallel” 是<strong>真实系统与人工系统的平行交互/共同演化</strong>（co-evolution），不是“多核并行计算”。考试或阅读时看到 parallel control/management，要先想到 ACP 的“实际—人工”双系统，而不是并行计算。

### 4.2 ACP 方法

<span class="lecture-figure lecture-figure"><img class="fig-raster" src="../../../../../../assets/images/lectures/academic-english/parallel-control/fig1.png" alt="Figure 1：ACP 方法的哲学与科学基础"></span>

<p class="lecture-caption"><span class="caption-fr">Fig. 1. Philosophical and scientific foundations of the ACP approach.（p.631）</span><br>图 1：ACP 方法的哲学与科学基础——Artificial Societies、Computational Experiments、Parallel Execution 对应 Nature/Social/Artificial Sciences 与 Popper 的三个世界（World 1 Physical、World 2 Mental、World 3 Artificial）。</p>

<strong>ACP 三个步骤</strong>（p.631 原文）：

1. **A — Artificial societies**：建模与表示（modeling and representation using Artificial societies）；
2. **C — Computational experiments**：分析与评估（analysis and evaluation by Computational experiments）；
3. **P — Parallel execution**：通过真实系统与人工系统的并行执行进行控制与管理（control and management through Parallel execution of real and artificial systems）。

<strong>复杂系统的两个本质特征</strong>（p.631 原文定义）：

| 特征 | 原文 | 中文解释 | 写作功能 |
|---|---|---|---|
| <strong>Inseparability（不可分离性）</strong> | “…the global behaviors of a complex system cannot be determined or explained by independent analysis of its component parts. Instead, the system as a whole determines how its parts behave.” | 有限资源下，复杂系统的全局行为不能通过独立分析各组成部分来确定或解释；整体决定部分如何行为 | 定义 + 对比（parts vs whole） |
| <strong>Unpredictability（不可预测性）</strong> | “…the global behaviors of a complex system cannot be determined or explained in advance at a large scope.” | 有限资源下，无法在大范围预先确定或解释全局行为 | 定义 + 限定（at a large scope） |

<strong>由两特征推出的三个推论（deductions）</strong>（p.631）：

1. 必须采用<strong>整体论（holistic）</strong>方法建模；人工系统是整体表示复杂系统最有效的工具之一。
2. 复杂系统的问题<strong>没有一劳永逸的固定解决方案</strong>；有效方案应能自适应、从任务与经验中学习；计算实验对开发和支持这类方案至关重要。
3. 复杂系统一般<strong>没有最优解</strong>，更不可能有唯一最优解；并行执行提供了实现多种方案、评估、验证和改进性能的有效机制。

<strong>哲学基础</strong>：Popper 的现实理论——宇宙由三个相互作用的世界组成：World One（物理世界）、World Two（心理世界）、World Three（人工世界）（Fig. 1）。

### 4.3 为什么 ACP 用于 ITS？

- 现实交通系统（如大规模城市交通）确实具有上述两个特征；但采用 ACP 的主要动机是当前交通运行管理系统缺乏 **timeliness、flexibility、effectiveness**（及时性、灵活性、有效性）。
- ACP 能提升 ITS 技术的可靠性与性能，并提供平台把 AI 与计算智能的概念和方法用于交通，从而“inserting true intelligence in ITS”。
- CPS（cyber-physical systems）及其扩展 CPSS 是智能空间的特殊情形，也是 ITSp（智能交通空间）的扩展；CPS 与 cloud computing 自然嵌入 ACP；cloud computing 在作者 1990 年代末的 agent-based 交通控制中已使用，设计原则是 “local simple, remote complex”（本地简单、远程复杂）（p.631–632）。

### 4.4 ATS：人工交通系统

- ATS 是 artificial societies 的衍生物，也是扩展的计算机交通仿真系统；其提出源于 ITS 研究缺乏可验证、可重复、可操纵的大规模数据（p.632）。
- <strong>ATS 与传统交通模拟的两大区别</strong>（p.632 原文，重点）：

| 维度 | Traditional traffic simulation | ATS | 说明 |
|---|---|---|---|
| <strong>Objective（目标）</strong> | represent or approach the true state of actual traffic systems（表示或逼近真实交通系统的真实状态） | “grow” live traffic processes in a bottom–up fashion and provide alternative versions to actual traffic activities（自下而上“生长”活的交通过程，提供实际交通活动的替代版本） | 作者引社会学家 Adorno：ATS 基于“only through what it is not will it disclose itself as it is”的信念揭示交通属性 |
| <strong>Scope（范围）</strong> | focus on direct traffic-related activities alone（只关注直接交通相关活动） | generate traffic processes from various indirect facilities and activities, such as weather, legal, and social involvements（从天气、法律、社会参与等间接设施与活动生成交通过程） | ATS 涵盖交通、物流、建设、管理、监管、社会经济、环境子系统及信息/计算/决策设施 |

<span class="lecture-figure lecture-figure"><img class="fig-raster" src="../../../../../../assets/images/lectures/academic-english/parallel-control/fig3.png" alt="Fig. 3：ATS 的范围、框架与设施"></span>

<p class="lecture-caption"><span class="caption-fr">Fig. 3. Scope, framework, and facilities of ATS.（p.632）</span><br>图 3：ATS 的范围、框架与设施——Transportation Subsystem 与 Infrastructure、Logistic、Social and Economic、Weather and Environmental、Legal and Regulation、Ecological and Resource 等子系统互动，下方为 Cyberphysical Social Systems、Cloud Computing、Knowledge Bases。</p>

### 4.5 PtMS 的系统架构与五组件

<span class="lecture-figure lecture-figure"><img class="fig-raster" src="../../../../../../assets/images/lectures/academic-english/parallel-control/fig2.png" alt="Fig. 2：基于 ACP 的交通系统平行控制与管理框架"></span>

<p class="lecture-caption"><span class="caption-fr">Fig. 2. Framework of the ACP-based parallel control and management for transportation systems.（p.632）</span><br>图 2：基于 ACP 的交通系统平行控制与管理框架——Traffic Control Center（Control and Management、Experimentation and Evaluation、Learning and Training）与 Parallel Execution（Artificial / Actual Traffic Systems）、Disturbance、Feedback 构成闭环。</p>

<span class="lecture-figure lecture-figure"><img class="fig-raster" src="../../../../../../assets/images/lectures/academic-english/parallel-control/fig4.png" alt="Fig. 4：PtMS 的系统架构与运行过程"></span>

<p class="lecture-caption"><span class="caption-fr">Fig. 4. System architecture and operation processes of PtMS.（p.632）</span><br>图 4：PtMS 的系统架构与运行过程——Actual Transportation Systems 与 Artificial Transportation Systems 各有 Traffic Operation Center，通过 aDAPTS（Control and Management）、DynaCAS（Experimentation and Evaluation）、OTSt（Learning and Training）互动。</p>

<strong>PtMS 五个主要组件</strong>（p.632 原文）：

1. **actual transportation systems**：实际交通系统；
2. **ATS**：人工交通系统（通常不止一个，可分别面向历史交通、正常/平均、最优/理想、灾害/应急最坏情景）；
3. **OTSt** — Operator Training Systems for transportation：面向交通运营者与管理者的<strong>学习/训练模式</strong>；灵感部分来自石化生产等复杂工业的操作员培训仿真；包含常规与应急任务流程；manual sessions 由人操作并收集受训者行为数据；agent-based automatic sessions 用于加速测试与评估规程的可靠性和有效性（p.633）。
4. <strong>DynaCAS</strong> — Dynamic network assignment based on Complex Adaptive Systems：设计、实施、评估与验证交通计算实验，检测现有与新兴交通模式，支持 ATIS/ATMS 等 ITS 模块；能估计与预测路网状况、测试评估不同控制管理与信息发布策略、为运营者与驾驶人提供决策支持；特色是 rule-based computational modeling 社会与行为方面，并在传统微观/中观/宏观之外引入 <strong>logic level representation</strong>（使用语言形式定性信息、computing with words、linguistic dynamic systems），结合 data mining；五个 block：data support、experiment design、traffic simulation、decision generation、performance evaluation（pp.633–634）。
5. **aDAPTS** — Agent-based Distributed and Adaptive Platforms for Transportation Systems：为各类交通任务设计、构建、管理、维护自治 agent 程序；agent 经通信网络分发到控制中心、路边控制器、传感设备与信息系统；GTOC（global traffic operating center，虚拟或真实）→ RTOC（regional traffic-operating centers）→ 路口控制器/传感器/显示设备；每个地点有 gateway 与 agent coordinator；采用由 organization、coordination、execution 三层组成的 hierarchical intelligent control architecture（pp.633–634）。

<strong>运行模式</strong>：training（训练）、testing（测试）、operating（运行）；PtMS 的运作基于真实系统与对应 ATS 的<strong>共同演化（co-evolution）</strong>（p.632）。与 CPS/CPSS/cloud computing 的关系：CPS 可通过 aDAPTS 实现智能路口；CPSS 可建 ATS 于 cyberspace 并构建 web-based DynaCAS/OTSt；cloud computing 是托管与运行整个 PtMS 的经济方式（p.634）。

## 5. 平台与工具

### 5.1 TransWorld

<span class="lecture-figure lecture-figure"><img class="fig-raster" src="../../../../../../assets/images/lectures/academic-english/parallel-control/fig7.png" alt="Fig. 7：TransWorld 系统架构与组件"></span>

<p class="lecture-caption"><span class="caption-fr">Fig. 7. System architecture and components of TransWorld.（p.634）</span><br>图 7：TransWorld 系统架构与组件——Population & Behavior Generator、Vehicle Generator、Network Topology、GIS Map、Rule Base、Travel Demand Generator、Path Generator、Micro Simulation、Statistical Analysis 等模块与 Urban Information Base / Historical Traffic Data 的连接。</p>

- TransWorld 由 CAST Laboratory 开发，用于支持 ATS 的构建与验证。
- 与传统交通仿真程序相比的三点不同（p.634）：① 类似电脑游戏，只用人口统计与行为模型生成“人工”交通行为与数据，适合测试/验证逻辑正确性；② 提供分层环境，在微观、中观、宏观到 logic emulations 的不同分辨率之间整合交换信息；③ 提供 “living traffic laboratory” 平台进行交通系统分析综合的计算实验。
- 基于 agent programming 与面向对象技术进行社会与行为建模；传统仿真（TRANSIM、DynaSmart、DynaMIT）的架构仍有价值。
- 作者发起用开源版 TransWorld 构建 **MTS（model transportation systems）**，建立开放协议与平台、众包开发不同规模 MTS；与常规仿真不同，MTS intended to run continuously in cyberspace through web computing and computer gaming technologies，像真实城市交通一样持续运行（p.634）。

### 5.2 iTOP

<span class="lecture-figure lecture-figure"><img class="fig-raster" src="../../../../../../assets/images/lectures/academic-english/parallel-control/fig8.png" alt="Fig. 8：iTOP 的架构与功能"></span>

<p class="lecture-caption"><span class="caption-fr">Fig. 8. Architecture and functions of iTOP.（p.635）</span><br>图 8：iTOP 的架构与功能——Physical、Application (Control centre)、System、Service、Data、Resource 六层结构。</p>

- iTOP（Integrated Traffic Operation Platform）是实际交通设备与系统的控制管理软件平台，也是 PtMS 的操作系统；主要用于支持 actual system、ATS、OTSt、DynaCAS、aDAPTS 之间的操作与交互。
- 五项功能（pp.634–635）：① <strong>Traffic data collection</strong>（从数据库、信息系统、社交媒体、浮动车、感应线圈、摄像头等收集，存分布式数据库）；② <strong>Traffic information processing</strong>（按预设与在线自适应目标处理、评估、分类、分析）；③ <strong>Traffic analysis and evaluation</strong>（服务水平、交通指数计算比较）；④ <strong>Traffic information services</strong>（融合后向决策者、管理者、旅行者、商用车提供实时/历史信息）；⑤ <strong>Traffic-control operations</strong>（监测、远程管理控制、动态调控交通流、应急与重大活动预案）。

### 5.3 PtMS Experimental Station

- 自 2006 年已建三版实验站；V3.0 于 2009 年完成并实地测试。
- 五大部分：① iTOP 支持的实际交通系统运行中心；② iTOP 支持的人工交通系统运行中心；③ agent-based 路口控制器、可变信息标志、视觉交通流传感器（hardware-in-loop 交通仿真）；④ 交通信号灯与显示设备；⑤ 云计算服务器与网络。
- 硬件示例：GreenPass V5.0 交通控制器、RoadScope 交通流分析器（CASIC 与 CAST Laboratory 自 1999 年开发）（p.635）。

## 6. 实地研究与证据

### 6.1 Jinan 计算实验（2004–2007）

- <strong>范围</strong>：济南二环内城市主干路网，255 km²，东至历山路、西至纬十二路、南至经十路、北至北园大街（CBD）；包含 410 个与交通生成直接相关的站点：163 个住宅社区、88 栋写字楼、59 所学校、37 家餐馆/酒店、21 家医院、19 个购物中心、13 个公园、10 个体育设施。
- **Jinan ATS**：用 TransWorld 构建，324 个交通节点、646 条路段。
- <strong>人口压力实验</strong>：人工人口从 <strong>50,000 增至 230,000</strong>，步长 10,000；只展示 50k、80k、100k、120k、150k、180k、230k 的结果，对应人口密度 196–706 person/km²。
- <strong>结果</strong>：平均车速随人口增加逐渐下降；早高峰最低平均速度从约 <strong>28 km/h</strong> 降到约 <strong>10 km/h</strong>；15th percentile 速度在人口 80k→120k 时从 <strong>32.07 km/h</strong> 降到 <strong>22.58 km/h</strong>（下降 <strong>30%</strong>）；ANOVA 显示差异在 99% 置信水平显著（p.636）。
- <strong>教学评述</strong>：这是 computational experiment——用 ATS 模拟不同人口条件下的交通表现，不是对真实城市的直接干预实验。它的证据作用是展示 ATS 能揭示“若人口增长会怎样”的趋势，而非证明某项现实政策有效。

### 6.2 Taicang 平行控制与管理实地研究（2008–2009）

- <strong>地点</strong>：苏州太仓，Tailiu Road（S339 省道一部分），研究区域 8 km 长、2.2 km 宽，横跨太仓 CBD（人口 185,000）、陆渡镇（31,000）、浏河镇（51,000）；当前选定区域人口接近 30,000；5 个主要路口。
- <strong>部署</strong>：移除所有旧设备，替换为 CASIC 与 CAST Laboratory 的新设备；五个路口安装 GreenPass V5.0 控制器与 RoadScope 交通流传感器；由 PtMS V3.0 在苏州当地 ZKZN ITS Laboratory 与北京 CAST Laboratory 通过中国电信专线远程监控。
- **Taicang ATS**：用 TransWorld 构建，纳入交通、社会、商业与工业设施及出行需求/行为模型，用于评估不同控制策略、研究地方社会经济活动对交通的影响。
- <strong>效果</strong>：应用前，太仓基于实际表现评估控制策略，初步评估常需数周甚至数月，最终选择更久；PtMS 大幅缩短参数调整优化周期。
- <strong>数据</strong>：Table I 给出 Intersection Feihu 的绿灯时间调整；Table II 汇总 Tailiu Road 应用 PtMS V3.0 前后的整体交通表现（平均车速、平均延迟、停车次数、排队长度、主干道容量等；Fig. 15 显示平均车速提升）。

<span class="lecture-figure lecture-figure"><img class="fig-raster" src="../../../../../../assets/images/lectures/academic-english/parallel-control/fig15.png" alt="Fig. 15：Taicang 应用前后 Tailiu Road 平均车速对比"></span>

<p class="lecture-caption"><span class="caption-fr">Fig. 15. Average vehicle speeds on Tailiu Road: before and after PtMS applications.（p.637）</span><br>图 15：应用 PtMS 前后 Tailiu Road 的平均车速曲线（Before vs After）。</p>

- <strong>主要数字</strong>：Tailiu Road 日均平均车速从 <strong>58.5 km/h 增至 64.3 km/h</strong>，提升 <strong>11%</strong>；非高峰改善显著，高峰时段（6:30–8:00、16:30–18:00）改善不明显，因为高峰接近完全拥堵，仅靠信号配时难以提升（p.637）。
- <strong>未来人口实验</strong>：用 Taicang ATS + DynaCAS 把区域人口从 31,000 增至 41,000；在 Feihu 路口 5:00–14:00 的平均车速从 31k 时的 <strong>45 km/h</strong> 降到 35k 时的 <strong>30 km/h</strong>；增至 41k 时平均车速几乎为零，达到完全拥堵。说明人口/活动增长超过某阈值后必须改善道路基础设施并采取其他措施（p.637）。

## 7. 论证方式与写作特色

### 7.1 概念—架构—应用的关系与论证链

| 层次 | 内容 | 在论证中的作用 |
|---|---|---|
| 问题层 | ITS 的 “road bumps”：文献计量显示系统级交通研究萎缩 | 用数据建立问题重要性，引出 “Where is the intelligence in ITS?” |
| 概念层 | ACP（A/C/P）、复杂系统两特征、三推论、Popper 三世界 | 给出理论基础与术语框架（why ACP） |
| 对象层 | ATS：与传统仿真的 Objective / Scope 差异 | 把抽象 ACP 落到“人工交通系统”这一具体对象（what） |
| 架构层 | PtMS 五组件（actual system, ATS, OTSt, DynaCAS, aDAPTS）、三运行模式、共同演化 | 说明系统由什么组成、如何协作（how） |
| 平台层 | TransWorld、iTOP、实验站 V3.0、GreenPass/RoadScope | 说明如何实现与部署（with what） |
| 应用层 | Jinan 计算实验（人口压力）、Taicang 实地研究（前后对比、未来人口） | 用案例展示系统可行性与效果（evidence） |
| 结论层 | 总结贡献、呼吁更多研究与应用 | 收束主张并框定局限（so what） |

### 7.2 语言与修辞特点

- <strong>定义句式</strong>：*The term implies…*、*Basically, this approach consists of three steps…*、*ATS are derivatives of…*、*DynaCAS is constructed to…*。定义后常跟分点（1)…2)…3)…），便于读者记忆与引用。
- <strong>对比句式</strong>：*There are many differences between ATS and traditional traffic simulations. However, the two major ones are given here.* 先总说差异多，再只列两点——聚焦论证，不面面俱到。
- <strong>因果/目的句式</strong>：*To overcome current “road bumps”… we need new thinking…*、*The purpose is to establish open protocols and platforms, so that…*、*To investigate the impact on traffic by future population…, a computational experiment has been designed…*。
- <strong>数据论证</strong>：Introduction 用精确百分比（60.16、22.34、27.64、35.10、118、24）支撑“研究结构失衡”；案例用速度、百分比、置信水平支撑效果。
- <strong>Hedging 与限定</strong>：*normally*、*typically*、*It should be pointed out that normally, there is more than one ATS…*、*we believe*、*Clearly*（用于总结）；作者在结论中明确说 *more efforts are needed in both research and applications before… can become well established, effective, and widely accepted…*（p.637）。
- <strong>学术礼貌</strong>：Conclusion 说本文的主要目的是 *to promote and call for more extensive discussion, investigation, and practices in this new and interdisciplinary direction*（p.637–638）——把论文定位为议程倡议而非终局结论。

### 7.3 教学评述：概念论文的证据边界

- 本文的 “evidence” 主要是：文献计量数据、系统设计/架构描述、两个城市的案例（Jinan 计算实验、Taicang 实地前后对比）。它没有随机对照试验或严格因果识别，前后对比可能受同时期其他因素影响（如设备更新本身、道路条件、驾驶行为变化）。
- Taicang 研究中所有旧设备被替换为新设备，因此“PtMS 效果”与“新硬件/传感器效果”难以完全分离；高峰改善不明显、人口增长实验显示基础设施瓶颈，作者也如实报告。
- 结论“PtMS effective”应理解为<strong>系统可行性与初步案例支持</strong>，而非普遍因果有效性；作者自己也说需要更多研究与应用。这与实证论文的 “limitation” 表达功能类似：区分“展示了什么”与“尚未证明什么”。

## 8. 关键段落精读

### 段落 1 · Introduction（p.630）：用数据提出 gap

> “However, we have experienced a few ‘road bumps’ over the last few years in ITS research and applications, especially in relation to system-level traffic control and management. This can be verified from the distribution of papers which have appeared in the ITS flagship publication IEEE TRANSACTIONS ON INTELLIGENT TRANSPORTATION SYSTEMS (T-ITS).”

<strong>中文翻译</strong>：然而，过去几年我们在 ITS 研究与应用中经历了一些“颠簸”，尤其是在系统级交通控制与管理方面。这可以从 ITS 旗舰期刊 IEEE T-ITS 发表的论文分布得到验证。

<strong>写作功能与语法分析</strong>：

- *However* 转折，接续前文对 ITS 发展的肯定；*we have experienced a few “road bumps”* 用生动隐喻指出问题，引号表示比喻；*especially in relation to…* 限定问题焦点。
- *This can be verified from…* 把 claim 与可检验证据（期刊论文分布）连接，属于 Lecture 9 的 claim + evidence 写法。后面紧跟具体数字与对比，构成完整的 gap 论证。

### 段落 2 · Section II.A（p.631）：定义 + 分点 + 推论

> “The ACP approach was originally proposed in [19]–[21] for the purpose of modeling, analysis, and control of complex systems. Basically, this approach consists of three steps: 1) modeling and representation using Artificial societies; 2) analysis and evaluation by Computational experiments; and 3) control and management through Parallel execution of real and artificial systems.”

<strong>中文翻译</strong>：ACP 方法最初在 [19]–[21] 中提出，用于复杂系统的建模、分析与控制。基本上，该方法包含三个步骤：1）用人工社会建模与表示；2）通过计算实验进行分析与评估；3）通过真实系统与人工系统的并行执行进行控制与管理。

<strong>写作功能与语法分析</strong>：

- *was originally proposed in [19]–[21] for the purpose of…* 交代来源与目的（for the purpose of + 名词）；*Basically, this approach consists of three steps:* 用冒号引出清单，三条用 1) 2) 3) 并列，每条采用“名词化短语 + using/by/through + 方法”结构。定义—分点是概念论文最常用的组织方式。
- 可迁移句式：*X was originally proposed in [refs] for the purpose of [goal]. Basically, X consists of three steps: 1) …; 2) …; and 3) ….*

### 段落 3 · Section II.C（p.632）：对比定义 ATS vs traditional simulation

> “The objective of traditional traffic simulation is to represent or approach the true state of actual traffic systems, whereas the primary goal of ATS is to ‘grow’ live traffic processes in a bottom–up fashion and provide alternative versions to actual traffic activities.”

<strong>中文翻译</strong>：传统交通仿真的目标是表示或逼近实际交通系统的真实状态，而 ATS 的主要目标是自下而上“生长”活的交通过程，并为实际交通活动提供替代版本。

<strong>写作功能与语法分析</strong>：

- *The objective of A is to…, whereas the primary goal of B is to…* 用 *whereas* 构成清晰对比；*grow* 加引号强调类比（像生命一样生长），*live* 与 *bottom–up* 是关键词；*alternative versions to* 是搭配。
- 对比后紧接引 Adorno 的名言 “only through what it is not will it disclose itself as it is”——用引语增加哲学深度，但读者需注意这是修辞性支持而非实证证据。对应 Lecture 9 的对比/对照语言。

### 段落 4 · Section VI（p.637–638）：结论中的让步与呼吁

> “However, more efforts are needed in both research and applications before concepts and methods in the ACP-based approach, in particular, the parallel system approach, including both parallel control and parallel management, can become well established, effective, and widely accepted in solving real-world complex problems.”

<strong>中文翻译</strong>：然而，无论是在研究还是应用方面，都需要更多努力，ACP 方法中的概念与方法——特别是包括平行控制与平行管理在内的平行系统方法——才能在解决现实复杂问题中变得成熟、有效并被广泛接受。

<strong>写作功能与语法分析</strong>：

- *However* 从总结成就转向局限；*more efforts are needed… before… can become…* 是学术结论中常见的“谨慎收束”句式，避免宣称已完全确立；*well established, effective, and widely accepted* 三个并列形容词给出评价标准。
- 可迁移句式：*However, more efforts are needed in both [A] and [B] before [approach] can become well established, effective, and widely accepted in [domain].*

## 9. 学术词汇、搭配与句型

| English | 音标 / POS | 中文 | 搭配 / 例句 |
|---|---|---|---|
| parallel control / management | n. phr. | 平行控制 / 平行管理 | parallel control and management for ITS |
| artificial society | n. phr. | 人工社会 | modeling and representation using artificial societies |
| computational experiment | n. phr. | 计算实验 | analysis and evaluation by computational experiments |
| parallel execution | n. phr. | 并行执行 | parallel execution of real and artificial systems |
| ACP approach | n. phr. | ACP 方法 | ACP-based parallel control and management |
| complex system | n. phr. | 复杂系统 | complexity issues of engineering and social dimensions |
| inseparability | n. | 不可分离性 | two essential characteristics: inseparability, unpredictability |
| unpredictability | n. | 不可预测性 | unpredictability of global behaviors |
| holistic approach | n. phr. | 整体方法 | take a holistic approach |
| adaptive | adj. | 自适应的 | adaptive and able to learn |
| optimal solution | n. phr. | 最优解 | no optimal solution, let alone a unique one |
| artificial transportation system (ATS) | n. phr. | 人工交通系统 | ATS are derivatives of artificial societies |
| traffic simulation | n. phr. | 交通仿真 | traditional traffic simulation |
| bottom-up | adj./adv. | 自下而上 | grow live traffic processes in a bottom-up fashion |
| scope | n. | 范围 | scope and facilities of ATS |
| subsystem | n. | 子系统 | infrastructure/legal/weather/logistic/socio-economic/environmental subsystems |
| architecture | n. | 架构 | system architecture and operation processes |
| component | n. | 组件 | five major components of PtMS |
| co-evolution | n. | 共同演化 | co-evolution of real systems and corresponding ATS |
| operator training | n. phr. | 操作员培训 | Operator Training Systems for transportation (OTSt) |
| decision evaluation and validation | n. phr. | 决策评估与验证 | DynaCAS |
| agent-based | adj. | 基于智能体的 | agent-based distributed and adaptive platforms |
| decentralized / distributed | adj. | 分布式 | in a distributed environment |
| network topology | n. phr. | 网络拓扑 | Network Topology module |
| rule-based | adj. | 基于规则的 | rule-based computational modeling |
| linguistic dynamic system | n. phr. | 语言动态系统 | computing with words and methods in linguistic dynamic systems |
| cyberphysical–social system (CPSS) | n. phr. | 信息—物理—社会系统 | CPSS as an extension of CPS |
| intelligent transportation space (ITSp) | n. phr. | 智能交通空间 | extension of intelligent transportation spaces |
| living traffic laboratory | n. phr. | 活的交通实验室 | offers a platform or a “living traffic laboratory” |
| open-source | adj. | 开源的 | an open-source version of TransWorld |
| crowdsourcing | n. | 众包 | through crowdsourcing |
| traffic flow | n. phr. | 交通流 | traffic flow modeling |
| congestion | n. | 拥堵 | urban congestion problem |
| field study | n. phr. | 实地研究 | Jinan field study; Taicang field study |
| testbed | n. | 试验平台 | simulation/testbed parameters |
| timeliness / flexibility / effectiveness | n. | 及时性/灵活性/有效性 | lack of timeliness, flexibility, and effectiveness |
| well established | adj. phr. | 成熟确立的 | become well established and widely accepted |
| call for | v. phr. | 呼吁 | promote and call for more extensive discussion |

<strong>可套用句型：</strong>

1. *X was originally proposed in [refs] for the purpose of [goal]. Basically, X consists of three steps: 1) …; 2) …; and 3) ….*
2. *The objective of traditional A is to…, whereas the primary goal of B is to…*
3. *This can be verified from [data/source]. As indicated by recent analysis [refs], … dropped from X to Y, while … increased from A to B.*
4. *However, more efforts are needed in both research and applications before … can become well established, effective, and widely accepted.*
5. *The main purpose of this paper is to promote and call for more extensive discussion, investigation, and practices in…*

## 10. 写作技巧与 Lecture 6/9/10/11 的对应

| 讲次 | 在本文中的体现 | 观察 |
|---|---|---|
| [Lecture 6](../课程讲义/06-finding-and-using-sources.md) | IEEE 编号引用 [1]–[31]；参考文献条目格式；课件 Slide 18–22 用本文示范 IEEE Xplore 引用信息与编号转作者—年份 | 引用要能回溯到原始来源；不同格式（IEEE vs APA）功能相同 |
| [Lecture 9](../课程讲义/09-claims-and-evidence.md) | Introduction 用文献计量数据（60.16→22.34 等）支持 gap claim；案例用速度、百分比支持效果主张；*normally, typically, may, we believe* 等 hedge | claim（需要新机制/系统有效）与 evidence（数据、案例）成对；概念论文的证据多为系统描述与案例对比 |
| [Lecture 10](../课程讲义/10-method.md) | Section III–IV 像“Method/系统”部分：PtMS 五组件、三运行模式、TransWorld/iTOP/实验站的功能块；用编号列表和架构图组织 | 复杂系统的 Method 可用“组件 + 流程 + 图”组织；本文偏被动/客观描述，与 NeurIPS QLoRA 主动 *We propose* 不同 |
| [Lecture 11](../课程讲义/11-discussion.md) | Conclusion 承认 *more efforts are needed* 并呼吁讨论；文献对话体现在 Section II 综述与定位 ACP 于 AI/复杂系统/CPSS | 结论不只是总结，也要框定局限与未来方向；讨论要与文献对话 |
| [Lecture 12](../课程讲义/12-discussion-alignment.md) | 不直接对应；无需硬套 null result/冲突调和框架 | 不同论文类型（概念 vs 实证）的 Discussion 写法不同；学习时按结构迁移而非套模板 |

## 11. 自测与解析（自拟练习）

以下为<strong>自拟练习（非论文原题）</strong>；答案折叠。

### 练习 1 · 概念匹配

将下列缩写/术语与定义匹配：① ACP ② ATS ③ PtMS ④ OTSt ⑤ DynaCAS ⑥ aDAPTS ⑦ MTS ⑧ CPSS

A. 基于 Complex Adaptive Systems 的交通计算实验、评估与验证系统
B. 人工交通系统，传统交通模拟的扩展
C. 人工社会—计算实验—并行执行的复杂系统方法
D. 面向交通运营者/管理者的学习与训练系统
E. 基于 agent 的分布式自适应交通平台（控制与管理）
F. 基于 ACP 的平行交通管理系统，含五组件
G. 在 cyberspace 中持续运行的开源模型交通系统
H. CPS 的扩展，信息—物理—社会系统

??? note "答案"

    ① C；② B；③ F；④ D；⑤ A；⑥ E；⑦ G；⑧ H。

### 练习 2 · 简答

1. 本文的 “parallel” 指什么？与并行计算有何区别？
2. 复杂系统的两个本质特征是什么？由此推出哪三个结论？
3. ATS 与传统交通仿真的两个主要区别（Objective / Scope）是什么？
4. PtMS 的五个组件和三个运行模式是什么？
5. “Where is the Intelligence in ITS?” 在文中起什么作用？

??? note "参考答案"

    1. 指实际交通系统与其一个或多个虚拟/人工系统之间的平行互动与共同演化；不是把任务/计算同时拆分执行的 parallel computing（尽管并行计算可实现它）。
    2. Inseparability（全局行为不能由独立分析各部分确定，整体决定部分行为）与 Unpredictability（无法在大范围预先确定/解释全局行为）；三推论：① 必须整体论建模，人工社会是有效工具；② 没有一劳永逸的方案，需要自适应、从经验学习，计算实验支持；③ 一般没有最优解/唯一最优解，并行执行可实现、评估、验证、改进多种方案。
    3. Objective：传统仿真逼近真实状态；ATS 自下而上“生长”活的交通过程并提供替代版本。Scope：传统只关注直接交通活动；ATS 纳入天气、法律、社会等间接设施与活动及多个子系统。
    4. 五组件：actual transportation systems、ATS、OTSt、DynaCAS、aDAPTS；三模式：training、testing、operating。
    5. 作为贯穿引言的问题线索，指出 ITS 缺乏真正的系统级智能，从而引出 ACP/PtMS 作为回答。

### 练习 3 · 数字核对

1. T-ITS 交通相关论文占比从多少降到多少？vehicle/vision 从多少升到多少？2008 年后 118 篇中交通相关与系统级各多少？
2. Jinan ATS 有多少节点与路段？人口从多少增至多少？最低平均速度从约多少降到多少？15th percentile 速度在 80k→120k 时从多少降到多少（降幅）？
3. Taicang Tailiu Road 日均平均车速从多少增至多少（增幅）？高峰为何改善不明显？
4. Taicang 人口从 31k 增至 41k，Feihu 路口 5:00–14:00 平均车速如何变化？

??? note "参考答案"

    1. 交通类 <strong>60.16% → 22.34%</strong>；vehicle/vision <strong>27.64% → 35.10%</strong>；118 篇中 <strong>24 篇</strong>交通相关，<strong>0 篇</strong>系统级交通控制/管理。
    2. <strong>324 节点、646 路段</strong>；人口 <strong>50,000 → 230,000</strong>；最低平均速度约 <strong>28 → 10 km/h</strong>；15th percentile 速度 <strong>32.07 → 22.58 km/h</strong>（下降 <strong>30%</strong>），ANOVA 99% 置信显著。
    3. **58.5 → 64.3 km/h**（**+11%**）；高峰（6:30–8:00、16:30–18:00）接近完全拥堵，仅靠交通信号调控难以改善。
    4. 31k→35k 时从 **45 → 30 km/h**；41k 时平均速度几乎为零，达到完全拥堵，提示需改善道路基础设施。

### 练习 4 · 引用格式

把文中的 *“of the four most active research topics that has emerged in T-ITS over the last decade, the two traffic-related topics … led the trend before 2005 and were subsequently taken over by the two vehicle- and vision-related topics [1]–[4]”* 改写成作者—年份引用格式（使用 Lecture 6 示例中的作者与年份）。

??? note "参考答案（不唯一）"

    *As indicated by recent analysis (Li et al., 2010a; Li et al., 2010b; Wang et al., 2009; Wang, 2010), of the four most active research topics that have emerged in T-ITS over the last decade, the two traffic-related topics led the trend before 2005 and were subsequently taken over by the two vehicle- and vision-related topics.*（对应 Lecture 6 Slide 22 的改写练习。）

### 练习 5 · 论证方式分析

本文如何构建“PtMS 有效”的论证？它的证据有哪些边界？请从 evidence type 与 causal inference 两个角度回答。

??? note "参考答案"

    论证链：文献计量指出系统级交通研究缺口 → 提出 ACP/ATS 概念与理论基础 → 给出 PtMS 五组件与架构 → 描述 TransWorld/iTOP/实验站平台 → 用 Jinan 计算实验（人口压力下的速度变化）与 Taicang 实地研究（应用前后速度提升、未来人口模拟）展示可行性。边界：① 证据多为系统设计描述与案例前后对比，没有随机对照或因果识别；② Taicang 替换了全部旧设备，硬件更新与 PtMS 效果难以完全分离；③ 高峰改善不明显、人口增长导致拥堵，作者如实报告；④ 作者自述需更多研究与应用验证。因此“effective”应理解为系统可行与初步案例支持，而非普遍因果有效。

### 练习 6 · 改写句子

把下面句子改为带让步与限定的学术结论（参考 Section VI 风格）：

> Our PtMS works great and should be used in every city.

??? note "参考答案"

    *Although the field studies in Jinan and Taicang demonstrate the potential of PtMS for system-level traffic management, more research and applications are needed before the approach can become well established and widely accepted in solving complex real-world problems.*（用 Although 让步，承认潜力但不夸大，用 more research… before… 收束。）

## 12. 来源与延伸阅读

- Wang, F.-Y. (2010). Parallel Control and Management for Intelligent Transportation Systems: Concepts, Architectures, and Applications. *IEEE Transactions on Intelligent Transportation Systems*, 11(3), 630–638. DOI: 10.1109/TITS.2010.2060218。
- 相关课程页面：[Lecture 6 查找与使用文献](../课程讲义/06-finding-and-using-sources.md)（IEEE 引用格式示例）、[Lecture 9 主张与证据](../课程讲义/09-claims-and-evidence.md)（claim/evidence 与 hedging）、[Lecture 10 Method](../课程讲义/10-method.md)（系统方法/架构的写法）、[Lecture 11 Writing the Discussion](../课程讲义/11-discussion.md)（结论与局限）、[Section C 学术写作](../期中复习/04-section-c-academic-writing.md)、[期末复习讲义总览](../期末复习讲义.md)。
- 说明：本篇为课程论文导读，原论文版权归作者所有；页面仅摘引必要段落与图表用于教学，原始 PDF 未上传。
