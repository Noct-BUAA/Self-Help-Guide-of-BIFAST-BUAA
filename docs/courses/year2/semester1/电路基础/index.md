---
title: 电路基础
---

# 电路基础

## 课程简介

电路基础（Électrostatique et électrocinétique）是北航中法未来科技学院大二上学期的专业基础课程，以法语授课。课程由两大部分组成：<strong>静电学</strong>建立电荷、电场、高斯定理、导体与电容器的基本理论；<strong>动电学与电路</strong>则从电荷输运出发，建立电流、电压、电阻、电功率与基尔霍夫定律，为后续电路分析打基础。

课程从微观的电荷运动出发，建立电流密度、漂移速度、德鲁德模型与微观欧姆定律，再过渡到宏观的电流强度、电压、二端元件、电动势与电源模型；静电学部分则从库仑定律讲到高斯定理、导体平衡、电容器与电偶极子。

讲义为中法对照形式：每个知识点先给出法语原文，再附中文翻译与术语解释。本页收录的讲义由原始 LaTeX 源文件渲染为网页，公式、插图与版式均按原讲义还原。动电学部分的原讲义是课堂填空版，推导与例题中的公式留白供课上填写；网站版本已补全全部公式，便于课后复习与核对。

课程内容由一段绪论与两大部分组成：

- **绪论 物理课程基础**：科学方法与三类实验（实物、思想、数值）、测量与量纲一致性、国际单位制、不确定度与有效数字、数据处理，以及 AI 时代的学习方法与中法教育理念比较。
- **第一部分 静电学**：电荷的基本性质、库仑力、电场与场线、三种坐标系、连续电荷分布、静电势与等势线；高斯定理及其在无限大平面、圆柱、球体上的应用；导体的静电平衡、法拉第笼、尖端效应、电容器与储能；电偶极子的电势、电场及其在外场中的受力与力矩。
- **第二部分 动电学与电路**：电荷载流子、电流密度、漂移速度、德鲁德模型、微观欧姆定律、电导率与电阻率；电流强度、电压与电势差、二端元件与约定方向、电动势、理想电压源与电流源；电阻与电导、欧姆定律、电功率、焦耳效应、电容器储能；节点、支路与回路，串并联等效，基尔霍夫定律；实际电压源与电流源、分压器与分流器、负载对分压器的影响；线性电路的叠加定理、戴维宁定理与诺顿定理。

!!! tip "期中冲刺讲义"

    针对 11 月 11 日期中考试整理的<strong>知识点 + 15 个题型模板 + 法语答题话术</strong>，覆盖物理课程基础与静电学第 1–3 章：

    - [电路基础 · 期中冲刺讲义](期中冲刺讲义.md)
    - [打印版 PDF](../../../../assets/files/电路基础_期中冲刺讲义.pdf)

!!! tip "复习工具"

    考前可按需使用以下资料：

    - [静电学 · 定义与公式速查](静电学·定义与公式速查.md) — 静电学四章的定义、定理与公式汇总。
    - [动电学与电路 · 定义与公式速查](定义与公式速查.md) — 电路部分的定义与公式汇总。
    - [动电学词汇表](词汇表.md) — 按字母顺序整理的电路中法术语表。
    - [物理常量与单位](课程讲义/00-constantes-unites.md) — 静电学与动电学常用常量、SI 单位。

## 课程讲义

### 绪论　物理课程基础 <span class="heading-zh">Fondements de la physique</span>

<div class="card-grid card-grid--three">

  <a class="card" href="课程讲义/00-fondements-de-la-physique">
    <div class="card-num">INTRO</div>
    <h3>物理课程基础</h3>
    <p>科学方法与三类实验、测量与量纲、国际单位制、不确定度与有效数字、数据处理、AI 学习法与中法教育理念</p>
  </a>

</div>

### 第一部分　静电学 <span class="heading-zh">Électrostatique</span>

