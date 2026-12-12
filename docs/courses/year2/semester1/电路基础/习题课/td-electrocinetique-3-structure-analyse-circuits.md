---
title: 动电学 TD3 电路的结构与分析解答
comments: true
---

# 动电学 TD 3　电路的结构与分析

<div class="lecture-hero">
<p class="lecture-hero__fr">TD 3 — Structure et analyse des circuits électriques · Corrigé</p>
<p class="lecture-badge">CORRIGÉ · 参考解答</p>
<p class="lecture-hero__meta">中法对照讲义 · 动电学与电路</p>
</div>

!!! info "阅读说明"

    本页是动电学部分 TD3 的完整参考解答：五道练习逐题给出推理步骤、公式与结论，每道练习末尾附重点词汇。每段先列法语原文；其下缩进、带深蓝竖条的小字号段落为中文翻译。各题解答集中在带边框的「参考解答」框中，建议先自行作答再核对。电路图由 LaTeX 源文件中的 circuitikz 绘制。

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

    1. <strong>Faux.</strong> Dans un circuit série (une seule maille), l'intensité du courant est la même en tout point du circuit : avant la résistance, à travers elle et après elle. La charge ne s'accumule pas (loi des nœuds). Ce qui « chute » aux bornes de la résistance, c'est la tension (le potentiel), et non le courant : \(U_R=RI\).

        在串联电路（单一回路）中，电流强度在电路各点相同：电阻之前、通过电阻、电阻之后都一样。电荷不会堆积（节点定律）。在电阻两端「下降」的是电压（电势），而不是电流：\(U_R=RI\)。
        {: .zh }

    2. <strong>Faux.</strong> La loi des mailles (loi de Kirchhoff pour les tensions) s'applique à toute maille d'un circuit à constantes localisées, quels que soient les composants : résistances, condensateurs, bobines, sources... Elle traduit la conservation de l'énergie (ou le caractère conservatif du champ électrique en régime quasi stationnaire) et n'a rien de spécifique aux résistances.

        <strong>错。</strong>回路定律（基尔霍夫电压定律）适用于任何集中参数电路的任一回路，无论元件是电阻、电容、电感还是电源……它体现能量守恒（准静态下电场的保守性），并非电阻电路所特有。
        {: .zh }

    3. <strong>Faux.</strong> Le théorème de superposition n'est valable que pour les circuits <strong>linéaires</strong> (dipôles linéaires et sources indépendantes). Il tombe en défaut dès qu'un composant est non linéaire (diode, transistor...) ou lorsque les paramètres dépendent du signal. De plus, on ne peut superposer que les grandeurs linéaires (tensions, courants) : la puissance, proportionnelle au carré du courant, ne se superpose pas.

        <strong>错。</strong>叠加定理只适用于<strong>线性</strong>电路（线性二端元件与独立源）。一旦含有非线性元件（二极管、晶体管……），或元件参数随信号变化，就不再成立。此外只能叠加线性量（电压、电流）；功率与电流的平方成正比，不能叠加。
        {: .zh }

    4. Source de tension idéale : la remplacer par un <strong>court-circuit</strong> (un fil), car sa tension est nulle lorsqu'elle est éteinte. Source de courant idéale : la remplacer par un <strong>circuit ouvert</strong> (la retirer), car son courant est nul. Dit autrement : la résistance interne d'une source de tension idéale est nulle (court-circuit), celle d'une source de courant idéale est infinie (circuit ouvert).

        理想电压源：用<strong>短路</strong>（导线）代替，因为置零后其电压为零。理想电流源：用<strong>开路</strong>（将其移去）代替，因为置零后其电流为零。换言之，理想电压源的内阻为零（短路），理想电流源的内阻为无穷大（开路）。
        {: .zh }

    5. <strong>Vrai.</strong> Un générateur de Norton réel (courant \(I_N\) en parallèle avec \(R_N\)) est équivalent à un générateur de Thévenin réel (f.é.m. \(E_{\mathrm{Th}}=R_NI_N\) en série avec \(R_{\mathrm{Th}}=R_N\)), et réciproquement. La transformation n'est pas définie pour les sources idéales prises isolément : une source de courant idéale (\(R_N\to\infty\)) n'a pas d'équivalent de Thévenin fini, et une source de tension idéale (\(R_N=0\)) n'a pas d'équivalent de Norton fini.

        <strong>对。</strong>实际的诺顿电源（电流 \(I_N\) 与 \(R_N\) 并联）等效于实际的戴维南电源（电动势 \(E_{\mathrm{Th}}=R_NI_N\) 与 \(R_{\mathrm{Th}}=R_N\) 串联），反之亦然。但对理想源本身，该变换没有定义：理想电流源（\(R_N\to\infty\)）没有有限的戴维南等效，理想电压源（\(R_N=0\)）没有有限的诺顿等效。
        {: .zh }

    6. La tension équivalente de Thévenin \(E_{\mathrm{Th}}\) est la <strong>tension à vide</strong> entre les bornes \(A\) et \(B\) (circuit ouvert, aucune charge). La résistance équivalente \(R_{\mathrm{Th}}\) est la résistance vue entre \(A\) et \(B\) lorsqu'on éteint toutes les sources indépendantes (sources de tension \(\to\) court-circuit, sources de courant \(\to\) circuit ouvert). On peut aussi la déduire de \(R_{\mathrm{Th}}=E_{\mathrm{Th}}/I_{\mathrm{cc}}\), où \(I_{\mathrm{cc}}\) est le courant de court-circuit entre \(A\) et \(B\). En présence de sources liées, on applique la méthode de la source auxiliaire (source de test).

        戴维南等效电压 \(E_{\mathrm{Th}}\) 就是端子 \(A\)、\(B\) 之间的<strong>开路电压</strong>（空载电压）。等效电阻 \(R_{\mathrm{Th}}\) 则是关断所有独立源后（电压源→短路，电流源→开路），从 \(A\)、\(B\) 两端看进去的电阻。也可由 \(R_{\mathrm{Th}}=E_{\mathrm{Th}}/I_{\mathrm{cc}}\) 求出，其中 \(I_{\mathrm{cc}}\) 为 \(A\)、\(B\) 间的短路电流。若电路含受控源，则采用外加测试电源法。
        {: .zh }

    7. <strong>Oui</strong>, à condition que le circuit soit linéaire. Les lois de Kirchhoff s'appliquent à tout circuit à constantes localisées ; le théorème de superposition, lui, exige la linéarité. On peut donc décomposer le circuit en sous-circuits ne contenant qu'une seule source indépendante, puis résoudre chaque sous-circuit par les lois de Kirchhoff et additionner les résultats. En revanche, on n'applique pas la superposition aux puissances.

        <strong>可以</strong>，但电路必须是线性的。基尔霍夫定律适用于任何集中参数电路；叠加定理则要求线性。因此可将电路分解为只含一个独立源的子电路，用基尔霍夫定律逐一求解，再把各响应相加。但功率不能叠加。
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

    Notons \(P\) la borne d'entrée (à gauche) et \(Q\) la borne de sortie (à droite). Le fil vertical central relie le nœud supérieur médian au nœud inférieur médian : ces deux points constituent donc un seul et même nœud, que nous notons \(M\).

    记左侧输入端子为 \(P\)，右侧输出端子为 \(Q\)。中间的竖直导线把上方中点和下方中点连接起来，因此这两点是同一个节点，记为 \(M\)。
    {: .zh }

    Les trois résistances du côté gauche — branche supérieure, branche diagonale et branche inférieure — sont toutes connectées entre \(P\) et \(M\) : elles sont donc en parallèle.

    左侧的三个电阻——上支路、对角支路和下支路——都连接在 \(P\) 与 \(M\) 之间，因此三者并联。
    {: .zh }

    \[
    R_{PM}=\frac{R}{3}.
    \]

    Les deux résistances du côté droit sont, elles, connectées entre \(M\) et \(Q\) : elles sont en parallèle.

    右侧的两个电阻则连接在 \(M\) 与 \(Q\) 之间，二者并联。
    {: .zh }

    \[
    R_{MQ}=\frac{R}{2}.
    \]

    Enfin, ces deux groupes sont en série entre \(P\) et \(Q\) :

    最后，这两组电阻在 \(P\) 与 \(Q\) 之间串联：
    {: .zh }

    \[
    R_{\mathrm{eq}}=R_{PM}+R_{MQ}=\frac{R}{3}+\frac{R}{2}=\frac{5R}{6}.
    \]

    On en déduit la valeur de \(R\) :

    由此解出 \(R\)：
    {: .zh }

    \[
    R=\frac{6}{5}R_{\mathrm{eq}}=\frac{6\times50}{5}=60~\Omega.
    \]

    <span class="lecture-figure"><img class="fig-light" src="../../../../../../assets/images/lectures/electrocinetique/td3_elec_corrige/fig-02.svg" alt="P 与 Q 之间的等效电路"><img class="fig-dark" src="../../../../../../assets/images/lectures/electrocinetique/td3_elec_corrige/fig-02-dark.svg" alt="P 与 Q 之间的等效电路"></span>

    <p class="lecture-caption arithmatex"><span class="caption-fr arithmatex"><em>Schéma équivalent</em> — Entre \(P\) et \(Q\).</span><br>等效电路：\(P\) 与 \(Q\) 之间。</p>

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

    Pour un diviseur de tension à vide (sans charge), la tension de sortie s'écrit

    对于空载（无负载）分压器，输出电压为
    {: .zh }

    \[
    U_S=U_E\,\frac{R_2}{R_1+R_2}.
    \]

    Il faut donc

    因此要求
    {: .zh }

    \[
    \frac{U_S}{U_E}=\frac{1}{5}
    \quad\Longrightarrow\quad
    \frac{R_2}{R_1+R_2}=\frac{1}{5}
    \quad\Longrightarrow\quad
    R_1=4R_2.
    \]

    Avec des résistances toutes égales à \(R=10\)&nbsp;k\(\Omega\), on réalise \(R_1=2R=20\)&nbsp;k\(\Omega\) en mettant <strong>deux \(R\) en série</strong>, et \(R_2=R/2=5\)&nbsp;k\(\Omega\) en mettant <strong>deux \(R\) en parallèle</strong>. Le montage utilise donc <strong>quatre résistances</strong> au total.

    由于所有电阻均为 \(R=10\)&nbsp;k\(\Omega\)，可将<strong>两个 \(R\) 串联</strong>得到 \(R_1=2R=20\)&nbsp;k\(\Omega\)，将<strong>两个 \(R\) 并联</strong>得到 \(R_2=R/2=5\)&nbsp;k\(\Omega\)。整个电路共使用<strong>四个电阻</strong>。
    {: .zh }

    <span class="lecture-figure"><img class="fig-light" src="../../../../../../assets/images/lectures/electrocinetique/td3_elec_corrige/fig-03.svg" alt="用四个电阻 R 实现的分压器"><img class="fig-dark" src="../../../../../../assets/images/lectures/electrocinetique/td3_elec_corrige/fig-03-dark.svg" alt="用四个电阻 R 实现的分压器"></span>

    <p class="lecture-caption arithmatex"><span class="caption-fr arithmatex"><em>Figure</em> — Diviseur de tension réalisé avec quatre résistances \(R\).</span><br>图：用四个电阻 \(R\) 实现的分压器。</p>

    Vérification :

    验证：
    {: .zh }

    \[
    U_S=5\times\frac{5}{20+5}=5\times\frac{1}{5}=1~\mathrm{V}.
    \]

    <strong>Minimalité.</strong> Trois résistances ne suffisent pas : avec trois résistances égales, les rapports de division accessibles sont \(1/3\), \(1/2\) et \(2/3\) (ou \(1\)), jamais \(1/5\). Quatre résistances sont donc nécessaires, et le montage proposé en utilise exactement quatre : il est optimal.

    <strong>最少性。</strong>三个电阻不够：用三个等值电阻，只能得到 \(1/3\)、\(1/2\)、\(2/3\)（或 \(1\)）的分压比，无法得到 \(1/5\)。因此至少需要四个电阻；上述电路恰好用四个，故为最优。
    {: .zh }

    <strong>Remarque.</strong> Le montage naïf \(R_1=4R\) (quatre résistances en série) et \(R_2=R\) utiliserait cinq résistances ; il est donc moins économique.

    <strong>注。</strong>若采用 \(R_1=4R\)（四个电阻串联）与 \(R_2=R\) 的简单方案，则需要五个电阻，不如上述方案经济。
    {: .zh }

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

