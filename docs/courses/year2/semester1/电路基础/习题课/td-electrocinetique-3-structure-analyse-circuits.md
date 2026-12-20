---
title: 动电学 TD3 电路的结构与分析解答
comments: true
---

# 动电学 TD 3　电路的结构与分析

<div class="lecture-hero">
<p class="lecture-hero__fr">TD 3 — Structure et analyse des circuits électriques · Corrigé</p>
<p class="lecture-badge">CORRIGÉ · 教师解答</p>
<p class="lecture-hero__meta">中法对照讲义 · 动电学与电路</p>
</div>

!!! info "阅读说明"

    本页依据 Maël BALLUET 老师的《Électrocinétique et circuits électriques》习题课订正版（第 21–32 页）逐题整理。法语解答采用教师原文，中文译文紧随其后，公式按原稿顺序排版。

## Exercice 1 : Questions de cours <span class="heading-zh">练习 1：课程思考题</span>

1. Dans un circuit simple constitué d'une source de tension et d'une résistance, l'intensité du courant est plus élevée avant le passage de la résistance et elle chute après. Vrai ou faux ?

    在仅由电压源和电阻构成的简单电路中，电流强度在电阻之前较大，经过电阻之后会下降。对还是错？
    {: .zh }

2. On peut appliquer la loi des mailles uniquement aux circuits contenant des résistances. Vrai ou faux ?

    回路定律只能用于含有电阻的电路。对还是错？
    {: .zh }

3. Le théorème de superposition peut être utilisé dans tous les circuits électriques. Vrai ou faux ?

    叠加定理可用于所有电路。对还是错？
    {: .zh }

4. Comment neutraliser une source de tension idéale ? Et une source de courant idéale ?

    如何将理想电压源置零？理想电流源呢？
    {: .zh }

5. On peut transformer un générateur de Norton en générateur de Thévenin. Vrai ou faux ?

    可以把诺顿电源变换为戴维南电源。对还是错？
    {: .zh }

6. Comment déterminer la tension équivalente et la résistance équivalente de Thévenin d'un circuit ?

    如何确定一个电路的戴维南等效电压和等效电阻？
    {: .zh }

7. Peut-on utiliser les lois de Kirchhoff et le théorème de superposition dans un même circuit ?

    可以在同一个电路中同时使用基尔霍夫定律和叠加定理吗？
    {: .zh }

!!! sol ""

    <strong>1.</strong> Correction. Faux. La charge étant conservée, l’intensité du courant est la même avant et après la résistance.

    错。由于电荷守恒，电阻前后的电流强度相同。
    {: .zh }

    <strong>2.</strong> Correction. Faux. La loi des mailles fonctionne pour tous types de dipôles, car l’énergie potentielle est conservée.

    错。由于势能守恒，回路定律适用于所有类型的二端元件。
    {: .zh }

    <strong>3.</strong> Correction. Faux. Le théorème de superposition ne fonctionne que pour les circuits linéaire, ne contenant par exemple que des sources de tension et de courant indépendantes et des résistances.

    错。叠加定理仅适用于线性电路，例如仅含独立电压源、独立电流源和电阻的电路。
    {: .zh }

    <strong>4.</strong> Correction. Une source de tension idéale neutralisée est remplacée par un fil (court-circuit). Une source de courant idéale neutralisée est remplacée par un circuit ouvert.

    理想电压源置零时用导线代替（短路），理想电流源置零时用开路代替。
    {: .zh }

    <strong>5.</strong> Correction. Vrai. Les deux générateurs sont équivalents. La relation entre la tension de Thévenin et le courant de Norton est \(U_{\rm Th}=R_NI_N\). La relation entre les résistances de Thévenin et Norton est \(R_{\rm Th}=R_N\).

    对。两种电源等效。戴维南电压与诺顿电流满足 \(U_{\rm Th}=R_NI_N\)，戴维南电阻与诺顿电阻满足 \(R_{\rm Th}=R_N\)。
    {: .zh }

    <strong>6.</strong> Correction. La tension équivalente est obtenue en calculant la tension aux bornes du circuit lorsque la charge est débranchée (circuit ouvert). La résistance équivalente est obtenue lorsque toutes les sources de tension et de courant sont neutralisées.

    断开负载（开路）时，计算电路两端的电压即可得到等效电压。将所有电压源和电流源置零后可求得等效电阻。
    {: .zh }

    <strong>7.</strong> Correction. Oui, les lois de Kirchhoff peuvent être utilisées pour calculer les contributions de chaque source.

    可以。可利用基尔霍夫定律计算各个电源的贡献。
    {: .zh }

!!! warning "Vocabulaire clé &nbsp;&nbsp; 重点词汇<br><span class='zh-title'>练习 1 核心术语</span>"

    - <strong>loi des mailles</strong>：回路电压定律（基尔霍夫电压定律）
    - <strong>loi des nœuds</strong>：节点电流定律（基尔霍夫电流定律）
    - <strong>source de tension / de courant idéale</strong>：理想电压源 / 理想电流源
    - <strong>court-circuit / circuit ouvert</strong>：短路 / 开路
    - <strong>théorème de superposition</strong>：叠加定理
    - <strong>générateur de Thévenin / de Norton</strong>：戴维南电源 / 诺顿电源
    - <strong>tension à vide</strong>：开路电压（空载电压）
    - <strong>courant de court-circuit</strong>：短路电流
    - <strong>source liée (ou dépendante)</strong>：受控源
    - <strong>circuit linéaire</strong>：线性电路

