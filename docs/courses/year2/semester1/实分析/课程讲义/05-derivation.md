---
title: 第 5 章 求导
comments: true
---

# 第 5 章　求导

<div class="lecture-hero">
<p class="lecture-hero__fr">Chapitre n°5 — Dérivation</p>
<p class="lecture-hero__meta">中法对照讲义 · 由 LaTeX 源文件渲染</p>
</div>

!!! info "阅读说明"

    每段先列法语原文；其下缩进、带深蓝竖条的小字号段落为中文翻译。<strong>加粗</strong>为关键词，括号内为中文释义。

## Objectifs <span class="heading-zh">学习目标</span>

1. Étudier la dérivabilité de fonctions.

    研究函数的可导性。
    {: .zh }

1. Calculer des fonctions dérivées.

    计算导函数。
    {: .zh }

1. Utiliser la dérivation.

    运用求导。
    {: .zh }

## Notations <span class="heading-zh">记号</span>

Dans ce chapitre, on considère des fonctions réelles d'une variable réelle, c'est-à-dire des fonctions \(f\) définies sur une partie \(\mathscr{D} \subset \mathbb{R}\) qui à tout nombre réel \(x \in \mathscr{D}\) associent son image \(f(x) \in \mathbb{R}\). On note \(f : \mathscr{D} \to \mathbb{R}, x \mapsto f(x)\).

本章考虑实变量的实值函数（fonctions réelles d'une variable réelle），即定义在某个子集 \(\mathscr{D} \subset \mathbb{R}\) 上的函数 \(f\)：它把每个实数 \(x \in \mathscr{D}\) 对应到其<strong>像</strong>（image）\(f(x) \in \mathbb{R}\)。记作 \(f : \mathscr{D} \to \mathbb{R},\ x \mapsto f(x)\)。
{: .zh }

## 1　Dérivabilité en un point <span class="heading-zh">在某点可导</span>