<p class="lecture-caption arithmatex"><span class="caption-fr arithmatex"><em>Figure 3.2 (a)</em> — Montage en T.</span><br>图 3.2（a）：T 形电路。</p>

<span class="lecture-figure"><img class="fig-light" src="../../../../../../assets/images/lectures/electrocinetique/td3_elec_corrige/fig-05.svg" alt="Π 形电路"><img class="fig-dark" src="../../../../../../assets/images/lectures/electrocinetique/td3_elec_corrige/fig-05-dark.svg" alt="Π 形电路"></span>

<p class="lecture-caption arithmatex"><span class="caption-fr arithmatex"><em>Figure 3.2 (b)</em> — Montage en \(\Pi\).</span><br>图 3.2（b）：Π 形电路。</p>

On considère les deux circuits de la figure 3.2. En utilisant le théorème de Thévenin ou de Norton :

考虑图 3.2 中的两个电路。利用戴维南或诺顿定理：
{: .zh }

1. Démontrer que la tension \(U_L\) aux bornes de la résistance \(R_L\) du circuit en T de la figure 3.2a ne dépend pas de la résistance \(R_2\).

    证明图 3.2a 的 T 形电路中，电阻 \(R_L\) 两端的电压 \(U_L\) 与电阻 \(R_2\) 无关。
    {: .zh }