## Exercice 2 : Résistance équivalente <span class="heading-zh">练习 2：等效电阻</span>

<span class="lecture-figure"><img class="fig-light" src="../../../../../../assets/images/lectures/electrocinetique/td3_elec_corrige/fig-01.svg" alt="电阻 R 的联结"><img class="fig-dark" src="../../../../../../assets/images/lectures/electrocinetique/td3_elec_corrige/fig-01-dark.svg" alt="电阻 R 的联结"></span>

<p class="lecture-caption arithmatex"><span class="caption-fr arithmatex"><em>Figure 3.1</em> — Association de résistances \(R\).</span><br>图 3.1：电阻 \(R\) 的联结。</p>

La résistance équivalente à l'association représentée par la figure 3.1 est \(R_{\mathrm{eq}}=50~\Omega\). Quelle est la valeur de \(R\) ?

图 3.1 所示电阻组合的等效电阻为 \(R_{\mathrm{eq}}=50~\Omega\)。求 \(R\) 的值。
{: .zh }

!!! sol ""

    Correction. Les trois résistances de gauche sont en parallèle. On note \(R_{a}\) la résistance équivalente de cette association :

    左边三个电阻并联，记这组电阻的等效电阻为 \(R_a\)。
    {: .zh }

    \[
    \begin{aligned}
    \frac1{R_a}&=\sum_{i=1}^3\frac1R \\
    &=\frac3R \\
    R_a&=\frac R3
    \end{aligned}
    \]

    Les deux résistances de droite sont en parallèle. On note \(R_{b}\) la résistance équivalente de cette association :

    右边两个电阻并联，记这组电阻的等效电阻为 \(R_b\)。
    {: .zh }

    \[
    \begin{aligned}
    \frac1{R_b}&=\sum_{i=1}^2\frac1R \\
    &=\frac2R \\
    R_b&=\frac R2
    \end{aligned}
    \]

    Les deux résistances équivalentes \(R_{a}\) et \(R_{b}\) sont en série. Donc :

    两个等效电阻 \(R_a\) 与 \(R_b\) 串联，故
    {: .zh }

    \[
    \begin{aligned}
    R_{\rm eq}&=R_a+R_b \\
    &=\frac R3+\frac R2 \\
    R&=\frac65R_{\rm eq} \\
    &=\left(\frac{6\times50}5\right)\Omega \\
    &=60\,\Omega
    \end{aligned}
    \]

!!! warning "Vocabulaire clé &nbsp;&nbsp; 重点词汇<br><span class='zh-title'>练习 2 核心术语</span>"

    - <strong>résistance équivalente</strong>：等效电阻
    - <strong>association en série</strong>：串联
    - <strong>association en parallèle</strong>：并联
    - <strong>nœud</strong>：节点
    - <strong>branche</strong>：支路
    - <strong>borne d'entrée / de sortie</strong>：输入端子 / 输出端子
    - <strong>schéma équivalent</strong>：等效电路

## Exercice 3 : Conception d'un diviseur de tension <span class="heading-zh">练习 3：分压器的设计</span>

À partir d'une source de tension idéale \(U_E=5\)&nbsp;V, on souhaite créer un diviseur de tension pour obtenir une tension \(U_S=1\)&nbsp;V. Or, on ne peut utiliser que des résistances \(R=10\)&nbsp;k\(\Omega\). Proposer un circuit diviseur de tension permettant d'obtenir la tension \(U_S\) à partir de \(U_E\), en utilisant le moins de composants possible.

由理想电压源 \(U_E=5\)&nbsp;V 出发，希望用分压器得到电压 \(U_S=1\)&nbsp;V。但手头只有 \(R=10\)&nbsp;k\(\Omega\) 的电阻。请提出一个分压电路，由 \(U_E\) 得到 \(U_S\)，并要求所用元件数最少。
{: .zh }