<div class="card-grid card-grid--three">

  <a class="card" href="课程讲义/es-01-force-champ-electrostatique">
    <div class="card-num">ES 01</div>
    <h3>第 1 章 力与静电场</h3>
    <p>电荷性质、库仑力、电场与场线、三种坐标系、连续电荷分布、静电势与等势线</p>
  </a>

  <a class="card" href="课程讲义/es-02-theoreme-de-gauss">
    <div class="card-num">ES 02</div>
    <h3>第 2 章 高斯定理</h3>
    <p>对称性与不变性、高斯定理、无限大平面、柱对称与球对称问题、引力类比</p>
  </a>

  <a class="card" href="课程讲义/es-03-conducteurs-condensateurs">
    <div class="card-num">ES 03</div>
    <h3>第 3 章 导体与电容器</h3>
    <p>导体静电平衡、法拉第笼、表面电场与尖端效应、平行板电容器、储能</p>
  </a>

  <a class="card" href="课程讲义/es-04-dipoles-electrostatiques">
    <div class="card-num">ES 04</div>
    <h3>第 4 章 电偶极子</h3>
    <p>电偶极矩、偶极近似、偶极子的电势与电场、均匀与非均匀外场中的作用</p>
  </a>

</div>

### 第二部分　动电学与电路 <span class="heading-zh">Électrocinétique et circuits</span>

<div class="card-grid card-grid--three">

  <a class="card" href="课程讲义/01-transport-de-charges">
    <div class="card-num">01</div>
    <h3>第 1 章 电荷输运</h3>
    <p>电荷载流子、电流密度、漂移速度、德鲁德模型、微观欧姆定律、电导率与电阻率</p>
  </a>

  <a class="card" href="课程讲义/02-fondements-des-circuits">
    <div class="card-num">02</div>
    <h3>第 2 章 电路基础</h3>
    <p>电流强度、电压与电势差、二端元件与约定方向、电动势、理想电压源与电流源</p>
  </a>

  <a class="card" href="课程讲义/03-dissipation-energie">
    <div class="card-num">03</div>
    <h3>第 3 章 能量耗散</h3>
    <p>电阻与电导、欧姆定律、电功率、焦耳效应、电容器的储能与释能</p>
  </a>

  <a class="card" href="课程讲义/04-structure-des-circuits">
    <div class="card-num">04</div>
    <h3>第 4 章 电路结构</h3>
    <p>节点、支路与回路，串联与并联，等效电阻与等效电容，基尔霍夫定律，实际电源、分压器与分流器、负载的影响</p>
  </a>

  <a class="card" href="课程讲义/05-methodes-analyse-circuits-lineaires">
    <div class="card-num">05</div>
    <h3>第 5 章 线性电路的分析方法</h3>
    <p>叠加定理及其证明，戴维宁定理与诺顿定理，两种等效电路的互换与实际电源变换，含例题、练习与解答</p>
  </a>

</div>

## 习题课讲义

习题课（TD）提供配套训练与完整参考解答。静电学部分收录 TD1、TD2、TD3 的教师版详细解答，以及与绪论配套的 TD1–TD2 量纲与不确定度方法训练；动电学部分收录 TD1 电荷输运、TD2 电路基础与 TD3 电路的结构与分析的完整解答。

<div class="card-grid card-grid--three">

  <a class="card" href="习题课/td1-corrige">
    <div class="card-num">TD1+</div>
    <h3>TD1 详细解答</h3>
    <p>TD1 五道练习的逐步推导、示意图与重点词汇，适合精读与订正</p>
  </a>

  <a class="card" href="习题课/td2-corrige">
    <div class="card-num">TD2+</div>
    <h3>TD2 详细解答</h3>
    <p>教师版五题全解：对称性与不变性分析、逐步推导、三幅示意图与读者注</p>
  </a>

  <a class="card" href="习题课/td3-conducteurs-condensateurs">
    <div class="card-num">TD3+</div>
    <h3>TD3 详细解答</h3>
    <p>教授版官方解答：空腔电荷、尖端效应、表面电场通式（反证法）与托马斯–费米屏蔽层</p>
  </a>

  <a class="card" href="习题课/td1-2-dimensions-incertitudes">
    <div class="card-num">TD1–2</div>
    <h3>量纲与不确定度</h3>
    <p>量纲分析、齐次性、有效数字、测量不确定度与线性回归</p>
  </a>

  <a class="card" href="习题课/td-electrocinetique-1-transport">
    <div class="card-num">TD É1</div>
    <h3>动电学 TD1 详细解答</h3>
    <p>电荷输运五题全解：载流子与电流密度、漂移速度、德鲁德模型、Tolman–Stewart 实验与概率方法</p>
  </a>

  <a class="card" href="习题课/td-electrocinetique-2-circuits">
    <div class="card-num">TD É2</div>
    <h3>动电学 TD2 详细解答</h3>
    <p>电路基础三题全解：圆柱管电阻、变截面导体中的电场与漂移速度、电动汽车续航</p>
  </a>

  <a class="card" href="习题课/td-electrocinetique-3-structure-analyse-circuits">
    <div class="card-num">TD É3</div>
    <h3>动电学 TD3 详细解答</h3>
    <p>电路的结构与分析五题全解：课程思考题、等效电阻、分压器设计、T 形与 Π 形电路、惠斯通电桥</p>
  </a>