2. Démontrer que le courant \(I_L\) traversant la résistance \(R_L\) du circuit de la figure 3.2b ne dépend pas de la résistance \(R_1\).

    证明图 3.2b 电路中流过电阻 \(R_L\) 的电流 \(I_L\) 与电阻 \(R_1\) 无关。
    {: .zh }

!!! sol ""

    <strong>Conventions.</strong> On applique les conventions du cours (chapitre 2) : pour un récepteur, le courant est orienté du potentiel élevé vers le potentiel faible et la tension du potentiel faible vers le potentiel élevé ; pour un générateur, le courant et la tension sont tous deux orientés du potentiel faible vers le potentiel élevé ; on note \(U_{AB}=V_A-V_B\). Pour \(R_L\), récepteur : dans le circuit en T, \(U_L\) est orientée de la borne inférieure vers \(M\) et le courant \(I_L\) de \(M\) vers la borne inférieure ; dans le circuit en \(\Pi\), \(I_L\) est orienté de \(A\) vers \(B\) et \(U_L\) de \(B\) vers \(A\). Dans les deux cas \(U_L=R_LI_L\).

    <strong>约定。</strong>沿用课程第 2 章的约定：对接收器，电流从高电势指向低电势，电压从低电势指向高电势；对电源，电流与电压都从低电势指向高电势；并记 \(U_{AB}=V_A-V_B\)。对接收器 \(R_L\)：T 形电路中，\(U_L\) 由下端子指向 \(M\)，电流 \(I_L\) 由 \(M\) 指向下端子；Π 形电路中，\(I_L\) 由 \(A\) 指向 \(B\)，\(U_L\) 由 \(B\) 指向 \(A\)。两种情形下都有 \(U_L=R_LI_L\)。
    {: .zh }

    <strong>1. Circuit en T.</strong> Nous déterminons \(U_L\) de deux façons : d'abord par le <strong>théorème de superposition</strong>, puis par le <strong>théorème de Thévenin</strong> et son équivalent de <strong>Norton</strong>.

    <strong>1. T 形电路。</strong>用两种方法求 \(U_L\)：先用<strong>叠加定理</strong>，再用<strong>戴维南定理</strong>及其<strong>诺顿</strong>等效。
    {: .zh }

    <strong>a) Théorème de superposition.</strong> Le circuit contient deux sources indépendantes, \(U_1\) et \(I_2\). On calcule la tension \(U_L\) lorsque chacune agit seule, l'autre étant neutralisée, puis on additionne les deux contributions.

    <strong>a) 叠加定理。</strong>电路含两个独立源 \(U_1\) 与 \(I_2\)。分别让每个源单独作用（另一个置零），求出相应的 \(U_L\)，再把两个分量相加。
    {: .zh }

    <span class="lecture-figure lecture-figure--row"><img class="fig-light" src="../../../../../../assets/images/lectures/electrocinetique/td3_elec_corrige/fig-07.svg" alt="（a1）I₂ 置零后的 T 形电路"><img class="fig-dark" src="../../../../../../assets/images/lectures/electrocinetique/td3_elec_corrige/fig-07-dark.svg" alt="（a1）I₂ 置零后的 T 形电路"><img class="fig-light" src="../../../../../../assets/images/lectures/electrocinetique/td3_elec_corrige/fig-08.svg" alt="（a2）U₁ 置零后的 T 形电路"><img class="fig-dark" src="../../../../../../assets/images/lectures/electrocinetique/td3_elec_corrige/fig-08-dark.svg" alt="（a2）U₁ 置零后的 T 形电路"></span>

    <p class="lecture-caption arithmatex"><span class="caption-fr arithmatex">(a1) \(I_2\) neutralisée (circuit ouvert) · (a2) \(U_1\) neutralisée (court-circuit).</span><br>（a1）\(I_2\) 置零（开路） · （a2）\(U_1\) 置零（短路）。</p>

    <strong>Source \(I_2\) neutralisée.</strong> La source de courant, remplacée par un circuit ouvert, est retirée : le nœud \(B\) est ouvert et aucun courant ne traverse \(R_2\). Le circuit se réduit à \(U_1\), \(R_1\) et \(R_L\) en série :

    <strong>将 \(I_2\) 置零。</strong>电流源用开路代替后移去：节点 \(B\) 开路，\(R_2\) 中无电流。电路化为 \(U_1\)、\(R_1\) 与 \(R_L\) 串联：
    {: .zh }

    \[
    U_L'=U_1\,\frac{R_L}{R_1+R_L}.
    \]

    <strong>Source \(U_1\) neutralisée.</strong> La source de tension est remplacée par un fil : le nœud d'entrée est relié à la masse, et \(R_1\) se retrouve en parallèle avec \(R_L\) entre \(M\) et la masse. La source \(I_2\) impose le courant \(I_2\) dans \(R_2\), de \(M\) vers \(B\), c'est-à-dire sortant de \(M\). En prenant positifs les courants qui sortent du nœud, la loi des nœuds en \(M\) donne :

    <strong>将 \(U_1\) 置零。</strong>电压源用导线代替：输入端接地，\(R_1\) 与 \(R_L\) 变为在 \(M\) 与地之间并联。电流源迫使 \(R_2\) 中流过 \(I_2\)，方向由 \(M\) 到 \(B\)，即流出节点 \(M\)。取流出节点的电流为正，对 \(M\) 列节点方程：
    {: .zh }

    \[
    \frac{U_L''}{R_1}+\frac{U_L''}{R_L}+I_2=0
    \quad\Longrightarrow\quad
    U_L''=-I_2\,(R_1\parallel R_L)
    =-I_2\,\frac{R_1R_L}{R_1+R_L}.
    \]

    Par superposition, on additionne les deux contributions :

    由叠加定理，将两个分量相加：
    {: .zh }

    \[
    U_L=U_L'+U_L''
    =\frac{U_1R_L}{R_1+R_L}-\frac{I_2R_1R_L}{R_1+R_L}
    =\frac{R_L\,(U_1-R_1I_2)}{R_1+R_L}.
    \]

    Cette expression ne fait pas intervenir \(R_2\) : la tension \(U_L\) est donc indépendante de \(R_2\).

    该式不含 \(R_2\)：因此电压 \(U_L\) 与 \(R_2\) 无关。
    {: .zh }

    <strong>b) Vérification par Thévenin et Norton.</strong> Cherchons l'équivalent de Thévenin du circuit vu par \(R_L\), c'est-à-dire entre le nœud \(M\) (borne \(A\)) et la masse (borne \(B\)) : \(U_L=U_{AB}\) est la tension à vide entre ces deux bornes, et \(I_L\) le courant qui sort du circuit par \(A\).

    <strong>b) 用戴维南与诺顿定理验证。</strong>求 \(R_L\) 所接端口（节点 \(M\) 为端子 \(A\)，地为端子 \(B\)）的戴维南等效：\(U_L=U_{AB}\) 就是两端子间的开路电压，\(I_L\) 为从 \(A\) 流出电路的电流。
    {: .zh }

    <span class="lecture-figure lecture-figure--row"><img class="fig-light" src="../../../../../../assets/images/lectures/electrocinetique/td3_elec_corrige/fig-09.svg" alt="（a3）戴维南等效"><img class="fig-dark" src="../../../../../../assets/images/lectures/electrocinetique/td3_elec_corrige/fig-09-dark.svg" alt="（a3）戴维南等效"><img class="fig-light" src="../../../../../../assets/images/lectures/electrocinetique/td3_elec_corrige/fig-10.svg" alt="（a4）诺顿等效"><img class="fig-dark" src="../../../../../../assets/images/lectures/electrocinetique/td3_elec_corrige/fig-10-dark.svg" alt="（a4）诺顿等效"></span>

    <p class="lecture-caption arithmatex"><span class="caption-fr arithmatex">(a3) Équivalent de Thévenin · (a4) Équivalent de Norton.</span><br>（a3）戴维南等效 · （a4）诺顿等效。</p>

    <strong>Tension de Thévenin.</strong> On retire \(R_L\) (circuit ouvert). Le courant dans \(R_2\) reste imposé par la source et vaut \(I_2\) ; la loi des nœuds en \(M\) s'écrit alors

    <strong>戴维南电压。</strong>移去 \(R_L\)（开路）。\(R_2\) 中的电流仍由电流源决定，等于 \(I_2\)；对 \(M\) 列节点方程：
    {: .zh }

    \[
    \frac{E_{\mathrm{Th}}-U_1}{R_1}+I_2=0
    \quad\Longrightarrow\quad
    E_{\mathrm{Th}}=U_1-R_1I_2.
    \]

    <strong>Résistance de Thévenin.</strong> On neutralise les deux sources (\(U_1\) : fil ; \(I_2\) : circuit ouvert). Vue de \(M\), la branche \(R_2\) aboutit à un nœud ouvert : elle ne conduit aucun courant. Il ne reste que \(R_1\) entre \(M\) et la masse :

    <strong>戴维南电阻。</strong>将两个电源置零（\(U_1\)：短路；\(I_2\)：开路）。从 \(M\) 看，\(R_2\) 支路终止于开路节点，不导通电流；只剩 \(R_1\) 接在 \(M\) 与地之间：
    {: .zh }

    \[
    R_{\mathrm{Th}}=R_1.
    \]

    Le diviseur de tension \(R_{\mathrm{Th}}\)–\(R_L\) redonne bien

    由 \(R_{\mathrm{Th}}\) 与 \(R_L\) 组成的分压器给出
    {: .zh }

    \[
    U_L=E_{\mathrm{Th}}\,\frac{R_L}{R_{\mathrm{Th}}+R_L}
    =\frac{R_L(U_1-R_1I_2)}{R_1+R_L}.
    \]

    L'équivalent de Norton s'en déduit par

    其诺顿等效为
    {: .zh }

    \[
    I_N=\frac{E_{\mathrm{Th}}}{R_{\mathrm{Th}}}=\frac{U_1}{R_1}-I_2,
    \qquad
    R_N=R_{\mathrm{Th}}=R_1,
    \]

    et l'on retrouve \(U_L=I_N\,(R_N\parallel R_L)\). Aucune de ces expressions ne contient \(R_2\).

    并且同样得到 \(U_L=I_N\,(R_N\parallel R_L)\)。这些表达式中都不含 \(R_2\)。
    {: .zh }

    <strong>2. Circuit en \(\Pi\).</strong> On procède de la même manière : superposition, puis équivalent de Norton (ou de Thévenin) vu par \(R_L\), entre les nœuds \(A\) et \(B\).

    <strong>2. Π 形电路。</strong>方法相同：先用叠加定理，再求 \(R_L\) 所接端口（节点 \(A\)、\(B\) 之间）的诺顿（或戴维南）等效。
    {: .zh }

    <strong>a) Superposition.</strong> On neutralise successivement \(I_2\) puis \(U_1\).

    <strong>a) 叠加。</strong>依次将 \(I_2\)、\(U_1\) 置零。
    {: .zh }

    <span class="lecture-figure lecture-figure--row"><img class="fig-light" src="../../../../../../assets/images/lectures/electrocinetique/td3_elec_corrige/fig-11.svg" alt="（b1）I₂ 置零后的 Π 形电路"><img class="fig-dark" src="../../../../../../assets/images/lectures/electrocinetique/td3_elec_corrige/fig-11-dark.svg" alt="（b1）I₂ 置零后的 Π 形电路"><img class="fig-light" src="../../../../../../assets/images/lectures/electrocinetique/td3_elec_corrige/fig-12.svg" alt="（b2）U₁ 置零后的 Π 形电路"><img class="fig-dark" src="../../../../../../assets/images/lectures/electrocinetique/td3_elec_corrige/fig-12-dark.svg" alt="（b2）U₁ 置零后的 Π 形电路"></span>

    <p class="lecture-caption arithmatex"><span class="caption-fr arithmatex">(b1) \(I_2\) neutralisée (circuit ouvert) · (b2) \(U_1\) neutralisée (court-circuit).</span><br>（b1）\(I_2\) 置零（开路） · （b2）\(U_1\) 置零（短路）。</p>

    <strong>Source \(I_2\) neutralisée.</strong> Le nœud \(B\) n'est plus relié qu'à \(R_L\) et \(R_2\) : ces deux résistances sont en série. La source \(U_1\) impose sa tension ; \(R_1\), branchée en parallèle sur une source idéale de tension, ne modifie pas le courant dans \(R_L\). On a donc

    <strong>将 \(I_2\) 置零。</strong>节点 \(B\) 只与 \(R_L\)、\(R_2\) 相连：二者串联。电压源 \(U_1\) 保持其电压；\(R_1\) 并联在理想电压源两端，不改变 \(R_L\) 中的电流。因此
    {: .zh }

    \[
    I_L'=\frac{U_1}{R_L+R_2}.
    \]

    Cette expression ne contient pas \(R_1\).

    该式不含 \(R_1\)。
    {: .zh }

    <strong>Source \(U_1\) neutralisée.</strong> La source de tension est remplacée par un fil : le nœud \(A\) est à la masse et \(R_1\), branchée entre \(A\) et la masse, est court-circuitée. La source \(I_2\) prélève au nœud \(B\) un courant \(I_2\) dirigé vers la masse : les courants dans \(R_2\) et \(R_L\) entrent donc en \(B\), l'un depuis la masse, l'autre depuis \(A\). En prenant positifs les courants qui sortent du nœud, la loi des nœuds en \(B\) donne :

    <strong>将 \(U_1\) 置零。</strong>电压源用导线代替：节点 \(A\) 接地，接在 \(A\) 与地之间的 \(R_1\) 被短路。电流源从节点 \(B\) 取走强度为 \(I_2\) 的电流并送往地，因此 \(R_2\) 与 \(R_L\) 中的电流都流入 \(B\)：一个来自地，一个来自 \(A\)。取流出节点的电流为正，对 \(B\) 列节点方程：
    {: .zh }

    \[
    \frac{V_B}{R_L}+\frac{V_B}{R_2}+I_2=0
    \quad\Longrightarrow\quad
    V_B=-I_2\,(R_L\parallel R_2),
    \]

    et, comme \(V_A=0\) :

    又因 \(V_A=0\)：
    {: .zh }

    \[
    I_L''=\frac{V_A-V_B}{R_L}=-\frac{V_B}{R_L}
    =I_2\,\frac{R_2}{R_L+R_2}.
    \]

    Par superposition :

    由叠加定理：
    {: .zh }

    \[
    I_L=I_L'+I_L''
    =\frac{U_1}{R_L+R_2}+\frac{I_2R_2}{R_L+R_2}
    =\frac{U_1+R_2I_2}{R_L+R_2}.
    \]

    Cette expression ne contient pas \(R_1\) : le courant \(I_L\) est donc indépendant de \(R_1\).

    该式不含 \(R_1\)：因此电流 \(I_L\) 与 \(R_1\) 无关。
    {: .zh }

    <strong>b) Vérification par Norton et Thévenin.</strong> Cherchons l'équivalent de Norton du circuit vu par \(R_L\), entre \(A\) et \(B\).

    <strong>b) 用诺顿与戴维南定理验证。</strong>求 \(R_L\) 所接端口（\(A\)、\(B\) 之间）的诺顿等效。
    {: .zh }

    <span class="lecture-figure lecture-figure--row"><img class="fig-light" src="../../../../../../assets/images/lectures/electrocinetique/td3_elec_corrige/fig-13.svg" alt="（b3）诺顿等效"><img class="fig-dark" src="../../../../../../assets/images/lectures/electrocinetique/td3_elec_corrige/fig-13-dark.svg" alt="（b3）诺顿等效"><img class="fig-light" src="../../../../../../assets/images/lectures/electrocinetique/td3_elec_corrige/fig-14.svg" alt="（b4）戴维南等效"><img class="fig-dark" src="../../../../../../assets/images/lectures/electrocinetique/td3_elec_corrige/fig-14-dark.svg" alt="（b4）戴维南等效"></span>

    <p class="lecture-caption arithmatex"><span class="caption-fr arithmatex">(b3) Équivalent de Norton · (b4) Équivalent de Thévenin.</span><br>（b3）诺顿等效 · （b4）戴维南等效。</p>

    <strong>Tension de Thévenin.</strong> On retire \(R_L\) (circuit ouvert). La source \(U_1\) fixe \(V_A=U_1\) ; au nœud \(B\), la loi des nœuds s'écrit \(V_B/R_2+I_2=0\), donc \(V_B=-R_2I_2\). Ainsi

    <strong>戴维南电压。</strong>移去 \(R_L\)（开路）。\(U_1\) 固定 \(V_A=U_1\)；对节点 \(B\) 有 \(V_B/R_2+I_2=0\)，故 \(V_B=-R_2I_2\)。于是
    {: .zh }

    \[
    E_{\mathrm{Th}}=V_A-V_B=U_1+R_2I_2.
    \]

    <strong>Résistance de Thévenin.</strong> On neutralise \(U_1\) (fil) et \(I_2\) (circuit ouvert). Le nœud \(A\) est alors à la masse ; \(R_1\), court-circuitée, n'intervient pas. Entre \(A\) et \(B\) il ne reste que \(R_2\) :

    <strong>戴维南电阻。</strong>将 \(U_1\)（短路）与 \(I_2\)（开路）置零。此时 \(A\) 接地，\(R_1\) 被短路而不起作用；\(A\)、\(B\) 之间只剩 \(R_2\)：
    {: .zh }

    \[
    R_{\mathrm{Th}}=R_2.
    \]

    L'équivalent de Norton a donc pour paramètres

    诺顿等效的参数为
    {: .zh }

    \[
    I_N=\frac{E_{\mathrm{Th}}}{R_{\mathrm{Th}}}=\frac{U_1}{R_2}+I_2,
    \qquad
    R_N=R_{\mathrm{Th}}=R_2.
    \]

    Le courant dans \(R_L\) s'écrit alors

    流过 \(R_L\) 的电流为
    {: .zh }

    \[
    I_L=I_N\,\frac{R_N}{R_N+R_L}
    =\frac{U_1+R_2I_2}{R_2+R_L},
    \]

    ce qui redonne bien l'expression obtenue par superposition, indépendante de \(R_1\).

    与叠加定理所得结果一致，且与 \(R_1\) 无关。\(\qquad\square\)
    {: .zh }