!!! sol ""

    Correction. On souhaite obtenir un ratio :

    希望得到的比值为
    {: .zh }

    \[
    \frac{U_S}{U_E}=\frac15
    \]

    On note \(R_{1}\) et \(R_{2}\) les résistances équivalente du diviseur de tension, avec \(U_{S}\) correspondant à la tension aux bornes de \(R_{2}\) (figure 3.2). Pour obtenir le ratio souhaité, il faut :

    记分压器的两个等效电阻为 \(R_1\) 和 \(R_2\)，其中 \(U_S\) 是 \(R_2\) 两端的电压（图 3.2）。为得到所需比值，须满足
    {: .zh }

    \[
    \begin{aligned}
    \frac{R_2}{R_1+R_2}&=\frac{U_S}{U_E}=\frac15 \\
    R_2&=\frac{R_1+R_2}5 \\
    \frac{R_1}{R_2}&=4
    \end{aligned}
    \]

    On sait que deux résistance R en série donnent une résistance équivalente égale à 2R. De même, deux résistance R en parallèle donnent une résistance équivalente égale à \(\frac R2\). Donc pour obtenir \(\frac{R_1}{R_2}=4\), on utilise deux résistances R en série pour créer \(R_{1}\), et deux résistances R en parallèle pour créer \(R_{2}\) (figure 3.2). On obtient ainsi :

    两个阻值为 \(R\) 的电阻串联，等效电阻为 \(2R\)。同样，两个阻值为 \(R\) 的电阻并联，等效电阻为 \(R/2\)。因此要使 \(R_1/R_2=4\)，用两个 \(R\) 串联构成 \(R_1\)，再用两个 \(R\) 并联构成 \(R_2\)（图 3.2）。于是得到
    {: .zh }

    \[
    \begin{aligned}
    \frac{R_1}{R_2}&=\frac{2R}{R/2} \\
    &=4
    \end{aligned}
    \]

    <span class="lecture-figure"><img class="fig-light" src="../../../../../../assets/images/lectures/electrocinetique/td3_elec_corrige/fig-03.svg" alt="用四个电阻 R 实现的分压器"><img class="fig-dark" src="../../../../../../assets/images/lectures/electrocinetique/td3_elec_corrige/fig-03-dark.svg" alt="用四个电阻 R 实现的分压器"></span>

    Figure 3.2 · 分压器

!!! warning "Vocabulaire clé &nbsp;&nbsp; 重点词汇<br><span class='zh-title'>练习 3 核心术语</span>"

    - <strong>diviseur de tension</strong>：分压器
    - <strong>tension d'entrée / de sortie</strong>：输入电压 / 输出电压
    - <strong>rapport de division</strong>：分压比
    - <strong>résistances en série / en parallèle</strong>：串联电阻 / 并联电阻
    - <strong>à vide</strong>：空载
    - <strong>composant</strong>：元件
    - <strong>montage optimal</strong>：最优电路方案

## Exercice 4 : Étude de circuit en T et en Π <span class="heading-zh">练习 4：T 形与 Π 形电路的研究</span>

<span class="lecture-figure"><img class="fig-light" src="../../../../../../assets/images/lectures/electrocinetique/td3_elec_corrige/fig-04.svg" alt="T 形电路"><img class="fig-dark" src="../../../../../../assets/images/lectures/electrocinetique/td3_elec_corrige/fig-04-dark.svg" alt="T 形电路"></span>

<p class="lecture-caption arithmatex"><span class="caption-fr arithmatex"><em>Figure 3.3 (a)</em> — Montage en T.</span><br>图 3.3（a）：T 形电路。</p>

<span class="lecture-figure"><img class="fig-light" src="../../../../../../assets/images/lectures/electrocinetique/td3_elec_corrige/fig-05.svg" alt="Π 形电路"><img class="fig-dark" src="../../../../../../assets/images/lectures/electrocinetique/td3_elec_corrige/fig-05-dark.svg" alt="Π 形电路"></span>

<p class="lecture-caption arithmatex"><span class="caption-fr arithmatex"><em>Figure 3.3 (b)</em> — Montage en \(\Pi\).</span><br>图 3.3（b）：Π 形电路。</p>

On considère les deux circuits de la figure 3.3. En utilisant le théorème de Thévenin ou de Norton :

考虑图 3.3 中的两个电路。利用戴维南或诺顿定理：
{: .zh }

1. Démontrer que la tension \(U_L\) aux bornes de la résistance \(R_L\) du circuit en T de la figure 3.3a ne dépend pas de la résistance \(R_2\).

    证明图 3.3a 的 T 形电路中，电阻 \(R_L\) 两端的电压 \(U_L\) 与电阻 \(R_2\) 无关。
    {: .zh }

2. Démontrer que le courant \(I_L\) traversant la résistance \(R_L\) du circuit de la figure 3.3b ne dépend pas de la résistance \(R_1\).

    证明图 3.3b 电路中流过电阻 \(R_L\) 的电流 \(I_L\) 与电阻 \(R_1\) 无关。
    {: .zh }

