---
title: TD8 特殊矩阵解答
comments: true
---

# 第 8 次习题课　特殊矩阵

<div class="lecture-hero">
<p class="lecture-hero__fr">TD n°8 — Matrices spéciales</p>
<p class="lecture-badge">CORRIGÉ · 参考解答</p>
<p class="lecture-hero__meta">中法对照讲义 · 由 LaTeX 源文件渲染</p>
</div>

!!! info "阅读说明"

    每段先列法语原文；其下缩进、带深蓝竖条的小字号段落为中文翻译。<strong>加粗</strong>为关键词，括号内为中文释义。

## Exercices à préparer <span class="heading-zh">预备习题</span>

### Exercice 1 <span class="heading-zh">练习 1</span>

<p class="exo-type">Produit de matrices symétriques　对称矩阵的乘积</p>

Trouver une condition nécessaire et suffisante pour que le produit de deux matrices symétriques soit symétrique.
{: .fr-exo }

求两个对称矩阵之积为对称矩阵的一个充分必要条件。
{: .zh }

!!! sol ""

    <strong>Solution.</strong> Soient \(A,B\in\mathcal{M}_n(\mathbb{R})\) deux matrices symétriques. Alors

    <strong>解答。</strong>设 \(A,B\in\mathcal{M}_n(\mathbb{R})\) 为两个对称矩阵。则
    {: .zh }

    \[
    (AB)^T=B^TA^T=BA.
    \]

    Ainsi,

    因此
    {: .zh }

    \[
    AB\ \text{est symétrique}\iff (AB)^T=AB\iff BA=AB.
    \]

    La condition nécessaire et suffisante est donc

    充分必要条件因此为
    {: .zh }

    \[
    \boxed{AB=BA.}
    \]

    Autrement dit, le produit de deux matrices symétriques est symétrique si et seulement si elles commutent.

    换言之，两个对称矩阵之积为对称矩阵，当且仅当它们可交换。
    {: .zh }

### Exercice 2 <span class="heading-zh">练习 2</span>

<p class="exo-type">Puissances négatives　负幂</p>

Soit
{: .fr-exo }

设
{: .zh }

\[
M=\begin{pmatrix}2&-2&1\\2&-3&2\\-1&2&0\end{pmatrix}.
\]

1. Calculer \(M^2+2M-3I_3\).
    {: .fr-exo }

    计算 \(M^2+2M-3I_3\)。
    {: .zh }

    !!! sol ""

        <strong>Solution.</strong> On calcule

        <strong>解答。</strong>计算得
        {: .zh }

        \[
        M^2=\begin{pmatrix}-1&4&-2\\-4&9&-4\\2&-4&3\end{pmatrix}.
        \]

        Donc

        因此
        {: .zh }

        \[
        M^2+2M-3I_3
        =\begin{pmatrix}-1&4&-2\\-4&9&-4\\2&-4&3\end{pmatrix}
        +\begin{pmatrix}4&-4&2\\4&-6&4\\-2&4&0\end{pmatrix}
        -\begin{pmatrix}3&0&0\\0&3&0\\0&0&3\end{pmatrix}
        =\begin{pmatrix}0&0&0\\0&0&0\\0&0&0\end{pmatrix}.
        \]

        Ainsi,

        于是
        {: .zh }

        \[
        \boxed{M^2+2M-3I_3=0.}
        \]

2. En déduire pour tout \(n\in\mathbb{N}\), \(M^n\) en fonction de \(M\) et de \(I_3\).
    {: .fr-exo }

    由此推出对一切 \(n\in\mathbb{N}\)，\(M^n\) 关于 \(M\) 与 \(I_3\) 的表达式。
    {: .zh }

    !!! sol ""

        <strong>Solution.</strong> Le polynôme \(X^2+2X-3=(X-1)(X+3)\) a pour racines \(1\) et \(-3\). En réduisant \(X^n\) modulo \((X-1)(X+3)\), on obtient

        <strong>解答。</strong>多项式 \(X^2+2X-3=(X-1)(X+3)\) 的根为 \(1\) 与 \(-3\)。将 \(X^n\) 对 \((X-1)(X+3)\) 取模（即作欧几里得除法），得
        {: .zh }

        \[
        X^n=a_nX+b_n,
        \]

        avec

        其中
        {: .zh }

        \[
        a_n=\frac{1-(-3)^n}{4},\qquad b_n=\frac{3+(-3)^n}{4}.
        \]

        Donc, pour tout \(n\in\mathbb{N}\),

        因此对一切 \(n\in\mathbb{N}\)，
        {: .zh }

        \[
        \boxed{M^n=\frac{1-(-3)^n}{4}\,M+\frac{3+(-3)^n}{4}\,I_3.}
        \]

        En particulier, la formule donne bien \(M^0=I_3\) et \(M^1=M\).

        特别地，该公式确实给出 \(M^0=I_3\) 与 \(M^1=M\)。
        {: .zh }