!!! warning "Vocabulaire clé &nbsp;&nbsp; 重点词汇<br><span class='zh-title'>练习 4 核心术语</span>"

    - <strong>montage en T / en \(\Pi\)</strong>：T 形电路 / Π 形电路
    - <strong>théorème de superposition</strong>：叠加定理
    - <strong>neutraliser une source</strong>：将电源置零
    - <strong>circuit ouvert / court-circuit</strong>：开路 / 短路
    - <strong>théorème de Thévenin / de Norton</strong>：戴维南定理 / 诺顿定理
    - <strong>tension de Thévenin / courant de Norton</strong>：戴维南电压 / 诺顿电流
    - <strong>dipôle équivalent</strong>：等效二端网络
    - <strong>source de courant idéale</strong>：理想电流源

## Exercice 5 : Le pont de Wheatstone <span class="heading-zh">练习 5：惠斯通电桥</span>

On considère le circuit de la figure 3.3, appelé pont de Wheatstone. Il est composé d'une source de tension idéale \(U_E\), de trois résistances connues \(R_1\), \(R_2\) et \(R_3\), et d'une résistance \(R_x\) qu'on souhaite mesurer. On note \(U_S\) la tension entre les points \(A\) et \(B\).

考虑图 3.3 所示的电路，称为惠斯通电桥。它由理想电压源 \(U_E\)、三个已知电阻 \(R_1\)、\(R_2\)、\(R_3\) 以及待测电阻 \(R_x\) 组成。记 \(A\)、\(B\) 两点之间的电压为 \(U_S\)。
{: .zh }