!!! sol ""

    <strong>1.</strong> Correction. On applique le théorème de Thévenin pour trouver un circuit équivalent. Dans un premier temps, on supprime la résistance de charge \(R_{L}\). On applique le théorème de superposition pour déterminer la source de tension équivalente de Thévenin \(U_{Th}\) : — On neutralise la source de courant \(I_{2}\) (on la remplace par un circuit ouvert). L’intensité du courant circulant dans la résistance \(R_{1}\) est nulle, donc la tension à ses borne est nulle aussi. La tension aux bornes du circuit est :

    应用戴维南定理求等效电路。首先移去负载电阻 \(R_L\)，用叠加定理求戴维南等效电压源 \(U_{\rm Th}\)。将电流源 \(I_2\) 置零（用开路代替），流过 \(R_1\) 的电流为零，故其两端电压也为零。电路端电压为
    {: .zh }

    \[
    U_{\rm Th,1}=U_1
    \]

    — On neutralise la source de tension \(U_{1}\) (on la remplace par un court-circuit). Le courant d’intensité \(I_{2}\) traverse la résistance \(R_{1}\). La tension aux bornes du circuit correspond à la tension aux bornes de la résistance \(R_{1}\) :

    将电压源 \(U_1\) 置零（用短路代替）。电流 \(I_2\) 流过 \(R_1\)，电路端电压就是 \(R_1\) 两端的电压。
    {: .zh }

    \[
    U_{\rm Th,2}=-I_2R_1
    \]

    La tension équivalente de Thévenin \(U_{Th}\) est donc :

    因此戴维南等效电压为
    {: .zh }

    \[
    \begin{aligned}
    U_{\rm Th}&=U_{\rm Th,1}+U_{\rm Th,2} \\
    &=U_1-I_2R_1
    \end{aligned}
    \]

    Dans un second temps, on neutralise toutes les sources de tension et de courant pour déterminer la résistance équivalente de Thévenin \(R_{Th}\). On obtient :

    第二步，将所有电压源和电流源置零，求戴维南等效电阻，得
    {: .zh }

    \[
    R_{\rm Th}=R_1
    \]

    On peut donc déterminer la tension \(U_{L}\) aux bornes de la résistance de charge \(R_{L}\) en utilisant le circuit équivalent de Thévenin :

    于是可用戴维南等效电路确定负载电阻 \(R_L\) 两端的电压 \(U_L\)。
    {: .zh }

    \[
    \begin{aligned}
    U_L&=U_{\rm Th}\frac{R_L}{R_L+R_{\rm Th}} \\
    &=(U_1-I_2R_1)\frac{R_L}{R_L+R_1}
    \end{aligned}
    \]

    La tension \(U_{L}\) aux bornes de la résistance de charge \(R_{L}\) ne dépend pas de la résistance \(R_{2}\).

    负载电阻 \(R_L\) 两端的电压 \(U_L\) 与电阻 \(R_2\) 无关。
    {: .zh }

    <strong>2.</strong> Correction. On applique le théorème de Norton pour trouver un circuit équivalent. Dans un premier temps, on remplace la résistance de charge \(R_{L}\) par un court-circuit. On applique le théorème de superposition pour déterminer la source de courant équivalente de Norton \(I_{N}\) : — On neutralise la source de courant \(I_{2}\) (on la remplace par un circuit ouvert). La tension aux bornes de la résistance \(R_{2}\) est \(U_{1}\). Le courant sortant du circuit correspond au courant circulant à travers la résistance \(R_{2}\) :

    应用诺顿定理求等效电路。首先用短路代替负载电阻 \(R_L\)，用叠加定理求诺顿等效电流源 \(I_N\)。将电流源 \(I_2\) 置零（用开路代替）。\(R_2\) 两端的电压为 \(U_1\)，流出电路的电流就是流过 \(R_2\) 的电流。
    {: .zh }

    \[
    I_{N,1}=\frac{U_1}{R_2}
    \]

    — On neutralise la source de tension \(U_{1}\) (on la remplace par un court-circuit). La tension aux bornes de la résistance \(R_{2}\) est nulle, donc l’intensité du courant qui la traverse est nulle aussi. Le courant sortant du circuit est :

    将电压源 \(U_1\) 置零（用短路代替）。\(R_2\) 两端的电压为零，故流过它的电流也为零。流出电路的电流为
    {: .zh }

    \[
    I_{N,2}=I_2
    \]

    Le courant équivalent de Norton \(I_{N}\) est donc :

    因此诺顿等效电流为
    {: .zh }

    \[
    \begin{aligned}
    I_N&=I_{N,1}+I_{N,2} \\
    &=\frac{U_1}{R_2}+I_2
    \end{aligned}
    \]

    Dans un second temps, on neutralise toutes les sources de tension et de courant pour déterminer la résistance équivalente de Norton \(R_{N}\). On obtient :

    第二步，将所有电压源和电流源置零，求诺顿等效电阻，得
    {: .zh }

    \[
    R_N=R_2
    \]

    On peut donc déterminer l’intensité du courant \(I_{L}\) traversant la résistance de charge \(R_{L}\) en utilisant le circuit équivalent de Norton :

    于是可用诺顿等效电路确定流过负载电阻 \(R_L\) 的电流 \(I_L\)。
    {: .zh }

    \[
    \begin{aligned}
    I_L&=I_N\frac{R_N}{R_L+R_N} \\
    &=\left(\frac{U_1}{R_2}+I_2\right)\frac{R_2}{R_L+R_2}
    \end{aligned}
    \]

    L’intensité du courant \(I_{L}\) traversant la résistance de charge \(R_{L}\) ne dépend pas de la résistance \(R_{1}\).

    流过负载电阻 \(R_L\) 的电流 \(I_L\) 与电阻 \(R_1\) 无关。
    {: .zh }