</div>

## 配套资料

<div class="card-grid card-grid--three">

  <a class="card" href="课程讲义/00-constantes-unites">
    <div class="card-num">ANNEXE</div>
    <h3>物理常量与单位</h3>
    <p>元电荷、电子质量、光速、真空介电常数、库仑常量、引力常量与常用 SI 单位</p>
  </a>

  <a class="card" href="静电学·定义与公式速查">
    <div class="card-num">FORMULAIRE</div>
    <h3>静电学 · 定义与公式速查</h3>
    <p>静电学四章的定义、定理与核心公式，适合考前快速回顾</p>
  </a>

  <a class="card" href="定义与公式速查">
    <div class="card-num">FORMULAIRE</div>
    <h3>动电学与电路 · 定义与公式速查</h3>
    <p>电路部分的定义 1.1–4.6、定理 5.1–5.5 与全部核心公式</p>
  </a>

  <a class="card" href="词汇表">
    <div class="card-num">GLOSSAIRE</div>
    <h3>动电学词汇表</h3>
    <p>按字母顺序整理的电路中法术语与缩写表，每条附法语定义与中文翻译</p>
  </a>

</div>

## 学习建议

电路基础的概念密度不高，但公式与符号约定较多，且考试为法语命题。建议按以下顺序梳理：

1. **先建立静电学的图像。** 从库仑力到电场、场线、电势，再到高斯定理，核心是“场”的观点：不再追踪电荷之间的直接作用，而是先求场，再由 \(\vec{F}=q\vec{E}\) 求力。高斯定理的难点在对称性分析，复习时先判断场的方向与依赖变量，再选高斯面。

2. **抓住“微观—宏观”两条线。** 动电学部分从电子运动讲到电流密度与微观欧姆定律，再转向电流强度、电压、电阻等宏观量。复习时把 \(J\leftrightarrow I\)、\(\sigma\leftrightarrow R\)、\(\vec{E}\leftrightarrow U\) 这三组对应关系串起来，公式就不容易混。

3. **记公式时同时记适用条件。** 欧姆定律只适用于欧姆导体，焦耳效应的 \(P=RI^2\) 也只对电阻成立；电容器公式 \(Q=CU\)、\(E=\frac12CU^2\) 与电阻公式不要混用。静电学中，高斯定理对任意闭合曲面成立，但只有高对称情形才能直接求出场。

4. **符号约定先定后算。** 二端元件的接收器约定与电源约定、基尔霍夫定律中的电流/电压正负号、偶极矩由负电荷指向正电荷，都是最容易出错的地方。列方程前先在图上标清方向。

5. **注意单位与数量级。** mm\(^2\) 与 m\(^2\)、mA 与 A、m\(\Omega\) 与 \(\Omega\) 的换算在例题中反复出现；算完后用单位检查等式是否齐次，是快速验算的好方法。

6. **熟悉法语术语。** 考试为法语命题，intensité、tension、dipôle、maille、nœud、équipotentielle 等术语需要做到看到即懂。复习时可先遮住中文，直接阅读讲义的法语部分，再用词汇表查漏补缺。