<span class="lecture-figure"><img class="fig-light" src="../../../../../../assets/images/lectures/electrocinetique/td3_elec_corrige/fig-06.svg" alt="惠斯通电桥"><img class="fig-dark" src="../../../../../../assets/images/lectures/electrocinetique/td3_elec_corrige/fig-06-dark.svg" alt="惠斯通电桥"></span>

<p class="lecture-caption arithmatex"><span class="caption-fr arithmatex"><em>Figure 3.3</em> — Pont de Wheatstone.</span><br>图 3.3：惠斯通电桥。</p>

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

    <strong>1.</strong> La branche de gauche est un diviseur de tension \(R_1\)–\(R_2\), la branche de droite un diviseur \(R_3\)–\(R_x\). Avec la convention de la figure (\(U_S=V_A-V_B\)) :

    <strong>1.</strong> 左支路是 \(R_1\)–\(R_2\) 分压器，右支路是 \(R_3\)–\(R_x\) 分压器。按图中的取向（\(U_S=V_A-V_B\)）：
    {: .zh }

    \[
    V_A=U_E\,\frac{R_2}{R_1+R_2},
    \qquad
    V_B=U_E\,\frac{R_x}{R_3+R_x},
    \]

    \[
    \boxed{\;U_S=V_A-V_B
    =U_E\left(\frac{R_2}{R_1+R_2}-\frac{R_x}{R_3+R_x}\right)\;}
    \]

    <strong>2.</strong> L'équilibre correspond à \(U_S=0\), c'est-à-dire

    <strong>2.</strong> 平衡对应 \(U_S=0\)，即
    {: .zh }

    \[
    \frac{R_2}{R_1+R_2}=\frac{R_x}{R_3+R_x}.
    \]

    En faisant les produits en croix :

    交叉相乘：
    {: .zh }

    \[
    R_2(R_3+R_x)=R_x(R_1+R_2)
    \quad\Longrightarrow\quad
    R_1R_x=R_2R_3.
    \]

    Pour \(R_x=R_0\), la condition d'équilibre s'écrit donc

    当 \(R_x=R_0\) 时，平衡条件为
    {: .zh }

    \[
    \boxed{\;R_1R_0=R_2R_3\;}
    \qquad\text{soit}\qquad
    R_0=\frac{R_2R_3}{R_1}
    \qquad\text{ou encore}\qquad
    \frac{R_1}{R_2}=\frac{R_3}{R_0}.
    \]

    <strong>3.</strong> La tension \(U_S\) ne dépend de \(R_x\) que par le second terme :

    <strong>3.</strong> \(U_S\) 只通过第二项依赖于 \(R_x\)：
    {: .zh }

    \[
    \frac{dU_S}{dR_x}
    =-U_E\,\frac{d}{dR_x}\left(\frac{R_x}{R_3+R_x}\right)
    =-U_E\,\frac{R_3}{(R_3+R_x)^2}.
    \]

    À l'équilibre (\(R_x=R_0\)), la sensibilité vaut donc

    在平衡点（\(R_x=R_0\)）处，灵敏度为
    {: .zh }

    \[
    S=\left|\frac{dU_S}{dR_x}\right|
    =\frac{U_E\,R_3}{(R_3+R_0)^2}.
    \]

    Cette expression ne dépend que de \(R_3\) (à \(U_E\) et \(R_0\) fixés), et non de \(R_1\) ou \(R_2\) ; la condition d'équilibre \(R_1R_0=R_2R_3\) permet ensuite de choisir \(R_1\) et \(R_2\) pour toute valeur de \(R_3\). Dérivons par rapport à \(R_3\) :

    该式（在 \(U_E\)、\(R_0\) 固定时）只依赖于 \(R_3\)，与 \(R_1\)、\(R_2\) 无关；而平衡条件 \(R_1R_0=R_2R_3\) 允许对任意 \(R_3\) 选取相应的 \(R_1\)、\(R_2\)。对 \(R_3\) 求导：
    {: .zh }

    \[
    \frac{dS}{dR_3}
    =U_E\,\frac{(R_3+R_0)^2-2R_3(R_3+R_0)}{(R_3+R_0)^4}
    =U_E\,\frac{R_0-R_3}{(R_3+R_0)^3}.
    \]

    Cette dérivée s'annule pour \(R_3=R_0\), en changeant de signe (positive pour \(R_3<R_0\), négative pour \(R_3>R_0\)) : la sensibilité est donc <strong>maximale pour \(R_3=R_0\)</strong>. La condition d'équilibre donne alors \(R_1=R_2\), et la sensibilité maximale vaut

    该导数在 \(R_3=R_0\) 处为零且变号（\(R_3<R_0\) 时为正，\(R_3>R_0\) 时为负）：因此灵敏度在 <strong>\(R_3=R_0\) 时最大</strong>。此时平衡条件给出 \(R_1=R_2\)，最大灵敏度为
    {: .zh }

    \[
    S_{\max}=\frac{U_E\,R_0}{(2R_0)^2}=\frac{U_E}{4R_0}.
    \]

    <strong>4.</strong> Pour \(R_1=R_2=R_3=R_0\), le pont est équilibré à \(R_x=R_0\) et la sensibilité vaut

    <strong>4.</strong> 当 \(R_1=R_2=R_3=R_0\) 时，电桥在 \(R_x=R_0\) 处平衡，灵敏度为
    {: .zh }

    \[
    S=\frac{U_E}{4R_0}
    =\frac{3{,}3}{4\times100}
    =8{,}25\times10^{-3}~\mathrm{V}/\Omega
    =8{,}25~\mathrm{mV}/\Omega.
    \]

    En effet, pour \(\Delta R_x\ll R_0\), on peut linéariser :

    事实上，当 \(\Delta R_x\ll R_0\) 时，可作线性化：
    {: .zh }

    \[
    U_S=\frac{U_E(R_0-R_x)}{2(R_0+R_x)}
    =-\frac{U_E\,\Delta R_x}{2(2R_0+\Delta R_x)}
    \approx-\frac{U_E}{4R_0}\,\Delta R_x.
    \]

    <strong>5.</strong> Avec \(R_1=R_2=R_3=R_0\), l'expression de la question 1 devient

    <strong>5.</strong> 当 \(R_1=R_2=R_3=R_0\) 时，第 1 题的表达式化为
    {: .zh }

    \[
    U_S=\frac{U_E}{2}-\frac{U_E\,R_x}{R_0+R_x}
    =\frac{U_E(R_0-R_x)}{2(R_0+R_x)}.
    \]

    En remplaçant \(R_x=R_0(1+\alpha T)\) :

    代入 \(R_x=R_0(1+\alpha T)\)：
    {: .zh }

    \[
    U_S=\frac{U_E\,[R_0-R_0(1+\alpha T)]}{2[R_0+R_0(1+\alpha T)]}
    =-\frac{U_E\,\alpha T}{2(2+\alpha T)}.
    \]

    On inverse cette relation :

    将上式反解：
    {: .zh }

    \[
    2U_S(2+\alpha T)=-U_E\,\alpha T
    \quad\Longrightarrow\quad
    T=-\frac{4U_S}{\alpha\,(U_E+2U_S)}.
    \]

    Comme \(|U_S|\ll U_E\), on peut négliger \(2U_S\) devant \(U_E\) :

    由于 \(|U_S|\ll U_E\)，可忽略分母中的 \(2U_S\)：
    {: .zh }

    \[
    T\approx-\frac{4U_S}{\alpha\,U_E}.
    \]

    Avec les valeurs numériques, \(T\approx-315\,U_S\) (\(U_S\) en V, \(T\) en °C). Avec l'orientation de la figure, \(U_S<0\) lorsque \(T>0\) : la tension de sortie est négative aux températures positives.

    代入数值，\(T\approx-315\,U_S\)（\(U_S\) 以 V 为单位，\(T\) 以 °C 为单位）。按图中的取向，\(T>0\) 时 \(U_S<0\)：正温度对应负的输出电压。
    {: .zh }

    <strong>6.</strong> La sensibilité en température est

    <strong>6.</strong> 温度灵敏度为
    {: .zh }

    \[
    S_T=\left|\frac{dU_S}{dT}\right|
    =\left|-\frac{U_E\,\alpha}{2}\cdot\frac{(2+\alpha T)-\alpha T}{(2+\alpha T)^2}\right|
    =\frac{U_E\,\alpha}{(2+\alpha T)^2}.
    \]

    Au voisinage de \(T=0\)&nbsp;°C :

    在 \(T=0\)&nbsp;°C 附近：
    {: .zh }

    \[
    S_T(0)=\frac{U_E\,\alpha}{4}
    =\frac{3{,}3\times3{,}85\times10^{-3}}{4}
    =3{,}18\times10^{-3}~\mathrm{V/^\circ C}
    =3{,}18~\mathrm{mV/^\circ C}.
    \]

    <strong>7.</strong> Déterminons l'équivalent de Thévenin du pont entre \(A\) et \(B\). La tension équivalente est la tension à vide, c'est-à-dire \(U_S\) calculée plus haut (avec \(R_1=R_2=R_3=R_0\)) :

    <strong>7.</strong> 求电桥在 \(A\)、\(B\) 之间的戴维南等效。等效电压就是开路电压，即前面算出的 \(U_S\)（取 \(R_1=R_2=R_3=R_0\)）：
    {: .zh }

    \[
    E_{\mathrm{Th}}=U_S^{(\text{vide})}
    \approx-\frac{U_E\,\Delta R_x}{4R_0}.
    \]

    Pour la résistance équivalente, on éteint la source \(U_E\) (court-circuit entre les deux rails). Vue de \(A\) et \(B\), la résistance \(R_1\) est en parallèle avec \(R_2\), et \(R_3\) en parallèle avec \(R_x\) ; ces deux groupes sont en série :

    求等效电阻时，将 \(U_E\) 置零（两轨之间短路）。从 \(A\)、\(B\) 看进去，\(R_1\) 与 \(R_2\) 并联，\(R_3\) 与 \(R_x\) 并联，然后两组串联：
    {: .zh }

    \[
    R_{\mathrm{Th}}=(R_1\parallel R_2)+(R_3\parallel R_x)
    =\frac{R_0}{2}+\frac{R_0}{2}=R_0=100~\Omega,
    \]

    où l'on a utilisé \(R_x\approx R_0\) (car \(R_0\gg\Delta R_x\)). En branchant \(R_L\), la tension réellement mesurée est donc

    其中利用了 \(R_x\approx R_0\)（因为 \(R_0\gg\Delta R_x\)）。接入 \(R_L\) 后，实际测得的电压为
    {: .zh }

    \[
    U_S^{(\text{mes})}
    =E_{\mathrm{Th}}\,\frac{R_L}{R_{\mathrm{Th}}+R_L}.
    \]

    La résistance \(R_L\) forme un diviseur avec \(R_{\mathrm{Th}}\) : la mesure est d'autant plus fidèle que \(R_L\gg R_{\mathrm{Th}}\). L'erreur relative vaut

    电阻 \(R_L\) 与 \(R_{\mathrm{Th}}\) 构成分压：\(R_L\gg R_{\mathrm{Th}}\) 时测量越准确。相对误差为
    {: .zh }

    \[
    \varepsilon=\frac{U_S^{(\text{mes})}-E_{\mathrm{Th}}}{E_{\mathrm{Th}}}
    =-\frac{R_{\mathrm{Th}}}{R_{\mathrm{Th}}+R_L}
    =-\frac{R_0}{R_0+R_L}.
    \]

    Le signe « moins » traduit une sous-estimation de la tension : le voltmètre « tire » du courant et fait chuter la tension à ses bornes.

    负号表示电压被低估：电压表会汲取电流，使其两端电压下降。
    {: .zh }

    <strong>8.</strong> On veut \(|\varepsilon|<1\)&nbsp;% :

    <strong>8.</strong> 要求 \(|\varepsilon|<1\)&nbsp;%：
    {: .zh }

    \[
    \frac{R_0}{R_0+R_L}<10^{-2}
    \quad\Longleftrightarrow\quad
    R_0+R_L>100\,R_0
    \quad\Longleftrightarrow\quad
    R_L>99\,R_0.
    \]

    Numériquement, avec \(R_0=100~\Omega\) :

    代入 \(R_0=100~\Omega\)：
    {: .zh }

    \[
    \boxed{\;R_L>9{,}9~\mathrm{k}\Omega\;}
    \]

    Il faut donc un voltmètre de résistance interne très grande devant \(100~\Omega\) (par exemple \(\geqslant10\)&nbsp;k\(\Omega\), et en pratique les multimètres usuels ont \(10\)&nbsp;M\(\Omega\), ce qui rend l'erreur négligeable).

    因此电压表的内阻应远大于 \(100~\Omega\)（例如不小于 \(10\)&nbsp;k\(\Omega\)；常用数字万用表的内阻约为 \(10\)&nbsp;M\(\Omega\)，误差可忽略）。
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