!!! warning "Vocabulaire clé &nbsp;&nbsp; 重点词汇<br><span class='zh-title'>练习 4 核心术语</span>"

    - <strong>montage en T / en \(\Pi\)</strong>：T 形电路 / Π 形电路
    - <strong>théorème de superposition</strong>：叠加定理
    - <strong>neutraliser une source</strong>：将电源置零
    - <strong>circuit ouvert / court-circuit</strong>：开路 / 短路
    - <strong>port (bornes du dipôle)</strong>：端口（二端网络的接线端）
    - <strong>tension à vide</strong>：开路电压（空载电压）
    - <strong>théorème de Thévenin / de Norton</strong>：戴维南定理 / 诺顿定理
    - <strong>tension de Thévenin / courant de Norton</strong>：戴维南电压 / 诺顿电流
    - <strong>courant de court-circuit</strong>：短路电流
    - <strong>conversion Thévenin–Norton</strong>：戴维南–诺顿变换
    - <strong>dipôle équivalent (boîte noire)</strong>：等效二端网络（黑箱）
    - <strong>source de courant idéale</strong>：理想电流源

## Exercice 5 : Le pont de Wheatstone <span class="heading-zh">练习 5：惠斯通电桥</span>

On considère le circuit de la figure 3.4, appelé pont de Wheatstone. Il est composé d'une source de tension idéale \(U_E\), de trois résistances connues \(R_1\), \(R_2\) et \(R_3\), et d'une résistance \(R_x\) qu'on souhaite mesurer. On note \(U_S\) la tension entre les points \(A\) et \(B\).

考虑图 3.4 所示的电路，称为惠斯通电桥。它由理想电压源 \(U_E\)、三个已知电阻 \(R_1\)、\(R_2\)、\(R_3\) 以及待测电阻 \(R_x\) 组成。记 \(A\)、\(B\) 两点之间的电压为 \(U_S\)。
{: .zh }

<span class="lecture-figure"><img class="fig-light" src="../../../../../../assets/images/lectures/electrocinetique/td3_elec_corrige/fig-06.svg" alt="惠斯通电桥"><img class="fig-dark" src="../../../../../../assets/images/lectures/electrocinetique/td3_elec_corrige/fig-06-dark.svg" alt="惠斯通电桥"></span>

<p class="lecture-caption arithmatex"><span class="caption-fr arithmatex"><em>Figure 3.4</em> — Pont de Wheatstone.</span><br>图 3.4：惠斯通电桥。</p>

**1.** Déterminer l'expression de \(U_S\) en fonction de \(R_1\), \(R_2\), \(R_3\), \(R_x\) et \(U_E\).

**1.** 求 \(U_S\) 关于 \(R_1\)、\(R_2\)、\(R_3\)、\(R_x\) 和 \(U_E\) 的表达式。
{: .zh }

La valeur de \(R_x\) varie autour d'une valeur nominale qu'on note \(R_0\). On note donc \(R_x=R_0+\Delta R_x\).

\(R_x\) 在其标称值 \(R_0\) 附近变化，故记 \(R_x=R_0+\Delta R_x\)。
{: .zh }

**2.** On considère le circuit à l'équilibre lorsque la tension \(U_S=0\). On souhaite être à l'équilibre lorsque \(R_x=R_0\) (valeur nominale). Déterminer la relation entre les quatre résistances permettant d'obtenir l'équilibre.

**2.** 当电压 \(U_S=0\) 时，称电桥平衡。希望在 \(R_x=R_0\)（标称值）时达到平衡。求四个电阻之间满足的平衡关系。
{: .zh }

**3.** On souhaite utiliser le pont de Wheatstone pour mesurer la valeur de la résistance \(R_x\) qui est inconnue (\(R_0\) est connue, et \(\Delta R_x\) est inconnue). Démontrer que la sensibilité \(S\) du circuit est maximale lorsque \(R_3=R_0\). L'expression de la sensibilité \(S\) est :

**3.** 希望用惠斯通电桥测量未知电阻 \(R_x\) 的值（\(R_0\) 已知，\(\Delta R_x\) 未知）。证明当 \(R_3=R_0\) 时，电路的灵敏度 \(S\) 最大。灵敏度的定义为：
{: .zh }

\[
S=\left|\frac{dU_S}{dR_x}\right|.
\]

**4.** En déduire la sensibilité \(S\) du circuit pour \(R_1=R_2=R_3=R_0\). Faire l'application numérique pour \(U_E=3{,}3\)&nbsp;V et \(R_0=100~\Omega\). On suppose \(R_0\gg\Delta R_x\).

**4.** 由此求 \(R_1=R_2=R_3=R_0\) 时电路的灵敏度 \(S\)。取 \(U_E=3{,}3\)&nbsp;V、\(R_0=100~\Omega\) 进行数值计算。假设 \(R_0\gg\Delta R_x\)。
{: .zh }

On remplace la résistance \(R_x\) par un capteur de température de type PT100, dont la résistance varie en fonction de la température :

将电阻 \(R_x\) 替换为 PT100 型温度传感器，其电阻随温度变化：
{: .zh }

\[
R(T)=R_0(1+\alpha T).
\]

**5.** Déterminer l'expression de la température \(T\) en fonction de \(U_S\). On utilise \(R_1=R_2=R_3=R_0\).

**5.** 求温度 \(T\) 关于 \(U_S\) 的表达式。取 \(R_1=R_2=R_3=R_0\)。
{: .zh }

**6.** Déterminer la sensibilité \(S_T\) du circuit par rapport à la température. En déduire la sensibilité au voisinage de \(T=0\)&nbsp;°C, avec \(R_0=100~\Omega\) et \(\alpha=3{,}85\times10^{-3}\)&nbsp;°C\(^{-1}\).