3. Cette formule peut-elle être étendue à \(n\in\mathbb{Z}\) ?
    {: .fr-exo }

    该公式能否推广到 \(n\in\mathbb{Z}\)？
    {: .zh }

    !!! sol ""

        <strong>Solution.</strong> Oui. La matrice \(M\) est inversible, car \(M(M+2I_3)=3I_3\). La formule

        <strong>解答。</strong>可以。矩阵 \(M\) 可逆，因为 \(M(M+2I_3)=3I_3\)。公式
        {: .zh }

        \[
        M^n=\frac{1-(-3)^n}{4}\,M+\frac{3+(-3)^n}{4}\,I_3
        \]

        garde un sens pour tout \(n\in\mathbb{Z}\), avec \((-3)^n\) défini pour \(n\) négatif.

        对一切 \(n\in\mathbb{Z}\) 仍有意义，其中 \((-3)^n\) 对负整数 \(n\) 有定义。
        {: .zh }

        De plus on vérifie que pour \(n\in\mathbb{N}\), comme \(M^2+2M-3I_3=0\),

        此外可验证：对 \(n\in\mathbb{N}\)，由于 \(M^2+2M-3I_3=0\)，
        {: .zh }

        \[
        \begin{aligned}
        M^{-n}M^n&=\left(\frac{1-(-3)^{-n}}{4}M+\frac{3+(-3)^{-n}}{4}I_3\right)
        \left(\frac{1-(-3)^{n}}{4}M+\frac{3+(-3)^{n}}{4}I_3\right)\\
        &=\frac{1}{16}\Big[\big(1-(-3)^{-n}-(-3)^n+1\big)M^2\\
        &\qquad+\big(3+(-3)^{-n}-3(-3)^n-1+3+(-3)^n-3(-3)^{-n}-1\big)M\\
        &\qquad+(9+3(-3)^n+3(-3)^{-n}+1)I_3\Big]\\
        &=\frac{1}{16}\Big[\big(2-(-3)^{-n}-(-3)^n\big)M^2
        +2\big(2-(-3)^{-n}-(-3)^n\big)M\\
        &\qquad-3\big(2-(-3)^n-(-3)^{-n}\big)I_3\Big]+I_3\\
        &=I_3.
        \end{aligned}
        \]

        Donc

        因此
        {: .zh }

        \[
        \boxed{\text{la formule s'étend à tout }n\in\mathbb{Z}.}
        \]

### Exercice 3 <span class="heading-zh">练习 3</span>

<p class="exo-type">Matrice nilpotente　幂零矩阵</p>

Soit \(N\in\mathcal{M}_n(\mathbb{R})\) une matrice nilpotente, c'est-à-dire telle que \(N^n=0_n\).
{: .fr-exo }

设 \(N\in\mathcal{M}_n(\mathbb{R})\) 为幂零矩阵，即满足 \(N^n=0_n\)。
{: .zh }

1. Développer le polynôme \((1-X)\sum\limits_{k=0}^{n-1}X^k\).
    {: .fr-exo }

    展开多项式 \((1-X)\sum\limits_{k=0}^{n-1}X^k\)。
    {: .zh }

    !!! sol ""

        <strong>Solution.</strong> On a

        <strong>解答。</strong>有
        {: .zh }

        \[
        (1-X)\sum_{k=0}^{n-1}X^k
        =\sum_{k=0}^{n-1}X^k-\sum_{k=0}^{n-1}X^{k+1}
        =1-X^n.
        \]

        Donc

        因此
        {: .zh }

        \[
        \boxed{(1-X)\sum_{k=0}^{n-1}X^k=1-X^n.}
        \]

2. En déduire que la matrice \(I_n-N\) est inversible et préciser son inverse.
    {: .fr-exo }

    由此推出矩阵 \(I_n-N\) 可逆，并写出其逆矩阵。
    {: .zh }

    !!! sol ""

        <strong>Solution.</strong> En évaluant l'identité précédente en \(X=N\), on obtient

        <strong>解答。</strong>在上式中令 \(X=N\)，得
        {: .zh }

        \[
        (I_n-N)\sum_{k=0}^{n-1}N^k=I_n-N^n=I_n,
        \]

        car \(N^n=0_n\). Comme \(I_n\) et \(N\) commutent, on a aussi

        因为 \(N^n=0_n\)。由于 \(I_n\) 与 \(N\) 可交换，还有
        {: .zh }

        \[
        \left(\sum_{k=0}^{n-1}N^k\right)(I_n-N)=I_n.
        \]

        Ainsi \(I_n-N\) est inversible et

        因此 \(I_n-N\) 可逆，且
        {: .zh }

        \[
        \boxed{(I_n-N)^{-1}=\sum_{k=0}^{n-1}N^k.}
        \]

3. Soit \(M\) la matrice suivante :
    {: .fr-exo }

    设 \(M\) 为下列矩阵：
    {: .zh }

    \[
    M=\begin{pmatrix}1&1&1&1\\0&1&1&1\\0&0&1&1\\0&0&0&1\end{pmatrix}.
    \]

    Montrer que \(M\) est inversible et calculer son inverse.
    {: .fr-exo }

    证明 \(M\) 可逆并计算其逆矩阵。
    {: .zh }

    !!! sol ""

        <strong>Solution.</strong> On écrit \(M=I_4-(-N)\), avec

        <strong>解答。</strong>写成 \(M=I_4-(-N)\)，其中
        {: .zh }

        \[
        N=\begin{pmatrix}0&1&1&1\\0&0&1&1\\0&0&0&1\\0&0&0&0\end{pmatrix}.
        \]

        La matrice \(N\) est strictement triangulaire supérieure, donc nilpotente. On calcule

        \(N\) 是严格上三角矩阵，故幂零。计算得
        {: .zh }

        \[
        N^2=\begin{pmatrix}0&0&1&2\\0&0&0&1\\0&0&0&0\\0&0&0&0\end{pmatrix},
        \qquad
        N^3=\begin{pmatrix}0&0&0&1\\0&0&0&0\\0&0&0&0\\0&0&0&0\end{pmatrix},
        \qquad
        N^4=0_n.
        \]

        D'après la question précédente,

        由上一问，
        {: .zh }

        \[
        M^{-1}=I_4-N+N^2-N^3.
        \]

        Donc

        因此
        {: .zh }

        \[
        \boxed{M^{-1}=
        \begin{pmatrix}
        1&-1&0&0\\
        0&1&-1&0\\
        0&0&1&-1\\
        0&0&0&1
        \end{pmatrix}.}
        \]

### Exercice 4 <span class="heading-zh">练习 4</span>

<p class="exo-type">Matrice diagonale　对角矩阵</p>

Soient
{: .fr-exo }

设
{: .zh }

\[
A=\begin{pmatrix}5&-2&4\\2&0&2\\-2&1&-1\end{pmatrix},
\quad
P=\begin{pmatrix}-1&2&-3\\0&1&-2\\1&-1&2\end{pmatrix}
\quad\text{et}\quad
Q=\begin{pmatrix}0&1&1\\2&-1&2\\1&-1&1\end{pmatrix}.
\]

1. Vérifier que \(PQ=I_3\). On notera par la suite \(P^{-1}=Q\).
    {: .fr-exo }

    验证 \(PQ=I_3\)。以下记 \(P^{-1}=Q\)。
    {: .zh }

    !!! sol ""

        <strong>Solution.</strong> Un calcul direct donne

        <strong>解答。</strong>直接计算得
        {: .zh }

        \[
        PQ=
        \begin{pmatrix}-1&2&-3\\0&1&-2\\1&-1&2\end{pmatrix}
        \begin{pmatrix}0&1&1\\2&-1&2\\1&-1&1\end{pmatrix}
        =\begin{pmatrix}1&0&0\\0&1&0\\0&0&1\end{pmatrix}=I_3.
        \]

        Donc

        因此
        {: .zh }

        \[
        \boxed{PQ=I_3,\qquad P^{-1}=Q.}
        \]

2. Calculer \(P^{-1}AP\) et vérifier que c'est une matrice diagonale.
    {: .fr-exo }

    计算 \(P^{-1}AP\)，并验证它是对角矩阵。
    {: .zh }

    !!! sol ""

        <strong>Solution.</strong> On a

        <strong>解答。</strong>有
        {: .zh }

        \[
        P^{-1}AP=
        \begin{pmatrix}0&1&1\\2&-1&2\\1&-1&1\end{pmatrix}
        \begin{pmatrix}5&-2&4\\2&0&2\\-2&1&-1\end{pmatrix}
        \begin{pmatrix}-1&2&-3\\0&1&-2\\1&-1&2\end{pmatrix}
        =\begin{pmatrix}1&0&0\\0&2&0\\0&0&1\end{pmatrix}.
        \]

        C'est bien une matrice diagonale :

        这确实是对角矩阵：
        {: .zh }

        \[
        \boxed{D=\begin{pmatrix}1&0&0\\0&2&0\\0&0&1\end{pmatrix}.}
        \]

3. En déduire \(A^n\) en fonction de \(n\in\mathbb{Z}\).
    {: .fr-exo }

    由此推出 \(A^n\) 关于 \(n\in\mathbb{Z}\) 的表达式。
    {: .zh }

    !!! sol ""

        <strong>Solution.</strong> Comme \(P^{-1}AP=D\), on a

        <strong>解答。</strong>由于 \(P^{-1}AP=D\)，有
        {: .zh }

        \[
        A^n=PD^nP^{-1}=P\begin{pmatrix}1&0&0\\0&2^n&0\\0&0&1\end{pmatrix}P^{-1}.
        \]

        Un calcul donne, pour tout \(n\in\mathbb{Z}\),

        计算得，对一切 \(n\in\mathbb{Z}\)，
        {: .zh }

        \[
        \boxed{A^n=
        \begin{pmatrix}
        2^{n+2}-3 & 2-2^{n+1} & 2^{n+2}-4\\[2pt]
        2^{n+1}-2 & 2-2^n & 2^{n+1}-2\\[2pt]
        2-2^{n+1} & 2^n-1 & 3-2^{n+1}
        \end{pmatrix}.}
        \]

        En particulier, pour \(n=0\), on retrouve bien \(I_3\).

        特别地，当 \(n=0\) 时确实得到 \(I_3\)。
        {: .zh }

### Exercice 5 <span class="heading-zh">练习 5</span>

<p class="exo-type">Matrice à paramètres　含参数的矩阵</p>

Soit \(U\) la matrice suivante :
{: .fr-exo }

设 \(U\) 为下列矩阵：
{: .zh }

\[
U=\begin{pmatrix}1&1&1\\1&1&1\\1&1&1\end{pmatrix}.
\]

On considère \(A=aI_3+bU\) avec \((a,b)\in\mathbb{R}^2\).
{: .fr-exo }

考虑 \(A=aI_3+bU\)，其中 \((a,b)\in\mathbb{R}^2\)。
{: .zh }

1. Calculer \(U^p\) en fonction de \(p\geqslant1\).
    {: .fr-exo }

    计算 \(U^p\)（\(p\geqslant1\)）。
    {: .zh }

    !!! sol ""

        <strong>Solution.</strong> On remarque que

        <strong>解答。</strong>注意
        {: .zh }

        \[
        U^2=3U.
        \]

        Par récurrence, pour tout \(p\geqslant1\),

        由递推，对一切 \(p\geqslant1\)，
        {: .zh }

        \[
        \boxed{U^p=3^{p-1}U.}
        \]

        En effet, si \(U^p=3^{p-1}U\), alors

        事实上，若 \(U^p=3^{p-1}U\)，则
        {: .zh }

        \[
        U^{p+1}=U^pU=3^{p-1}U^2=3^{p-1}\cdot3U=3^pU.
        \]

2. Trouver \((\alpha,\beta)\in\mathbb{R}^2\) tel que \(A^2=\alpha A+\beta I_3\).
    {: .fr-exo }

    求 \((\alpha,\beta)\in\mathbb{R}^2\)，使得 \(A^2=\alpha A+\beta I_3\)。
    {: .zh }

    !!! sol ""

        <strong>Solution.</strong> On a

        <strong>解答。</strong>有
        {: .zh }

        \[
        A^2=(aI_3+bU)^2=a^2I_3+2abU+b^2U^2=a^2I_3+(2ab+3b^2)U.
        \]

        On cherche \(\alpha,\beta\) tels que

        寻求 \(\alpha,\beta\) 使
        {: .zh }

        \[
        A^2=\alpha A+\beta I_3=\alpha(aI_3+bU)+\beta I_3=(\alpha a+\beta)I_3+\alpha bU.
        \]

        Par identification,

        比较系数得
        {: .zh }

        \[
        \alpha b=2ab+3b^2,\qquad \alpha a+\beta=a^2.
        \]

        On peut prendre

        可取
        {: .zh }

        \[
        \boxed{\alpha=2a+3b,\qquad \beta=-a(a+3b).}
        \]

        Ainsi,

        因此
        {: .zh }

        \[
        \boxed{A^2=(2a+3b)A-a(a+3b)I_3.}
        \]

3. En déduire une condition nécessaire et suffisante pour que \(A\) soit inversible et calculer cet inverse.
    {: .fr-exo }

    由此推出 \(A\) 可逆的一个充分必要条件，并计算其逆矩阵。
    {: .zh }

    !!! sol ""

        <strong>Solution.</strong> Si \(a(a+3b)\neq0\) alors \(A\bigl(A-(2a+3b)I_3\bigr)=-a(a+3b)I_3\) indique que \(A\) est inversible.

        <strong>解答。</strong>若 \(a(a+3b)\neq0\)，则 \(A\bigl(A-(2a+3b)I_3\bigr)=-a(a+3b)I_3\) 表明 \(A\) 可逆。
        {: .zh }

        Si \(a(a+3b)=0\) alors \(A\bigl(A-(2a+3b)I_3\bigr)=0_3\).

        若 \(a(a+3b)=0\)，则 \(A\bigl(A-(2a+3b)I_3\bigr)=0_3\)。
        {: .zh }

        Si par l'absurde on suppose que \(A\) est inversible alors \(A=(2a+3b)I_3\) avec \(2a+3b\neq0\). Or cela implique \(b=0\) d'où \(a^2=0\), ce qui contredit \(2a+3b\neq0\).

        反设 \(A\) 可逆，则 \(A=(2a+3b)I_3\) 且 \(2a+3b\neq0\)。但这推出 \(b=0\)，进而 \(a^2=0\)，与 \(2a+3b\neq0\) 矛盾。
        {: .zh }

        Ainsi \(A\) est inversible si et seulement si

        因此 \(A\) 可逆当且仅当
        {: .zh }

        \[
        \boxed{a\neq0\quad\text{et}\quad a+3b\neq0.}
        \]

        Sous cette condition, la relation

        在此条件下，关系式
        {: .zh }

        \[
        A\bigl(A-(2a+3b)I_3\bigr)=-a(a+3b)I_3
        \]

        donne

        给出
        {: .zh }

        \[
        \boxed{A^{-1}=\frac{(2a+3b)I_3-A}{a(a+3b)}
        =\frac{(a+3b)I_3-bU}{a(a+3b)}.}
        \]

!!! warning "Vocabulaire clé<br><span class='zh-title'>重点词汇</span>"

    - <strong>matrice symétrique</strong>：对称矩阵
    - <strong>condition nécessaire et suffisante (CNS)</strong>：充分必要条件
    - <strong>commuter</strong>：可交换
    - <strong>puissances négatives</strong>：负幂
    - <strong>relation de récurrence</strong>：递推关系
    - <strong>équation caractéristique</strong>：特征方程
    - <strong>matrice nilpotente / nilpotence</strong>：幂零矩阵 / 幂零性
    - <strong>matrice strictement triangulaire supérieure</strong>：严格上三角矩阵
    - <strong>sommation télescopique</strong>：裂项相消
    - <strong>matrice inversible</strong>：可逆矩阵
    - <strong>inverse d'une matrice</strong>：矩阵的逆
    - <strong>matrice diagonale</strong>：对角矩阵
    - <strong>matrice à paramètres</strong>：含参数的矩阵
    - <strong>en fonction de</strong>：关于……的表达式
    - <strong>en déduire</strong>：由此推出
    - <strong>vérifier</strong>：验证

## Exercices supplémentaires <span class="heading-zh">补充习题</span>

### Exercice 6 <span class="heading-zh">练习 6</span>

<p class="exo-type">Inverses　逆矩阵</p>

Soit \(A\in\mathcal{M}_n(\mathbb{R})\) tel que \(I_n+A\) soit inversible. On considère \(B=(I_n-A)(I_n+A)^{-1}\).
{: .fr-exo }

设 \(A\in\mathcal{M}_n(\mathbb{R})\) 使得 \(I_n+A\) 可逆。考虑 \(B=(I_n-A)(I_n+A)^{-1}\)。
{: .zh }

1. Montrer que \(B=(I_n+A)^{-1}(I_n-A)\).
    {: .fr-exo }

    证明 \(B=(I_n+A)^{-1}(I_n-A)\)。
    {: .zh }

    !!! sol ""

        <strong>Solution.</strong> Les matrices \(I_n-A\) et \(I_n+A\) commutent. Donc

        <strong>解答。</strong>矩阵 \(I_n-A\) 与 \(I_n+A\) 可交换。因此
        {: .zh }

        \[
        (I_n-A)(I_n+A)=(I_n+A)(I_n-A).
        \]

        En multipliant à droite par \((I_n+A)^{-1}\), on obtient

        右乘 \((I_n+A)^{-1}\)，得
        {: .zh }

        \[
        (I_n-A)=(I_n+A)(I_n-A)(I_n+A)^{-1}.
        \]

        En multipliant à gauche par \((I_n+A)^{-1}\),

        左乘 \((I_n+A)^{-1}\)，得
        {: .zh }

        \[
        (I_n+A)^{-1}(I_n-A)=(I_n-A)(I_n+A)^{-1}.
        \]

        Donc

        因此
        {: .zh }

        \[
        \boxed{B=(I_n-A)(I_n+A)^{-1}=(I_n+A)^{-1}(I_n-A).}
        \]

2. Montrer que \(I_n+B\) est inversible et exprimer \(A\) en fonction de \(B\).
    {: .fr-exo }

    证明 \(I_n+B\) 可逆，并用 \(B\) 表示 \(A\)。
    {: .zh }

    !!! sol ""

        <strong>Solution.</strong> On a

        <strong>解答。</strong>有
        {: .zh }

        \[
        \begin{aligned}
        I_n+B&=I_n+(I_n-A)(I_n+A)^{-1}\\
        &=\bigl((I_n+A)+(I_n-A)\bigr)(I_n+A)^{-1}
        =2I_n(I_n+A)^{-1}=2(I_n+A)^{-1}.
        \end{aligned}
        \]

        Donc \(I_n+B\) est inversible et

        因此 \(I_n+B\) 可逆，且
        {: .zh }

        \[
        (I_n+B)^{-1}=\frac12(I_n+A).
        \]

        On en déduit

        由此得
        {: .zh }

        \[
        \boxed{A=2(I_n+B)^{-1}-I_n.}
        \]

        On peut aussi écrire

        也可写成
        {: .zh }

        \[
        \boxed{A=(I_n-B)(I_n+B)^{-1}.}
        \]

### Exercice 7 <span class="heading-zh">练习 7</span>

<p class="exo-type">Série de matrices　矩阵级数</p>

Soit \(A=(a_{ij})\in\mathcal{M}_n(\mathbb{C})\) telle que
{: .fr-exo }

设 \(A=(a_{ij})\in\mathcal{M}_n(\mathbb{C})\) 满足
{: .zh }

\[
\forall(i,j)\in[\![1,n]\!]^2,\qquad |a_{ij}|<\frac1n.
\]

1. Soit \(\alpha=\max\limits_{1\leqslant i,j\leqslant n}|a_{ij}|\). On note \(A^p=\bigl(a_{ij}^{(p)}\bigr)\), \(p\in\mathbb{N}^*\). Montrer par récurrence sur \(p\in\mathbb{N}^*\) que \(\max\limits_{1\leqslant i,j\leqslant n}|a_{ij}^{(p)}|\leqslant(n\alpha)^p\).
    {: .fr-exo }

    设 \(\alpha=\max\limits_{1\leqslant i,j\leqslant n}|a_{ij}|\)。记 \(A^p=\bigl(a_{ij}^{(p)}\bigr)\)，\(p\in\mathbb{N}^*\)。对 \(p\in\mathbb{N}^*\) 用递推证明 \(\max\limits_{1\leqslant i,j\leqslant n}|a_{ij}^{(p)}|\leqslant(n\alpha)^p\)。
    {: .zh }

    !!! sol ""

        <strong>Solution.</strong> Pour \(p=1\), on a

        <strong>解答。</strong>当 \(p=1\) 时，有
        {: .zh }

        \[
        \max_{i,j}|a_{ij}^{(1)}|=\max_{i,j}|a_{ij}|=\alpha\leqslant n\alpha=(n\alpha)^1.
        \]

        Supposons le résultat vrai au rang \(p\). Alors

        设结果在第 \(p\) 步成立。则
        {: .zh }

        \[
        a_{ij}^{(p+1)}=\sum_{k=1}^{n}a_{ik}^{(p)}a_{kj}.
        \]

        Donc

        因此
        {: .zh }

        \[
        |a_{ij}^{(p+1)}|\leqslant\sum_{k=1}^{n}|a_{ik}^{(p)}|\,|a_{kj}|
        \leqslant n(n\alpha)^p\alpha=(n\alpha)^{p+1}.
        \]

        Ainsi,

        于是
        {: .zh }

        \[
        \boxed{\max_{1\leqslant i,j\leqslant n}|a_{ij}^{(p)}|\leqslant(n\alpha)^p
        \qquad(p\geqslant1).}
        \]

2. En déduire que \(\forall(i,j)\in[\![1,n]\!]^2\), la série \(\sum\limits_{p\geqslant0}(-1)^p a_{ij}^{(p)}\) est absolument convergente.
    {: .fr-exo }

    由此推出：对一切 \((i,j)\in[\![1,n]\!]^2\)，级数 \(\sum\limits_{p\geqslant0}(-1)^p a_{ij}^{(p)}\) 绝对收敛。
    {: .zh }

    !!! sol ""

        <strong>Solution.</strong> On a

        <strong>解答。</strong>有
        {: .zh }

        \[
        |(-1)^pa_{ij}^{(p)}|=|a_{ij}^{(p)}|\leqslant(n\alpha)^p.
        \]

        Or \(\alpha<1/n\), donc \(n\alpha<1\). La série géométrique \(\sum(n\alpha)^p\) converge. Par comparaison de séries à termes positifs, la série \(\sum(-1)^pa_{ij}^{(p)}\) est absolument convergente.

        而 \(\alpha<1/n\)，故 \(n\alpha<1\)。几何级数 \(\sum(n\alpha)^p\) 收敛。由正项级数的比较判别法，级数 \(\sum(-1)^pa_{ij}^{(p)}\) 绝对收敛。
        {: .zh }

        \[
        \boxed{\forall(i,j),\qquad \sum_{p\geqslant0}(-1)^pa_{ij}^{(p)}\ \text{est absolument convergente}.}
        \]

3. Soit \(N\in\mathbb{N}^*\). Développer \((1+X)\sum\limits_{p=0}^{2N}(-X)^p\).
    {: .fr-exo }

    设 \(N\in\mathbb{N}^*\)。展开 \((1+X)\sum\limits_{p=0}^{2N}(-X)^p\)。
    {: .zh }

    !!! sol ""

        <strong>Solution.</strong> On a

        <strong>解答。</strong>有
        {: .zh }

        \[
        (1+X)\sum_{p=0}^{2N}(-X)^p=\sum_{p=0}^{2N}(-X)^p+X\sum_{p=0}^{2N}(-X)^p.
        \]

        Les termes intermédiaires se télescopent et il reste

        中间各项两两相消，剩下
        {: .zh }

        \[
        \boxed{(1+X)\sum_{p=0}^{2N}(-X)^p=1+X^{2N+1}.}
        \]

4. En déduire que \(I_n+A\) est inversible et calculer son inverse comme somme d'une série.
    {: .fr-exo }

    由此推出 \(I_n+A\) 可逆，并将它的逆矩阵表示为级数的和。
    {: .zh }

    !!! sol ""

        <strong>Solution.</strong> En évaluant l'identité précédente en \(X=A\), on obtient

        <strong>解答。</strong>在上式中令 \(X=A\)，得
        {: .zh }

        \[
        (I_n+A)\sum_{p=0}^{2N}(-A)^p=I_n+A^{2N+1}.
        \]

        Comme les coefficients de \(A^m\) sont majorés par \((n\alpha)^m\) et que \(n\alpha<1\), on a

        由于 \(A^m\) 的系数都不超过 \((n\alpha)^m\)，且 \(n\alpha<1\)，有
        {: .zh }

        \[
        A^{2N+1}\longrightarrow0\qquad(N\to+\infty).
        \]

        Donc

        因此
        {: .zh }

        \[
        (I_n+A)\sum_{p=0}^{2N}(-A)^p\longrightarrow I_n.
        \]

        La série matricielle \(\sum_{p\geqslant0}(-A)^p\) converge absolument coefficient par coefficient. En passant à la limite,

        矩阵级数 \(\sum_{p\geqslant0}(-A)^p\) 按系数绝对收敛。取极限得
        {: .zh }

        \[
        (I_n+A)\sum_{p=0}^{+\infty}(-A)^p=I_n.
        \]

        De même, comme \(A\) commute avec ses puissances,

        同样，由于 \(A\) 与其各次幂可交换，
        {: .zh }

        \[
        \left(\sum_{p=0}^{+\infty}(-A)^p\right)(I_n+A)=I_n.
        \]

        Ainsi \(I_n+A\) est inversible et

        因此 \(I_n+A\) 可逆，且
        {: .zh }

        \[
        \boxed{(I_n+A)^{-1}=\sum_{p=0}^{+\infty}(-A)^p=\sum_{p=0}^{+\infty}(-1)^pA^p.}
        \]

### Exercice 8 <span class="heading-zh">练习 8</span>

<p class="exo-type">Inversion d'une matrice　矩阵求逆</p>

Soit
{: .fr-exo }

设
{: .zh }

\[
A=\begin{pmatrix}
3&0&-2&2\\
4&-1&-2&2\\
4&2&-4&5\\
0&2&-1&2
\end{pmatrix}.
\]

Calculer \(A^2\), \(A^2-I_4\) et \(A^3-A\) puis en déduire \(A^{-1}\).
{: .fr-exo }

计算 \(A^2\)、\(A^2-I_4\) 与 \(A^3-A\)，然后由此推出 \(A^{-1}\)。
{: .zh }

!!! sol ""

    <strong>Solution.</strong> On calcule

    <strong>解答。</strong>计算得
    {: .zh }

    \[
    A^2=
    \begin{pmatrix}
    1&0&0&0\\
    0&1&0&0\\
    4&0&-1&2\\
    4&0&-2&3
    \end{pmatrix}.
    \]

    Donc

    因此
    {: .zh }

    \[
    A^2-I_4=
    \begin{pmatrix}
    0&0&0&0\\
    0&0&0&0\\
    4&0&-2&2\\
    4&0&-2&2
    \end{pmatrix}.
    \]

    On calcule ensuite

    接着计算
    {: .zh }

    \[
    A^3-A=
    \begin{pmatrix}
    0&0&0&0\\
    0&0&0&0\\
    4&0&-2&2\\
    4&0&-2&2
    \end{pmatrix}.
    \]

    Ainsi,

    于是
    {: .zh }

    \[
    A^3-A=A^2-I_4,
    \]

    c'est-à-dire

    即
    {: .zh }

    \[
    A^3-A^2-A+I_4=0.
    \]

    De

    由
    {: .zh }

    \[
    A(A^2-A-I_4)=-I_4
    \]

    on tire

    得到
    {: .zh }

    \[
    A^{-1}=A+I_4-A^2.
    \]

    Finalement,

    最终
    {: .zh }

    \[
    \boxed{A^{-1}=
    \begin{pmatrix}
    3&0&-2&2\\
    4&-1&-2&2\\
    0&2&-2&3\\
    -4&2&1&0
    \end{pmatrix}.}
    \]

!!! warning "Vocabulaire clé<br><span class='zh-title'>重点词汇</span>"

    - <strong>transformation de Cayley</strong>：Cayley 变换
    - <strong>série de matrices</strong>：矩阵级数
    - <strong>série géométrique</strong>：几何级数
    - <strong>convergence absolue</strong>：绝对收敛
    - <strong>série absolument convergente</strong>：绝对收敛级数
    - <strong>terme général</strong>：通项
    - <strong>majorer</strong>：给出上界 / 放大
    - <strong>récurrence sur \(p\)</strong>：对 \(p\) 的递推
    - <strong>coefficient</strong>：系数
    - <strong>passer à la limite</strong>：取极限
    - <strong>somme d'une série</strong>：级数的和
    - <strong>condition nécessaire et suffisante</strong>：充分必要条件
    - <strong>calcul direct</strong>：直接计算
    - <strong>en déduire que</strong>：由此推出
    - <strong>pour tout \((i,j)\)</strong>：对一切 \((i,j)\)