!!! success "Définition 1.1 : nombre dérivé<br><span class='zh-title'>定义 1.1：导数（nombre dérivé）</span>"

    Soient \(f : \mathscr{D} \to \mathbb{R}\) et \(a \in \mathscr{D}\). Le <strong>taux d'accroissement</strong> de \(f\) en \(a\) est la fonction définie sur \(\mathscr{D}\setminus\{a\}\) par :

    设 \(f : \mathscr{D} \to \mathbb{R}\) 且 \(a \in \mathscr{D}\)。\(f\) 在 \(a\) 处的<strong>差商</strong>（taux d'accroissement）是定义在 \(\mathscr{D}\setminus\{a\}\) 上的函数：
    {: .zh }

    \[
    x \mapsto \frac{f(x)-f(a)}{x-a}.
    \]

    On dit que \(f\) est <strong>dérivable</strong> en \(a\) lorsque le taux d'accroissement de \(f\) en \(a\) admet une limite finie en \(a\). Cette limite est alors notée \(f'(a)\) et est appelée la <strong>dérivée</strong> de \(f\) en \(a\).

    若 \(f\) 在 \(a\) 处的差商在 \(a\) 处有<strong>有限极限</strong>，则称 \(f\) 在 \(a\) 处<strong>可导</strong>（dérivable）。该极限记为 \(f'(a)\)，称为 \(f\) 在 \(a\) 处的<strong>导数</strong>（dérivée），也称<strong>导数值</strong>（nombre dérivé）。
    {: .zh }

    \[
    f'(a)=\lim_{x\to a}\frac{f(x)-f(a)}{x-a}
    =\lim_{h\to0}\frac{f(a+h)-f(a)}{h}.
    \]

Autrement dit, \(f\) est dérivable en \(a\) si et seulement si le taux d'accroissement en \(a\) se prolonge par continuité en \(a\).

换言之，\(f\) 在 \(a\) 处可导，当且仅当 \(a\) 处的差商可以<strong>连续延拓</strong>（se prolonger par continuité）到 \(a\)。
{: .zh }

!!! info "Exemple 1.2<br><span class='zh-title'>例 1.2</span>"

    - Soit \(a \in \mathbb{R}\). On a :

        设 \(a \in \mathbb{R}\)。有：
        {: .zh }

        \[
        \lim_{x\to a}\frac{x^2-a^2}{x-a}=\lim_{x\to a}x+a=2a.
        \]

        Ainsi, la fonction \(f : x \mapsto x^2\) est dérivable en tout \(a \in \mathbb{R}\) et \(f'(a)=2a\).

        于是函数 \(f : x \mapsto x^2\) 在任意 \(a \in \mathbb{R}\) 处可导，且 \(f'(a)=2a\)。
        {: .zh }

    - De même, on peut montrer que la fonction \(f : x \mapsto |x|\) est dérivable en tout \(a \in \mathbb{R}^*\) et que \(f'(a)=1\) si \(a>0\) et \(f'(a)=-1\) si \(a<0\). Par contre, \(f\) n'est pas dérivable en \(0\) car :

        同样可证函数 \(f : x \mapsto |x|\) 在任意 \(a \in \mathbb{R}^*\) 处可导，且当 \(a>0\) 时 \(f'(a)=1\)、当 \(a<0\) 时 \(f'(a)=-1\)。但 \(f\) 在 \(0\) 处不可导，因为：
        {: .zh }

        \[
        \lim_{x\to0^+}\frac{|x|-|0|}{x-0}
        =\lim_{x\to0^+}\frac{x}{x}=1
        \neq-1=\lim_{x\to0^-}\frac{-x}{x}
        =\lim_{x\to0^-}\frac{|x|-|0|}{x-0}.
        \]

!!! warning "Remarque<br><span class='zh-title'>注（Remarque）</span>"

    - Si \(f\) est définie au voisinage à gauche et à droite de \(a\), alors :

        若 \(f\) 在 \(a\) 的左右两侧邻域（voisinage à gauche et à droite）内都有定义，则：
        {: .zh }

        \[
        f \text{ est dérivable en } a \iff
        \left(
        \begin{array}{l}
        \lim\limits_{x\to a^-}\dfrac{f(x)-f(a)}{x-a}\ \text{et}\
        \lim\limits_{x\to a^+}\dfrac{f(x)-f(a)}{x-a}\\[2pt]
        \text{existent, sont finies et sont égales}
        \end{array}
        \right).
        \]

    - Si \(f\) est définie au voisinage à gauche de \(a\) mais pas au voisinage à droite de \(a\) :

        若 \(f\) 只在 \(a\) 的左侧邻域有定义、右侧邻域没有定义：
        {: .zh }

        \[
        f \text{ est dérivable en } a \iff
        \lim_{x\to a^-}\frac{f(x)-f(a)}{x-a}\ \text{existe et est finie}.
        \]

    - Si \(f\) est définie au voisinage à droite de \(a\) mais pas au voisinage à gauche de \(a\) :

        若 \(f\) 只在 \(a\) 的右侧邻域有定义、左侧邻域没有定义：
        {: .zh }

        \[
        f \text{ est dérivable en } a \iff
        \lim_{x\to a^+}\frac{f(x)-f(a)}{x-a}\ \text{existe et est finie}.
        \]

!!! info "Exemple 1.3<br><span class='zh-title'>例 1.3</span>"

    - La fonction \(f : x \mapsto \sqrt{x}\) est définie sur \(\mathbb{R}_+\) et :

        函数 \(f : x \mapsto \sqrt{x}\) 定义在 \(\mathbb{R}_+\) 上，且：
        {: .zh }

        \[
        \lim_{x\to0^+}\frac{\sqrt{x}-\sqrt{0}}{x-0}
        =\lim_{x\to0^+}\frac{1}{\sqrt{x}}=+\infty.
        \]

        Donc \(f\) n'est pas dérivable en \(0\).

        因此 \(f\) 在 \(0\) 处不可导。
        {: .zh }

    - La fonction \(f : x \mapsto \sqrt{x^3}\) est définie sur \(\mathbb{R}_+\) et :

        函数 \(f : x \mapsto \sqrt{x^3}\) 定义在 \(\mathbb{R}_+\) 上，且：
        {: .zh }

        \[
        \lim_{x\to0^+}\frac{\sqrt{x^3}-\sqrt{0^3}}{x-0}
        =\lim_{x\to0^+}\sqrt{x}=0.
        \]

        Donc \(f\) est dérivable en \(0\).

        因此 \(f\) 在 \(0\) 处可导。
        {: .zh }

    - Étudier la dérivabilité en \(0\) et en \(1\) de la fonction :

        研究下列函数在 \(0\) 与 \(1\) 处的可导性：
        {: .zh }

        \[
        f : x \mapsto
        \begin{cases}
        \sin(x) & \text{si } x<0\\[2pt]
        x^2-x & \text{si } x\in[0,1]\\[2pt]
        \ln(x) & \text{si } x>1
        \end{cases}
        \]

!!! warning "Vocabulaire clé<br><span class='zh-title'>第 1 节核心术语</span>"

    - <strong>taux d'accroissement</strong>：差商（增量比）
    - <strong>être dérivable en \(a\)</strong>：在 \(a\) 处可导
    - <strong>dérivée en un point</strong>：某点处的导数
    - <strong>nombre dérivé</strong>：导数值
    - <strong>limite finie</strong>：有限极限
    - <strong>se prolonger par continuité</strong>：连续延拓
    - <strong>voisinage à gauche / à droite</strong>：左邻域 / 右邻域
    - <strong>fonction valeur absolue</strong>：绝对值函数
    - <strong>racine \(k\)-ième</strong>：\(k\) 次根式
    - <strong>fonction affine par morceaux</strong>：分段函数
    - <strong>en déduire</strong>：由此推出
    - <strong>par contre</strong>：相反地

## 2　Tangente <span class="heading-zh">切线</span>

!!! danger "Propriété 2.1 : développement limité à l'ordre 1<br><span class='zh-title'>性质 2.1：一阶局部展开（développement limité à l'ordre 1）</span>"

    Si \(f : \mathscr{D} \to \mathbb{R}\) est dérivable en \(a \in \mathscr{D}\) alors :

    若 \(f : \mathscr{D} \to \mathbb{R}\) 在 \(a \in \mathscr{D}\) 处可导，则：
    {: .zh }

    \[
    f(x)=f(a)+f'(a)(x-a)+\underset{x\to a}{o}(x-a).
    \]

    On dit que \(f\) admet un <strong>développement limité à l'ordre 1 en \(a\)</strong>.

    称 \(f\) 在 \(a\) 处有<strong>一阶局部展开</strong>（développement limité à l'ordre 1）。
    {: .zh }

!!! demo ""

    <strong>Démonstration.</strong> On a :

    <strong>证明.</strong> 有：
    {: .zh }

    \[
    \lim_{x\to a}\frac{f(x)-[f(a)+f'(a)(x-a)]}{x-a}
    =\lim_{x\to a}\frac{f(x)-f(a)}{x-a}-f'(a)
    =f'(a)-f'(a)=0.
    \]

    <p class="cqfd">∎</p>

On rappelle que le sous-ensemble \(\{(x,f(x))\mid x\in\mathscr{D}\}\) du plan euclidien \(\mathbb{R}^2\), c'est-à-dire la courbe d'équation \(y=f(x)\), est appelée la <strong>courbe représentative</strong> de la fonction \(f : \mathscr{D} \to \mathbb{R}\).

回忆：欧氏平面 \(\mathbb{R}^2\) 中的子集 \(\{(x,f(x))\mid x\in\mathscr{D}\}\)，即方程 \(y=f(x)\) 所表示的曲线，称为函数 \(f : \mathscr{D} \to \mathbb{R}\) 的<strong>图像</strong>（courbe représentative）。
{: .zh }

!!! success "Définition 2.2 : tangente<br><span class='zh-title'>定义 2.2：切线（tangente）</span>"

    Soit \(f : \mathscr{D} \to \mathbb{R}\) une fonction dérivable en \(a \in \mathscr{D}\). La droite d'équation :

    设 \(f : \mathscr{D} \to \mathbb{R}\) 在 \(a \in \mathscr{D}\) 处可导。方程如下的直线：
    {: .zh }

    \[
    y=f(a)+f'(a)(x-a)
    \]

    est appelée la <strong>tangente</strong> à la courbe représentative de \(f\) en \(a\). Graphiquement, dans le plan euclidien \(\mathbb{R}^2\), on reconnaît la droite passant par le point de coordonnées \((a,f(a))\) et de <strong>coefficient directeur</strong> (ou de <strong>pente</strong>) égal à \(f'(a)\).

    称为 \(f\) 的图像在 \(a\) 处的<strong>切线</strong>（tangente）。在欧氏平面 \(\mathbb{R}^2\) 中，几何上它正是过点 \((a,f(a))\)、且<strong>斜率</strong>（coefficient directeur，或称 pente）等于 \(f'(a)\) 的直线。
    {: .zh }

!!! warning "Important<br><span class='zh-title'>要点（Important）</span>"

    Si \(f : \mathscr{D} \to \mathbb{R}\) est dérivable en \(a\), son développement limité à l'ordre 1 en \(a\) montre que \(x \mapsto f(a)+f'(a)(x-a)\) est la fonction affine (c'est-à-dire polynomiale de degré inférieur ou égal à \(1\)) la plus proche de \(f\) au voisinage de \(a\). Graphiquement, la tangente d'équation \(y=f(a)+f'(a)(x-a)\) est donc la droite la plus proche de la courbe représentative de \(f\) au voisinage du point \((a,f(a))\).

    若 \(f : \mathscr{D} \to \mathbb{R}\) 在 \(a\) 处可导，则它在 \(a\) 处的一阶局部展开表明：\(x \mapsto f(a)+f'(a)(x-a)\) 是在 \(a\) 附近最接近 \(f\) 的<strong>仿射函数</strong>（fonction affine，即次数不超过 \(1\) 的多项式）。几何上，方程 \(y=f(a)+f'(a)(x-a)\) 的切线就是在点 \((a,f(a))\) 附近最接近 \(f\) 的图像的直线。
    {: .zh }

!!! success "Définition 2.3 : tangente verticale<br><span class='zh-title'>定义 2.3：垂直切线（tangente verticale）</span>"

    Soient \(f : \mathscr{D} \to \mathbb{R}\) et \(a \in \mathscr{D}\). On dit que \(f\) admet une <strong>tangente verticale</strong> en \(a\) lorsque le taux d'accroissement de \(f\) en \(a\) admet une limite infinie en \(a\).

    设 \(f : \mathscr{D} \to \mathbb{R}\)，\(a \in \mathscr{D}\)。若 \(f\) 在 \(a\) 处的差商在 \(a\) 处有无限极限，则称 \(f\) 在 \(a\) 处有<strong>垂直切线</strong>（tangente verticale）。
    {: .zh }

    \[
    \lim_{x\to a}\frac{f(x)-f(a)}{x-a}=\pm\infty.
    \]

    Dans ce cas, la tangente à la courbe représentative de \(f\) en \(a\) est la droite verticale d'équation \(x=a\).

    此时，\(f\) 的图像在 \(a\) 处的切线是方程为 \(x=a\) 的竖直线。
    {: .zh }

!!! info "Exemple 2.4<br><span class='zh-title'>例 2.4</span>"

    La fonction \(f : x \mapsto \sqrt{x}\) admet une tangente verticale en \(0\).

    函数 \(f : x \mapsto \sqrt{x}\) 在 \(0\) 处有垂直切线。
    {: .zh }

!!! warning "Vocabulaire clé<br><span class='zh-title'>第 2 节核心术语</span>"

    - <strong>développement limité à l'ordre 1</strong>：一阶局部展开
    - <strong>tangente</strong>：切线
    - <strong>courbe représentative</strong>：函数图像
    - <strong>coefficient directeur</strong>：斜率（方向系数）
    - <strong>pente</strong>：斜率
    - <strong>fonction affine</strong>：仿射函数
    - <strong>tangente verticale</strong>：垂直切线
    - <strong>droite d'équation \(x=a\)</strong>：方程为 \(x=a\) 的直线

## 3　Propriétés des fonctions dérivables <span class="heading-zh">可导函数的性质</span>

!!! danger "Théorème 3.1<br><span class='zh-title'>定理 3.1</span>"

    Soient \(f : \mathscr{D} \to \mathbb{R}\) et \(a \in \mathscr{D}\). Alors :

    设 \(f : \mathscr{D} \to \mathbb{R}\)，\(a \in \mathscr{D}\)。则：
    {: .zh }

    \[
    f \text{ est dérivable en } a \implies f \text{ est continue en } a.
    \]

!!! demo ""

    <strong>Démonstration.</strong> On a :

    <strong>证明.</strong> 有：
    {: .zh }

    \[
    \lim_{x\to a}f(x)-f(a)
    =\lim_{x\to a}\underbrace{\frac{f(x)-f(a)}{x-a}}_{\to f'(a)}
    \underbrace{(x-a)}_{\to0}=0.
    \]

    <p class="cqfd">∎</p>

!!! success "Définition 3.2 : fonction dérivée<br><span class='zh-title'>定义 3.2：导函数（fonction dérivée）</span>"

    Soient \(f : \mathscr{D} \to \mathbb{R}\) et \(A \subset \mathscr{D}\). On dit que \(f\) est <strong>dérivable sur \(A\)</strong> lorsque, pour tout \(a \in A\), \(f\) est dérivable en \(a\). Dans ce cas, on définit la <strong>fonction dérivée</strong> de \(f\) sur \(A\) par :

    设 \(f : \mathscr{D} \to \mathbb{R}\)，\(A \subset \mathscr{D}\)。若对任意 \(a \in A\)，\(f\) 都在 \(a\) 处可导，则称 \(f\) 在 \(A\) 上<strong>可导</strong>（dérivable sur \(A\)）。此时定义 \(f\) 在 \(A\) 上的<strong>导函数</strong>（fonction dérivée）为：
    {: .zh }

    \[
    f' : A \to \mathbb{R},\ x \mapsto f'(x)=\frac{\mathrm{d}f(x)}{\mathrm{d}x}.
    \]

!!! danger "Propriété 3.3 : dérivées des fonctions usuelles<br><span class='zh-title'>性质 3.3：常用函数的导数（dérivées des fonctions usuelles）</span>"

    Toutes les fonctions usuelles sont dérivables sur leur ensemble de définition, sauf :

    所有常用函数都在其定义域上可导，除了：
    {: .zh }

    - la fonction partie entière \(x \mapsto \lfloor x\rfloor\) qui n'est pas continue en \(n \in \mathbb{Z}\),

        取整函数（partie entière）\(x \mapsto \lfloor x\rfloor\)，它在 \(n \in \mathbb{Z}\) 处不连续；
        {: .zh }

    - la fonction valeur absolue \(x \mapsto |x|\) qui n'est pas dérivable en \(0\),

        绝对值函数 \(x \mapsto |x|\)，它在 \(0\) 处不可导；
        {: .zh }

    - la fonction racine carrée \(x \mapsto \sqrt{x}\) qui admet une tangente verticale en \(0\),

        平方根函数 \(x \mapsto \sqrt{x}\)，它在 \(0\) 处有垂直切线；
        {: .zh }

    - et plus généralement, la fonction racine \(k\)-ième \(x \mapsto \sqrt[k]{x}\) pour tout entier \(k \geqslant 2\).

        更一般地，\(k\) 次根式 \(x \mapsto \sqrt[k]{x}\)（\(k \geqslant 2\) 为任意整数）。
        {: .zh }

    De plus :

    此外：
    {: .zh }

    - pour toute constante \(a \in \mathbb{R}\), \(\dfrac{\mathrm{d}a}{\mathrm{d}x}=0\),

        对任意常数 \(a \in \mathbb{R}\)，\(\dfrac{\mathrm{d}a}{\mathrm{d}x}=0\)；
        {: .zh }

    - pour toute puissance \(\alpha \in \mathbb{R}^*\), \(\dfrac{\mathrm{d}x^\alpha}{\mathrm{d}x}=\alpha x^{\alpha-1}\), en particulier \(\dfrac{\mathrm{d}\,1/x}{\mathrm{d}x}=-1/x^2\),

        对任意幂 \(\alpha \in \mathbb{R}^*\)，\(\dfrac{\mathrm{d}x^\alpha}{\mathrm{d}x}=\alpha x^{\alpha-1}\)，特别地 \(\dfrac{\mathrm{d}\,1/x}{\mathrm{d}x}=-1/x^2\)；
        {: .zh }

    - \(\dfrac{\mathrm{d}\ln(x)}{\mathrm{d}x}=\dfrac1x\) et \(\dfrac{\mathrm{d}e^x}{\mathrm{d}x}=e^x\),

        \(\dfrac{\mathrm{d}\ln(x)}{\mathrm{d}x}=\dfrac1x\)，\(\dfrac{\mathrm{d}e^x}{\mathrm{d}x}=e^x\)；
        {: .zh }

    - \(\dfrac{\mathrm{d}\cos(x)}{\mathrm{d}x}=-\sin(x)\) et \(\dfrac{\mathrm{d}\sin(x)}{\mathrm{d}x}=\cos(x)\),

        \(\dfrac{\mathrm{d}\cos(x)}{\mathrm{d}x}=-\sin(x)\)，\(\dfrac{\mathrm{d}\sin(x)}{\mathrm{d}x}=\cos(x)\)；
        {: .zh }

    - \(\dfrac{\mathrm{d}\tan(x)}{\mathrm{d}x}=\dfrac{1}{\cos^2(x)}=1+\tan^2(x)\) et \(\dfrac{\mathrm{d}\arctan(x)}{\mathrm{d}x}=\dfrac{1}{1+x^2}\).

        \(\dfrac{\mathrm{d}\tan(x)}{\mathrm{d}x}=\dfrac{1}{\cos^2(x)}=1+\tan^2(x)\)，\(\dfrac{\mathrm{d}\arctan(x)}{\mathrm{d}x}=\dfrac{1}{1+x^2}\)。
        {: .zh }

!!! danger "Propriété 3.4 : opérations avec les dérivées<br><span class='zh-title'>性质 3.4：导数的运算（opérations avec les dérivées）</span>"

    Les sommes, produits, quotients et composées de fonctions dérivables sont dérivables.

    可导函数的和、积、商与复合函数都可导。
    {: .zh }

    - Si \(f\) et \(g\) sont dérivables sur \(A\), alors, pour tout \(\lambda \in \mathbb{R}\), \(f+\lambda g\) est dérivable sur \(A\) et :

        若 \(f\) 与 \(g\) 在 \(A\) 上可导，则对任意 \(\lambda \in \mathbb{R}\)，\(f+\lambda g\) 在 \(A\) 上可导，且：
        {: .zh }

        \[
        (f+\lambda g)'=f'+\lambda g'.
        \]

    - Si \(f\) et \(g\) sont dérivables sur \(A\), alors \(fg\) est dérivable sur \(A\) et :

        若 \(f\) 与 \(g\) 在 \(A\) 上可导，则 \(fg\) 在 \(A\) 上可导，且：
        {: .zh }

        \[
        (fg)'=f'g+fg'.
        \]

    - Si \(f\) et \(g\) sont dérivables sur \(A\) et si \(g\) ne s'annule pas sur \(A\), alors \(\dfrac fg\) est dérivable sur \(A\) et :

        若 \(f\) 与 \(g\) 在 \(A\) 上可导，且 \(g\) 在 \(A\) 上不为零，则 \(\dfrac fg\) 在 \(A\) 上可导，且：
        {: .zh }

        \[
        \left(\frac fg\right)'=\frac{f'g-fg'}{g^2}.
        \]

    - Si \(f\) est dérivable sur \(A\), \(f(A) \subset B\) et \(g\) est dérivable sur \(B\), alors \(g \circ f\) est dérivable sur \(A\) et :

        若 \(f\) 在 \(A\) 上可导，\(f(A) \subset B\)，且 \(g\) 在 \(B\) 上可导，则 \(g \circ f\) 在 \(A\) 上可导，且：
        {: .zh }

        \[
        (g \circ f)'=f' \times (g' \circ f).
        \]

!!! danger "Propriété 3.5 : dérivée d'une bijection réciproque<br><span class='zh-title'>性质 3.5：逆双射的导数（dérivée d'une bijection réciproque）</span>"

    Soit \(: I \to \mathbb{R}\) une fonction dérivable et strictement monotone sur un intervalle \(I \subset \mathbb{R}\). Alors \(J=f(I)\) est un intervalle et l'application \(f : I \to J\) est bijective (et sa bijection réciproque \(f^{-1} : J \to I\) est continue et strictement monotone sur \(J\)). De plus, pour tout \(b=f(a) \in J\), on a :

    设 \(: I \to \mathbb{R}\)（原文此处漏写函数名，应为 \(f : I \to \mathbb{R}\)）是在区间 \(I \subset \mathbb{R}\) 上可导且严格单调的函数。则 \(J=f(I)\) 是区间，映射 \(f : I \to J\) 是双射（其逆双射 \(f^{-1} : J \to I\) 在 \(J\) 上连续且严格单调）。此外，对任意 \(b=f(a) \in J\)，有：
    {: .zh }

    - si \(f'(a)=0\), alors \(f^{-1}\) admet une tangente verticale en \(b\),

        若 \(f'(a)=0\)，则 \(f^{-1}\) 在 \(b\) 处有垂直切线；
        {: .zh }

    - si \(f'(a)\neq0\), alors \(f^{-1}\) est dérivable en \(b\) et :

        若 \(f'(a)\neq0\)，则 \(f^{-1}\) 在 \(b\) 处可导，且：
        {: .zh }

        \[
        (f^{-1})'(b)=\frac{1}{f'(a)}=\frac{1}{f'(f^{-1}(b))}.
        \]

!!! demo ""

    <strong>Démonstration.</strong> D'après le théorème de la bijection et car la courbe représentative de \(f^{-1}\) est la symétrie de la courbe représentative de \(f\) par rapport à la droite d'équation \(y=x\).

    <strong>证明.</strong> 由双射定理，且因 \(f^{-1}\) 的图像是 \(f\) 的图像关于直线 \(y=x\) 的对称图形。
    {: .zh }

    <p class="cqfd">∎</p>

!!! info "Exemple 3.6<br><span class='zh-title'>例 3.6</span>"

    Étudier la dérivabilité de la fonction arccos.

    研究反余弦函数（arccos）的可导性。
    {: .zh }

!!! success "Définition 3.7 : extremum local<br><span class='zh-title'>定义 3.7：局部极值（extremum local）</span>"

    Soient \(f : \mathscr{D} \to \mathbb{R}\) et \(a \in \mathscr{D}\).

    设 \(f : \mathscr{D} \to \mathbb{R}\)，\(a \in \mathscr{D}\)。
    {: .zh }

    - On dit que \(f\) admet un <strong>maximum local</strong> en \(a\) lorsque la restriction de \(f\) sur un voisinage de \(a\) admet un maximum en \(a\) :

        若 \(f\) 在 \(a\) 的某个邻域上的限制在 \(a\) 处取得最大值，则称 \(f\) 在 \(a\) 处有<strong>局部极大值</strong>（maximum local）：
        {: .zh }

        \[
        \exists\varepsilon>0,\ \forall x\in\mathscr{D},\ |x-a|<\varepsilon
        \implies f(x)\leqslant f(a).
        \]

    - On dit que \(f\) admet un <strong>minimum local</strong> en \(a\) lorsque la restriction de \(f\) sur un voisinage de \(a\) admet un minimum en \(a\) :

        若 \(f\) 在 \(a\) 的某个邻域上的限制在 \(a\) 处取得最小值，则称 \(f\) 在 \(a\) 处有<strong>局部极小值</strong>（minimum local）：
        {: .zh }

        \[
        \exists\varepsilon>0,\ \forall x\in\mathscr{D},\ |x-a|<\varepsilon
        \implies f(x)\geqslant f(a).
        \]

    - On dit que \(f\) admet un <strong>extremum local</strong> en \(a\) lorsque \(f\) admet un maximum local ou un minimum local en \(a\).

        若 \(f\) 在 \(a\) 处有局部极大值或局部极小值，则称 \(f\) 在 \(a\) 处有<strong>局部极值</strong>（extremum local）。
        {: .zh }

!!! danger "Propriété 3.8 : caractérisation des extrema locaux intérieurs<br><span class='zh-title'>性质 3.8：内部局部极值的刻画（caractérisation des extrema locaux intérieurs）</span>"

    Soient \(f : \mathscr{D} \to \mathbb{R}\) et \(a \in \mathscr{D}\). Si

    设 \(f : \mathscr{D} \to \mathbb{R}\)，\(a \in \mathscr{D}\)。若
    {: .zh }

    - \(f\) est définie au voisinage à gauche et à droite de \(a\),

        \(f\) 在 \(a\) 的左右两侧邻域都有定义；
        {: .zh }

    - \(f\) est dérivable en \(a\),

        \(f\) 在 \(a\) 处可导；
        {: .zh }

    - et \(f\) admet un extremum local en \(a\),

        且 \(f\) 在 \(a\) 处有局部极值，
        {: .zh }

    alors \(f'(a)=0\).

    则 \(f'(a)=0\)。
    {: .zh }

!!! demo ""

    <strong>Démonstration.</strong> Par exemple, dans le cas où \(f\) admet un maximum local en \(a\) :

    <strong>证明.</strong> 例如，在 \(f\) 于 \(a\) 处有局部极大值的情形：
    {: .zh }

    \[
    \begin{align*}
    f'(a)&=\lim_{x\to a^+}
    \underbrace{\frac{\overbrace{f(x)-f(a)}^{\leqslant0}}{x-a}}_{>0}
    \leqslant0
    &&\text{car } x>a \text{ quand } x\to a^+ \text{ et } f(x)\leqslant f(a)\\[2pt]
    &=\lim_{x\to a^-}
    \underbrace{\frac{\overbrace{f(x)-f(a)}^{\leqslant0}}{x-a}}_{<0}
    \geqslant0
    &&\text{car } x<a \text{ quand } x\to a^- \text{ et } f(x)\leqslant f(a).
    \end{align*}
    \]

    Par conséquent, \(f'(a)=0\). De même dans le cas où \(f\) admet un minimum local en \(a\).

    因此 \(f'(a)=0\)。\(f\) 在 \(a\) 处有局部极小值的情形同理。
    {: .zh }

    <p class="cqfd">∎</p>

!!! warning "Attention<br><span class='zh-title'>注意（Attention）</span>"

    D'après la démonstration, il est nécessaire que \(f\) soit définie au voisinage à gauche et à droite de \(a\) pour appliquer cette propriété. Par exemple, la fonction \(f : [0,1] \to \mathbb{R},\ x \mapsto x\) admet un minimum en \(0\) et un maximum en \(1\), mais \(f'(0)=f'(1)=1\neq0\).

    由上述证明可见，应用此性质时必须要求 \(f\) 在 \(a\) 的左右两侧邻域都有定义。例如函数 \(f : [0,1] \to \mathbb{R},\ x \mapsto x\) 在 \(0\) 处取得最小值、在 \(1\) 处取得最大值，但 \(f'(0)=f'(1)=1\neq0\)。
    {: .zh }

!!! warning "Vocabulaire clé<br><span class='zh-title'>第 3 节核心术语</span>"

    - <strong>fonction dérivée</strong>：导函数
    - <strong>dérivées des fonctions usuelles</strong>：常用函数的导数
    - <strong>opérations avec les dérivées</strong>：导数的运算
    - <strong>composée \(g\circ f\)</strong>：复合函数
    - <strong>quotient</strong>：商
    - <strong>bijection réciproque</strong>：逆双射（反函数）
    - <strong>extremum local</strong>：局部极值
    - <strong>maximum / minimum local</strong>：局部极大 / 极小值
    - <strong>extrema locaux intérieurs</strong>：内部局部极值
    - <strong>s'annuler</strong>：为零（取零值）
    - <strong>strictement monotone</strong>：严格单调
    - <strong>en particulier</strong>：特别地

## 4　Dérivabilité sur un intervalle <span class="heading-zh">区间上的可导性</span>

!!! danger "Théorème 4.1 : théorème des accroissements finis<br><span class='zh-title'>定理 4.1：有限增量定理（théorème des accroissements finis）</span>"

    Soit \(f : [a,b] \to \mathbb{R}\) où \(a<b\) sont deux nombres réels. Si \(f\) est <u>continue sur \([a,b]\)</u> et <u>dérivable sur \(]a,b[\)</u>, alors le taux d'accroissement de \(f\) entre \(a\) et \(b\) et atteint au moins une fois par la dérivée de \(f\) sur \(]a,b[\) :

    设 \(f : [a,b] \to \mathbb{R}\)，其中 \(a<b\) 为两个实数。若 \(f\) 在 \([a,b]\) 上连续、在 \(]a,b[\) 上可导，则 \(f\) 在 \(a\) 与 \(b\) 之间的差商至少被 \(f\) 在 \(]a,b[\) 上的导数取到一次：
    {: .zh }

    \[
    \exists c\in\,]a,b[,\quad \frac{f(b)-f(a)}{b-a}=f'(c).
    \]

!!! demo ""

    On commence par démontrer un cas plus simple.

    先证明一个更简单的情形。
    {: .zh }

!!! danger "Lemme 4.2 : lemme de Rolle<br><span class='zh-title'>引理 4.2：罗尔引理（lemme de Rolle）</span>"

    Si \(f\) est <u>continue sur \([a,b]\)</u>, <u>dérivable sur \(]a,b[\)</u>, et \(f(a)=f(b)\), alors :

    若 \(f\) 在 \([a,b]\) 上连续、在 \(]a,b[\) 上可导，且 \(f(a)=f(b)\)，则：
    {: .zh }

    \[
    \exists c\in\,]a,b[,\quad f'(c)=0.
    \]

!!! demo ""

    <strong>Démonstration.</strong> Puisque \(f\) est continue sur \([a,b]\), on sait d'après le théorème des bornes atteintes que \(f\) est bornée et atteint ses bornes sur \([a,b]\) :

    <strong>证明.</strong> 因 \(f\) 在 \([a,b]\) 上连续，由最值定理（théorème des bornes atteintes）知 \(f\) 在 \([a,b]\) 上有界并取到其上下确界：
    {: .zh }

    \[
    \exists(x_{\min},x_{\max})\in[a,b]^2,\ \forall x\in[a,b],\
    f(x_{\min})\leqslant f(x)\leqslant f(x_{\max}).
    \]

    <strong>1<sup>er</sup> cas :</strong> \(f(x_{\min})=f(x_{\max})=f(a)=f(b)\), alors \(f\) est constante sur \([a,b]\), donc \(f'(c)=0\) pour tout \(c\in\,]a,b[\).

    <strong>第 1 种情形：</strong>\(f(x_{\min})=f(x_{\max})=f(a)=f(b)\)，则 \(f\) 在 \([a,b]\) 上为常数，故对任意 \(c\in\,]a,b[\) 有 \(f'(c)=0\)。
    {: .zh }

    <strong>2<sup>e</sup> cas :</strong> \(f(x_{\min})<f(x_{\max})=f(a)=f(b)\), alors \(c=x_{\min}\in\,]a,b[\), en particulier \(f\) est définie au voisinage à gauche et à droite de \(c=x_{\min}\), donc \(f'(c)=f'(x_{\min})=0\) d'après la caractérisation des extrema locaux intérieurs.

    <strong>第 2 种情形：</strong>\(f(x_{\min})<f(x_{\max})=f(a)=f(b)\)，则 \(c=x_{\min}\in\,]a,b[\)；特别地 \(f\) 在 \(c=x_{\min}\) 的左右两侧邻域都有定义，故由内部局部极值的刻画得 \(f'(c)=f'(x_{\min})=0\)。
    {: .zh }

    <strong>3<sup>e</sup> cas :</strong> \(f(a)=f(b)=f(x_{\min})<f(x_{\max})\), alors \(c=x_{\max}\in\,]a,b[\), en particulier \(f\) est définie au voisinage à gauche et à droite de \(c=x_{\max}\), donc \(f'(c)=f'(x_{\max})=0\) d'après la caractérisation des extrema locaux intérieurs.

    <strong>第 3 种情形：</strong>\(f(a)=f(b)=f(x_{\min})<f(x_{\max})\)，则 \(c=x_{\max}\in\,]a,b[\)；特别地 \(f\) 在 \(c=x_{\max}\) 的左右两侧邻域都有定义，故由内部局部极值的刻画得 \(f'(c)=f'(x_{\max})=0\)。
    {: .zh }

    <strong>4<sup>e</sup> cas :</strong> \(f(x_{\min})<f(a)=f(b)<f(x_{\max})\), alors on peut poser \(c=x_{\min}\in\,]a,b[\) ou \(c=x_{\max}\in\,]a,b[\), et on a bien \(f'(c)=f'(x_{\min})=f'(x_{\max})=0\).

    <strong>第 4 种情形：</strong>\(f(x_{\min})<f(a)=f(b)<f(x_{\max})\)，则可取 \(c=x_{\min}\in\,]a,b[\) 或 \(c=x_{\max}\in\,]a,b[\)，同样有 \(f'(c)=f'(x_{\min})=f'(x_{\max})=0\)。
    {: .zh }

    <p class="cqfd">∎</p>

!!! demo ""

    On considère maintenant la fonction :

    现在考虑函数：
    {: .zh }

    \[
    g : x \mapsto f(x)-\frac{f(b)-f(a)}{b-a}x.
    \]

    \(g\) est continue sur \([a,b]\) et dérivable sur \(]a,b[\) comme somme de fonctions qui le sont. De plus :

    \(g\) 作为连续、可导函数之和，在 \([a,b]\) 上连续、在 \(]a,b[\) 上可导。此外：
    {: .zh }

    \[
    g(b)-g(a)
    =\left(f(b)-\frac{f(b)-f(a)}{b-a}b\right)
    -\left(f(a)-\frac{f(b)-f(a)}{b-a}a\right)=0.
    \]

    D'après le lemme de Rolle, on en déduit qu'il existe \(c\in\,]a,b[\) tel que \(g'(c)=0\). Or :

    由罗尔引理，存在 \(c\in\,]a,b[\) 使 \(g'(c)=0\)。而：
    {: .zh }

    \[
    g'(c)=f'(c)-\frac{f(b)-f(a)}{b-a}
    \quad\text{donc}\quad
    \frac{f(b)-f(a)}{b-a}=f'(c).
    \]

    <p class="cqfd">∎</p>

!!! warning "Important<br><span class='zh-title'>要点（Important）</span>"

    Le théorème des accroissements finis a de nombreuses conséquences et applications :

    有限增量定理有许多推论与应用：
    {: .zh }

    - La courbe représentative d'une fonction \(f\) <u>continue sur \([a,b]\)</u> et <u>dérivable sur \(]a,b[\)</u> admet au moins une tangente parallèle à la droite passant par \((a,f(a))\) et \((b,f(b))\).

        在 \([a,b]\) 上连续、在 \(]a,b[\) 上可导的函数 \(f\)，其图像至少有一条切线与过 \((a,f(a))\)、\((b,f(b))\) 的直线平行。
        {: .zh }

    - Entre deux racines réelles d'un polynôme \(P \in \mathbb{R}[X]\), il existe une racine réelle de \(P'\).

        多项式 \(P \in \mathbb{R}[X]\) 的任意两个实根之间，都存在 \(P'\) 的一个实根。
        {: .zh }

    - La vitesse instantanée d'un mobile est égale au moins une fois à sa vitesse moyenne au cours de son déplacement.

        运动物体在运动过程中的瞬时速度，至少有一次等于其平均速度。
        {: .zh }

!!! danger "Corollaire 4.3 : inégalité des accroissements finis<br><span class='zh-title'>推论 4.3：有限增量不等式（inégalité des accroissements finis）</span>"

    Soit \(f : [a,b] \to \mathbb{R}\) une fonction <u>continue sur \([a,b]\)</u> et <u>dérivable sur \(]a,b[\)</u> où \(a<b\) sont deux nombres réels.

    设 \(f : [a,b] \to \mathbb{R}\) 是在 \([a,b]\) 上连续、在 \(]a,b[\) 上可导的函数，其中 \(a<b\) 为两个实数。
    {: .zh }

    - S'il existe \((m,M) \in \mathbb{R}^2\) tel que \(m \leqslant f' \leqslant M\) sur \(]a,b[\), alors :

        若存在 \((m,M) \in \mathbb{R}^2\) 使得在 \(]a,b[\) 上有 \(m \leqslant f' \leqslant M\)，则：
        {: .zh }

        \[
        m(b-a)\leqslant f(b)-f(a)\leqslant M(b-a).
        \]

    - S'il existe \(K \in \mathbb{R}\) tel que \(|f'| \leqslant K\) sur \(]a,b[\), alors :

        若存在 \(K \in \mathbb{R}\) 使得在 \(]a,b[\) 上有 \(|f'| \leqslant K\)，则：
        {: .zh }

        \[
        |f(b)-f(a)|\leqslant K|b-a|.
        \]

!!! info "Exemple 4.4<br><span class='zh-title'>例 4.4</span>"

    Montrer que :

    证明：
    {: .zh }

    \[
    \forall 0<a<b,\quad a<\frac{b-a}{\ln(b)-\ln(a)}<b
    \qquad\text{et}\qquad
    \forall(x,y)\in\mathbb{R}^2,\ |\sin(x)-\sin(y)|\leqslant|x-y|.
    \]

!!! danger "Théorème 4.5 : variations d'une fonction dérivable<br><span class='zh-title'>定理 4.5：可导函数的变化（variations d'une fonction dérivable）</span>"

    Soit \(f : I \to \mathbb{R}\) une fonction dérivable sur un <u>intervalle</u> \(I \subset \mathbb{R}\).

    设 \(f : I \to \mathbb{R}\) 是在<strong>区间</strong>（intervalle）\(I \subset \mathbb{R}\) 上可导的函数。
    {: .zh }

    - \(f\) est croissante sur \(I\) si et seulement si \(f' \geqslant 0\) sur \(I\).

        \(f\) 在 \(I\) 上递增，当且仅当在 \(I\) 上 \(f' \geqslant 0\)。
        {: .zh }

    - \(f\) est décroissante sur \(I\) si et seulement si \(f' \leqslant 0\) sur \(I\).

        \(f\) 在 \(I\) 上递减，当且仅当在 \(I\) 上 \(f' \leqslant 0\)。
        {: .zh }

    - \(f\) est constante sur \(I\) si et seulement si \(f'=0\) sur \(I\).

        \(f\) 在 \(I\) 上为常数，当且仅当在 \(I\) 上 \(f'=0\)。
        {: .zh }

!!! demo ""

    <strong>Démonstration.</strong> Par exemple, pour la première équivalence :

    <strong>证明.</strong> 例如对第一个等价命题：
    {: .zh }

    \(\Rightarrow\) On suppose que \(f\) est croissante sur \(I\). On a alors pour tout \(a \in I\) :

    \(\Rightarrow\) 设 \(f\) 在 \(I\) 上递增。则对任意 \(a \in I\)：
    {: .zh }

    \[
    \begin{align*}
    f'(a)&=\lim_{x\to a^+}
    \underbrace{\frac{\overbrace{f(x)-f(a)}^{\geqslant0}}{x-a}}_{>0}
    \geqslant0
    &&\text{si } f \text{ est définie au voisinage à droite de } a\\[2pt]
    &=\lim_{x\to a^-}
    \underbrace{\frac{\overbrace{f(x)-f(a)}^{\leqslant0}}{x-a}}_{<0}
    \geqslant0
    &&\text{si } f \text{ est définie au voisinage à gauche de } a.
    \end{align*}
    \]

    \(\Leftarrow\) On suppose que \(f' \geqslant 0\) sur \(I\). Soit \(a<b\) deux nombres réels qui appartiennent à \(I\). Puisque \(f\) est dérivable sur \(I\), \(f\) est continue sur \([a,b]\) et dérivable sur \(]a,b[\). D'après le théorème des accroissements finis, on en déduit que :

    \(\Leftarrow\) 设 \(f' \geqslant 0\) 在 \(I\) 上成立。设 \(a<b\) 为 \(I\) 中的两个实数。因 \(f\) 在 \(I\) 上可导，故 \(f\) 在 \([a,b]\) 上连续、在 \(]a,b[\) 上可导。由有限增量定理得：
    {: .zh }

    \[
    \exists c\in\,]a,b[,\ \frac{f(b)-f(a)}{b-a}=f'(c)
    \quad\text{donc}\quad
    f(b)-f(a)=\underbrace{f'(c)}_{\geqslant0}\underbrace{(b-a)}_{>0}\geqslant0.
    \]

    On raisonne de même pour les deux autres équivalences.

    其余两个等价命题同理。
    {: .zh }

    <p class="cqfd">∎</p>

!!! warning "Attention<br><span class='zh-title'>注意（Attention）</span>"

    \(I\) doit être un intervalle ! Par exemple, la fonction \(f : x \mapsto 1/x\) est dérivable sur \(\mathbb{R}^*\) et \(\forall x \in \mathbb{R}^*,\ f'(x)=-1/x^2<0\), mais \(f\) n'est pas décroissante sur \(\mathbb{R}^*\) car par exemple \(f(-1)=-1<1=f(1)\). Par contre, \(f\) est strictement décroissante sur l'<u>intervalle</u> \(]0,+\infty[\) et \(f\) est strictement décroissante sur l'<u>intervalle</u> \(]-\infty,0[\).

    \(I\) 必须是<strong>区间</strong>！例如函数 \(f : x \mapsto 1/x\) 在 \(\mathbb{R}^*\) 上可导，且 \(\forall x \in \mathbb{R}^*,\ f'(x)=-1/x^2<0\)，但 \(f\) 在 \(\mathbb{R}^*\) 上并不递减，例如 \(f(-1)=-1<1=f(1)\)。不过，\(f\) 在区间 \(]0,+\infty[\) 上严格递减，在区间 \(]-\infty,0[\) 上也严格递减。
    {: .zh }

!!! danger "Corollaire 4.6<br><span class='zh-title'>推论 4.6</span>"

    Soit \(f : I \to \mathbb{R}\) une fonction dérivable sur un <u>intervalle</u> \(I \subset \mathbb{R}\). Si \(f'\) est de signe constant sur \(I\) et s'annule seulement en un nombre fini de points de \(I\), alors \(f\) est strictement monotone sur \(I\).

    设 \(f : I \to \mathbb{R}\) 是在<strong>区间</strong> \(I \subset \mathbb{R}\) 上可导的函数。若 \(f'\) 在 \(I\) 上符号不变，且只在 \(I\) 中有限个点处为零，则 \(f\) 在 \(I\) 上严格单调。
    {: .zh }

!!! info "Exemple 4.7<br><span class='zh-title'>例 4.7</span>"

    Étudier la fonction \(x \mapsto x+\cos(x)\).

    研究函数 \(x \mapsto x+\cos(x)\)。
    {: .zh }

!!! warning "Vocabulaire clé<br><span class='zh-title'>第 4 节核心术语</span>"

    - <strong>théorème des accroissements finis</strong>：有限增量定理
    - <strong>lemme de Rolle</strong>：罗尔引理
    - <strong>inégalité des accroissements finis</strong>：有限增量不等式
    - <strong>variations d'une fonction</strong>：函数的变化
    - <strong>croissante / décroissante</strong>：递增 / 递减
    - <strong>fonction constante</strong>：常值函数
    - <strong>tangente parallèle</strong>：平行切线
    - <strong>vitesse instantanée / moyenne</strong>：瞬时速度 / 平均速度
    - <strong>strictement monotone</strong>：严格单调
    - <strong>être de signe constant</strong>：符号不变

## 5　Dérivées d'ordre supérieur <span class="heading-zh">高阶导数</span>

!!! warning "Vocabulaire clé<br><span class='zh-title'>第 5 节核心术语</span>"

    - <strong>dérivée d'ordre supérieur</strong>：高阶导数
    - <strong>dérivée \(n\)-ième</strong>：\(n\) 阶导数
    - <strong>fonction de classe \(\mathcal{C}^n\)</strong>：\(\mathcal{C}^n\) 类函数
    - <strong>dérivation successive</strong>：逐次求导