**6.** 求电路对温度的灵敏度 \(S_T\)。由此求出 \(T=0\)&nbsp;°C 附近的灵敏度，已知 \(R_0=100~\Omega\)、\(\alpha=3{,}85\times10^{-3}\)&nbsp;°C\(^{-1}\)。
{: .zh }

On utilise un appareil de mesure avec une résistance interne \(R_L\) pour mesurer la tension \(U_S\). Cela est équivalent à brancher une charge \(R_L\) entre les points \(A\) et \(B\) du circuit.

测量 \(U_S\) 的仪器具有内阻 \(R_L\)，这等效于在电路的 \(A\)、\(B\) 两点之间接入负载 \(R_L\)。
{: .zh }

**7.** Utiliser le théorème de Thévenin pour déterminer l'influence de la résistance \(R_L\) sur la mesure de la tension \(U_S\). On rappelle que \(R_0\gg\Delta R_x\).

**7.** 利用戴维南定理，确定电阻 \(R_L\) 对电压 \(U_S\) 测量的影响。已知 \(R_0\gg\Delta R_x\)。
{: .zh }

**8.** Quelle condition doit vérifier \(R_L\) pour que l'erreur relative de mesure soit inférieure à \(1\)&nbsp;% ?

**8.** \(R_L\) 应满足什么条件，才能使测量的相对误差小于 \(1\)&nbsp;%？
{: .zh }

!!! sol ""

    <strong>1.</strong> Correction. Le pont de Wheatstone est constitué de deux diviseurs de tension. On calcule donc la tension aux bornes de \(R_{2}\) notée \(U_{A}\) :

    惠斯通电桥由两个分压器组成。先计算 \(R_2\) 两端的电压，记作 \(U_A\)。
    {: .zh }

    \[
    U_A=U_E\frac{R_2}{R_1+R_2}
    \]

    et la tension aux bornes de \(R_{x}\) notée \(U_{B}\) :

    再计算 \(R_x\) 两端的电压，记作 \(U_B\)。
    {: .zh }

    \[
    U_B=U_E\frac{R_x}{R_3+R_x}
    \]

    La tension \(U_{S}\) entre les points A et B correspond à :

    \(A\)、\(B\) 两点间的电压 \(U_S\) 为
    {: .zh }

    \[
    \begin{aligned}
    U_S&=U_A-U_B \\
    &=U_E\left(\frac{R_2}{R_1+R_2}-\frac{R_x}{R_3+R_x}\right)
    \end{aligned}
    \]

    <strong>2.</strong> Correction. On souhaite obtenir \(U_{S}\) = 0 pour \(R_{x}\) = \(R_{0}\). On a donc :

    希望在 \(R_x=R_0\) 时得到 \(U_S=0\)，故
    {: .zh }

    \[
    \begin{aligned}
    U_S&=0 \\
    U_E\left(\frac{R_2}{R_1+R_2}-\frac{R_0}{R_3+R_0}\right)&=0 \\
    \frac{R_2}{R_1+R_2}&=\frac{R_0}{R_3+R_0} \\
    R_2R_3+R_2R_0&=R_1R_0+R_2R_0 \\
    R_2R_3&=R_1R_0
    \end{aligned}
    \]

    <strong>3.</strong> Correction. On détermine la sensibilité S du circuit :

    求电路的灵敏度 \(S\)。
    {: .zh }

    \[
    \begin{aligned}
    U_S&=U_E\left(\frac{R_2}{R_1+R_2}-\frac{R_x}{R_3+R_x}\right) \\
    \frac{dU_S}{dR_x}&=-U_E\left(\frac1{R_3+R_x}-\frac{R_x}{(R_3+R_x)^2}\right) \\
    &=-U_E\frac{R_3}{(R_3+R_x)^2} \\
    S&=\left|\frac{dU_S}{dR_x}\right|=U_E\frac{R_3}{(R_3+R_x)^2}
    \end{aligned}
    \]

    On remarque que la sensibilité S ne dépend pas de \(R_{1}\) et \(R_{2}\). Notons \(k=\frac{R_3}{R_0}\). Notons aussi que k > 0. À l’équilibre (\(R_{x}\) = \(R_{0}\)), on obtient :

    灵敏度 \(S\) 与 \(R_1\) 和 \(R_2\) 无关。令 \(k=R_3/R_0\)，注意 \(k>0\)。平衡时（\(R_x=R_0\)），得
    {: .zh }

    \[
    \begin{aligned}
    S_0&=U_E\frac{R_3}{(R_3+R_0)^2} \\
    &=\frac{U_E}{R_0}\frac{k}{(1+k)^2}
    \end{aligned}
    \]

    On souhaite maximiser \(S_{0}\). On calcul donc la dérivé de \(S_{0}\) par rapport à k :

    为使 \(S_0\) 最大，求 \(S_0\) 对 \(k\) 的导数。
    {: .zh }

    \[
    \begin{aligned}
    \frac{dS_0}{dk}&=\frac{U_E}{R_0}\left(\frac1{(1+k^2)}-\frac{2k}{(1+k)^3}\right) \\
    &=\frac{U_E}{R_0}\frac{1-k}{(1+k)^3}
    \end{aligned}
    \]

    On obtient le tableau de variation suivant :

    得到如下变化表。
    {: .zh }

    \[
    \begin{array}{c|ccccc}k&0&&1&&+\infty\\\hline\frac{dS_0}{dk}&&+&0&-&\\\hline S_0&0&\nearrow&\frac{U_E}{4R_0}&\searrow&0\end{array}
    \]

    On en déduit que \(S_{0}\) est maximale pour k = 1. Donc S est maximale lorsque \(R_{3}\) = \(R_{0}\). CQFD.

    由此可知，\(k=1\) 时 \(S_0\) 最大。因此 \(R_3=R_0\) 时 \(S\) 最大。证毕。
    {: .zh }

    <strong>4.</strong> Correction. On reprend le calcul précédent de la sensibilité S :

    沿用前面求灵敏度 \(S\) 的计算。
    {: .zh }

    \[
    \begin{aligned}
    S&=\left|\frac{dU_S}{dR_x}\right|=U_E\frac{R_3}{(R_3+R_x)^2} \\
    &=U_E\frac{R_0}{(R_0+R_0+\Delta R_x)^2} \\
    &\approx U_E\frac{R_0}{(2R_0)^2} \\
    &\approx\frac{U_E}{4R_0} \\
    &\approx\frac{3{,}3\,\mathrm V}{400\,\Omega} \\
    &\approx8{,}25\,\mathrm{mV}\,\Omega^{-1}
    \end{aligned}
    \]

    <strong>5.</strong> Correction. On reprend l’expression de \(U_{S}\) en fonction de \(R_{x}\) :

    再写出 \(U_S\) 关于 \(R_x\) 的表达式。
    {: .zh }

    \[
    \begin{aligned}
    U_S&=U_E\left(\frac{R_2}{R_1+R_2}-\frac{R_x}{R_3+R_x}\right) \\
    &=U_E\left(\frac12-\frac{R_x}{R_0+R_x}\right) \\
    &=U_E\left(\frac12-\frac{R_0(1+\alpha T)}{R_0+R_0(1+\alpha T)}\right) \\
    &=U_E\left(\frac12-\frac{1+\alpha T}{2+\alpha T}\right) \\
    &=-\frac{U_E\alpha T}{4+2\alpha T}
    \end{aligned}
    \]

    On en déduit :

    由此得到
    {: .zh }

    \[
    \begin{aligned}
    U_S&=-\frac{U_E}{\frac4{\alpha T}+2} \\
    \frac4{\alpha T}+2&=-\frac{U_E}{U_S} \\
    \frac1{\alpha T}&=-\frac{U_E+2U_S}{4U_S} \\
    T&=-\frac{4U_S}{\alpha(U_E+2U_S)}
    \end{aligned}
    \]

    <strong>6.</strong> Correction. En utilisant la loi de la chaine (obtenue à partir de la de dérivée d’une fonction composée \((f\circ g)'=g'\times(f'\circ g)\)), on détermine la sensibilité \(S_{T}\) à partir de l’expression de \(U_{S}\) en fonction de la température T :

    利用链式法则（由复合函数求导公式 \((f\circ g)'=g'\times(f'\circ g)\) 得到），从 \(U_S\) 关于温度 \(T\) 的表达式求灵敏度 \(S_T\)。
    {: .zh }

    \[
    \frac{dU_S}{dT}=\frac{dU_S}{dR_x}\times\frac{dR_x}{dT}
    \]

    On a déjà déterminé \(\frac{dU_S}{dR_x}\) :

    前面已经求得 \(dU_S/dR_x\)。
    {: .zh }

    \[
    \frac{dU_S}{dR_x}=-U_E\frac{R_0}{(R_0+R_x)^2}
    \]

    On détermine \(\frac{dR_x}{dT}\) :

    再求 \(dR_x/dT\)。
    {: .zh }

    \[
    \begin{aligned}
    R_x&=R_0(1+\alpha T) \\
    \frac{dR_x}{dT}&=R_0\alpha
    \end{aligned}
    \]

    On en déduit donc :

    由此得到
    {: .zh }

    \[
    \begin{aligned}
    \frac{dU_S}{dT}&=\frac{dU_S}{dR_x}\times\frac{dR_x}{dT} \\
    &=-U_E\frac{R_0^2\alpha}{(R_0+R_x)^2} \\
    &=-U_E\frac{R_0^2\alpha}{(R_0(2+\alpha T))^2} \\
    &=-U_E\frac{\alpha}{(2+\alpha T)^2} \\
    S_T&=\left|\frac{dU_S}{dT}\right|=U_E\frac{\alpha}{(2+\alpha T)^2}
    \end{aligned}
    \]

    Au voisinage de \(T=0\,^\circ\mathrm C\), on a :

    在 \(T=0\,^\circ\mathrm C\) 附近，有
    {: .zh }

    \[
    \begin{aligned}
    S_T(0)&=\frac{U_E\alpha}4 \\
    &=\frac{(3{,}3\,\mathrm V)\times(3{,}85\times10^{-3}\,^\circ\mathrm C^{-1})}4 \\
    &\approx3{,}18\,\mathrm{mV}\,^\circ\mathrm C^{-1}
    \end{aligned}
    \]

    <strong>7.</strong> Correction. On calcul d’abord la tension équivalente de Thévenin \(U_{Th}\). Elle correspond à la tension \(U_{S}\) calculée précédemment sans charge :

    先计算戴维南等效电压 \(U_{\rm Th}\)，它等于此前算出的空载电压 \(U_S\)。
    {: .zh }

    \[
    \begin{aligned}
    U_{\rm Th}&=U_E\left(\frac{R_2}{R_1+R_2}-\frac{R_x}{R_3+R_x}\right) \\
    &=U_E\left(\frac12-\frac{R_x}{R_0+R_x}\right) \\
    &=-\frac{U_E\Delta R_x}{2(2R_0+\Delta R_x)} \\
    &\approx-\frac{U_E}{4R_0}\Delta R_x
    \end{aligned}
    \]

    On détermine ensuite la résistance équivalente de Thévenin \(R_{Th}\), lorsque la source de tension \(U_{E}\) est neutralisée. Les résistances \(R_{1}\) et \(R_{2}\) sont en parallèle. Les résistances \(R_{3}\) et \(R_{x}\) sont en parallèle. Les deux association sont en série :

    再将电压源 \(U_E\) 置零，求戴维南等效电阻 \(R_{\rm Th}\)。\(R_1\) 与 \(R_2\) 并联，\(R_3\) 与 \(R_x\) 并联，两组再串联。
    {: .zh }

    \[
    \begin{aligned}
    R_{\rm Th}&=(R_1\parallel R_2)+(R_3\parallel R_x) \\
    &=(R_0\parallel R_0)+(R_0\parallel R_x) \\
    &=R_0\left(\frac12+\frac{R_x}{R_0+R_x}\right) \\
    &=R_0\left(\frac12+\frac{R_0+\Delta R_x}{2R_0+\Delta R_x}\right) \\
    &\approx R_0
    \end{aligned}
    \]

    On en déduit donc l’expression de \(U_{S}\) :

    由此得到 \(U_S\) 的表达式。
    {: .zh }

    \[
    \begin{aligned}
    U_S&=U_{\rm Th}\frac{R_L}{R_{\rm Th}+R_L} \\
    &\approx-\frac{U_E}{4R_0}\Delta R_x\frac{R_L}{R_0+R_L}
    \end{aligned}
    \]

    <strong>8.</strong> Correction. Lorsqu’on branche la résistance de charge \(R_{L}\) au circuit équivalent de Thévenin, on obtient un diviseur de tension :

    将负载电阻 \(R_L\) 接入戴维南等效电路，就得到一个分压器。
    {: .zh }

    \[
    U_S=U_{\rm Th}\frac{R_L}{R_{\rm Th}+R_L}
    \]

    La résistance équivalente de Thévenin crée une chute de tension \(U_{err}\) :

    戴维南等效电阻产生电压降 \(U_{\rm err}\)，
    {: .zh }

    \[
    U_{\rm err}=U_{\rm Th}-U_S
    \]

    générant une erreur de mesure ϵ :

    从而产生测量误差 \(\epsilon\)。
    {: .zh }

    \[
    \begin{aligned}
    \epsilon&=\frac{U_{\rm Th}-U_S}{U_{\rm Th}} \\
    &=\frac{U_{\rm Th}-U_{\rm Th}\frac{R_L}{R_0+R_L}}{U_{\rm Th}} \\
    &=1-\frac{R_L}{R_0+R_L}
    \end{aligned}
    \]

    On souhaite donc :

    因此要求
    {: .zh }

    \[
    \begin{aligned}
    \epsilon&=1-\frac{R_L}{R_0+R_L}<0.01 \\
    \frac{R_L}{R_0+R_L}&>0.99 \\
    R_L&>0.99(R_0+R_L) \\
    0.01R_L&>0.99R_0 \\
    R_L&>99R_0
    \end{aligned}
    \]

    Si la résistance interne \(R_{L}\) de l’appareil de mesure est au moins 99 fois plus grande que la résistance nominale \(R_{0}\), l’erreur de mesure ϵ est inférieure à 1 %, et donc négligeable.

    若测量仪器的内阻 \(R_L\) 至少为标称电阻 \(R_0\) 的 99 倍，则测量误差 \(\epsilon\) 小于 1%，因而可以忽略。
    {: .zh }

!!! warning "Vocabulaire clé &nbsp;&nbsp; 重点词汇<br><span class='zh-title'>练习 5 核心术语</span>"

    - <strong>pont de Wheatstone</strong>：惠斯通电桥
    - <strong>équilibre du pont</strong>：电桥平衡
    - <strong>valeur nominale</strong>：标称值
    - <strong>sensibilité</strong>：灵敏度
    - <strong>produits en croix</strong>：交叉相乘
    - <strong>capteur PT100</strong>：PT100 温度传感器
    - <strong>résistance interne</strong>：内阻
    - <strong>erreur relative</strong>：相对误差
    - <strong>charge</strong>：负载
    - <strong>tension à vide</strong>：开路电压
