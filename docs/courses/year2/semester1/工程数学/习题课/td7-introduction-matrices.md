---
title: TD7 矩阵初步解答
comments: true
---

# 第 7 次习题课　矩阵初步

<div class="lecture-hero">
<p class="lecture-hero__fr">TD n°7 — Introduction aux matrices</p>
<p class="lecture-badge">CORRIGÉ · 参考解答</p>
<p class="lecture-hero__meta">中法对照讲义 · 由 LaTeX 源文件渲染</p>
</div>

!!! info "阅读说明"

    每段先列法语原文；其下缩进、带深蓝竖条的小字号段落为中文翻译。<strong>加粗</strong>为关键词，括号内为中文释义。

## Exercices à préparer <span class="heading-zh">预备习题</span>

### Exercice 1 <span class="heading-zh">练习 1</span>

<p class="exo-type">Produits de matrices rectangulaires　矩形矩阵的乘积</p>

On considère les matrices
{: .fr-exo }

考虑下列矩阵：
{: .zh }

\[
A=\begin{pmatrix}-1&1\\1&-1\end{pmatrix},\quad
B=\begin{pmatrix}1\\2\\3\end{pmatrix},\quad
C=\begin{pmatrix}0&2&-1\\1&-2&3\end{pmatrix},\quad
D=\begin{pmatrix}4&2\end{pmatrix}.
\]

Faire une liste de tous les produits deux à deux possibles de ces matrices, puis les calculer.
{: .fr-exo }

列出这些矩阵两两之间所有可能的乘积，然后逐一计算。
{: .zh }

!!! sol ""

    <strong>Solution.</strong> Les produits possibles sont ceux pour lesquels le nombre de colonnes de la première matrice est égal au nombre de lignes de la seconde. On remarque que

    <strong>解答。</strong>乘积有定义，当且仅当第一个矩阵的列数等于第二个矩阵的行数。注意
    {: .zh }

    \[
    A\in\mathcal{M}_{2,2}(\mathbb{R}),\qquad
    B\in\mathcal{M}_{3,1}(\mathbb{R}),\qquad
    C\in\mathcal{M}_{2,3}(\mathbb{R}),\qquad
    D\in\mathcal{M}_{1,2}(\mathbb{R}).
    \]

    On obtient donc les six produits suivants :

    因此得到以下六个乘积：
    {: .zh }

    \[
    A^2,\qquad AC,\qquad BD,\qquad CB,\qquad DA,\qquad DC.
    \]

    On calcule :

    计算得：
    {: .zh }

    \[
    \boxed{
    \begin{gathered}
    A^2=\begin{pmatrix}2&-2\\-2&2\end{pmatrix},\quad
    AC=\begin{pmatrix}1&-4&4\\-1&4&-4\end{pmatrix},\quad
    BD=\begin{pmatrix}4&2\\8&4\\12&6\end{pmatrix},\\[4pt]
    CB=\begin{pmatrix}1\\6\end{pmatrix},\quad
    DA=\begin{pmatrix}-2&2\end{pmatrix},\quad
    DC=\begin{pmatrix}2&4&2\end{pmatrix}.
    \end{gathered}}
    \]

    Les autres produits ne sont pas définis pour des raisons de dimensions.

    其余乘积因维数不相容而无定义。
    {: .zh }

### Exercice 2 <span class="heading-zh">练习 2</span>

<p class="exo-type">Transposée de matrice　矩阵的转置</p>

Soit \(A\in\mathcal{M}_{m,n}(\mathbb{R})\).
{: .fr-exo }

设 \(A\in\mathcal{M}_{m,n}(\mathbb{R})\)。
{: .zh }

1. Dans le cas \(m=1\), calculer le réel \(AA^T\) en fonction des coefficients de \(A=(a_{1,j})\).
    {: .fr-exo }

    当 \(m=1\) 时，用 \(A=(a_{1,j})\) 的系数表示并计算实数 \(AA^T\)。
    {: .zh }

    !!! sol ""

        <strong>Solution.</strong> Si \(m=1\), alors \(A=(a_{1,1}\ \cdots\ a_{1,n})\) et \(A^T\) est le vecteur colonne des \(a_{1,i}\). Donc

        <strong>解答。</strong>若 \(m=1\)，则 \(A=(a_{1,1}\ \cdots\ a_{1,n})\)，而 \(A^T\) 是由各 \(a_{1,i}\) 组成的列向量。因此
        {: .zh }

        \[
        \boxed{AA^T=\sum_{k=1}^{n}a_{1,k}^{2}}.
        \]

        En particulier, \(AA^T\geqslant0\), avec égalité si et seulement si tous les \(a_{1,j}\) sont nuls.

        特别地，\(AA^T\geqslant0\)，且等号成立当且仅当所有 \(a_{1,j}\) 为零。
        {: .zh }

2. Dans le cas général, démontrer que \(AA^T=0\implies A=0\).
    {: .fr-exo }

    在一般情形下，证明 \(AA^T=0\implies A=0\)。
    {: .zh }

    !!! sol ""

        <strong>Solution.</strong> Notons \(A=(a_{i,j})\). Alors \(A^T=(a_{j,i})\) et la matrice \(AA^T\) a pour coefficients

        <strong>解答。</strong>记 \(A=(a_{i,j})\)。则 \(A^T=(a_{j,i})\)，且矩阵 \(AA^T\) 的系数为
        {: .zh }

        \[
        (AA^T)_{i,j}=\sum_{k=1}^{n}a_{i,k}a_{j,k}.
        \]

        En particulier, sur la diagonale,

        特别地，在对角线上，
        {: .zh }

        \[
        (AA^T)_{i,i}=\sum_{k=1}^{n}a_{i,k}^{2}.
        \]

        Si \(AA^T=0\), alors tous ces coefficients diagonaux sont nuls. Pour chaque \(i\), on a donc

        若 \(AA^T=0\)，则所有这些对角系数为零。于是对每个 \(i\)，有
        {: .zh }

        \[
        \sum_{j=1}^{n}a_{i,j}^{2}=0.
        \]

        Comme les \(a_{i,j}\) sont réels, chacun est nul. Ainsi \(A=0\).

        由于 \(a_{i,j}\) 为实数，每一项都为零。故 \(A=0\)。
        {: .zh }

        \[
        \boxed{AA^T=0\implies A=0}.
        \]

3. Cette implication est-elle encore vraie si \(A\in\mathcal{M}_{m,n}(\mathbb{C})\) ?
    {: .fr-exo }

    若 \(A\in\mathcal{M}_{m,n}(\mathbb{C})\)，该蕴含关系是否仍然成立？
    {: .zh }

    !!! sol ""

        <strong>Solution.</strong> Non. Sur \(\mathbb{C}\), la transposée n'est pas la transposée conjuguée. Par exemple, pour

        <strong>解答。</strong>不成立。在 \(\mathbb{C}\) 上，转置并非共轭转置。例如取
        {: .zh }

        \[
        A=\begin{pmatrix}1&i\end{pmatrix}\in\mathcal{M}_{1,2}(\mathbb{C}),
        \]

        on a

        有
        {: .zh }

        \[
        AA^T=(1\quad i)\begin{pmatrix}1\\ i\end{pmatrix}=1+i^{2}=0,
        \]

        alors que \(A\neq0\).

        而 \(A\neq0\)。
        {: .zh }

        \[
        \boxed{\text{Non : }A=\begin{pmatrix}1&i\end{pmatrix}\text{ est un contre-exemple.}}
        \]

4. Soit \(B\in\mathcal{M}_{p,m}(\mathbb{R})\). Montrer que \(BAA^T=0\implies BA=0\).
    {: .fr-exo }

    设 \(B\in\mathcal{M}_{p,m}(\mathbb{R})\)。证明 \(BAA^T=0\implies BA=0\)。
    {: .zh }

    !!! sol ""

        <strong>Solution.</strong> Supposons \(BAA^T=0\). Posons \(X=BA\). Alors

        <strong>解答。</strong>设 \(BAA^T=0\)。令 \(X=BA\)。则
        {: .zh }

        \[
        XX^T=(BA)(BA)^T=BAA^TB^T=0.
        \]

        La matrice \(X=BA\) est réelle, donc d'après la question 2, \(XX^T=0\) entraîne \(X=0\). Ainsi \(BA=0\).

        矩阵 \(X=BA\) 为实矩阵，故由第 2 问，\(XX^T=0\) 推出 \(X=0\)。因此 \(BA=0\)。
        {: .zh }

        \[
        \boxed{BAA^T=0\implies BA=0}.
        \]

5. Soient \(B,C\in\mathcal{M}_{p,m}(\mathbb{R})\). Montrer que \(BAA^T=CAA^T\implies BA=CA\).
    {: .fr-exo }

    设 \(B,C\in\mathcal{M}_{p,m}(\mathbb{R})\)。证明 \(BAA^T=CAA^T\implies BA=CA\)。
    {: .zh }

    !!! sol ""

        <strong>Solution.</strong> Si \(BAA^T=CAA^T\), alors

        <strong>解答。</strong>若 \(BAA^T=CAA^T\)，则
        {: .zh }

        \[
        (B-C)AA^T=0.
        \]

        En appliquant la question précédente à la matrice \(B-C\), on obtient \((B-C)A=0\), c'est-à-dire \(BA=CA\).

        对矩阵 \(B-C\) 应用上一问，得 \((B-C)A=0\)，即 \(BA=CA\)。
        {: .zh }

        \[
        \boxed{BAA^T=CAA^T\implies BA=CA}.
        \]

### Exercice 3 <span class="heading-zh">练习 3</span>

<p class="exo-type">Puissances de matrices　矩阵的幂</p>

Calculer \(A^n\) pour tout \(n\in\mathbb{N}\) dans chacun des cas suivants :
{: .fr-exo }

对下列每种情形，计算 \(A^n\)（\(n\in\mathbb{N}\)）：
{: .zh }

1. \(A=\begin{pmatrix}1&-1\\-1&1\end{pmatrix}\)
    {: .fr-exo }

    !!! sol ""

        <strong>Solution.</strong> On a

        <strong>解答。</strong>有
        {: .zh }

        \[
        A^2=\begin{pmatrix}1&-1\\-1&1\end{pmatrix}^{2}
        =\begin{pmatrix}2&-2\\-2&2\end{pmatrix}=2A.
        \]

        Par récurrence, pour tout \(n\geqslant1\),

        由递推，对一切 \(n\geqslant1\)，
        {: .zh }

        \[
        A^n=2^{n-1}A.
        \]

        En convenant que \(A^0=I_2\), on peut écrire

        约定 \(A^0=I_2\)，则可写成
        {: .zh }

        \[
        \boxed{A^0=I_2,\qquad A^n=2^{n-1}A\quad(n\geqslant1).}
        \]

2. \(A=\begin{pmatrix}a&b\\0&a\end{pmatrix}\) où \(a,b\in\mathbb{R}\)
    {: .fr-exo }

    其中 \(a,b\in\mathbb{R}\)。
    {: .zh }

    !!! sol ""

        <strong>Solution.</strong> On écrit

        <strong>解答。</strong>写成
        {: .zh }

        \[
        A=aI_2+bN,\qquad N=\begin{pmatrix}0&1\\0&0\end{pmatrix},
        \]

        avec \(N^2=0\). Comme \(I_2\) et \(N\) commutent, la formule du binôme donne, pour \(n\geqslant1\),

        其中 \(N^2=0\)。由于 \(I_2\) 与 \(N\) 可交换，二项式公式给出，对 \(n\geqslant1\)，
        {: .zh }

        \[
        A^n=a^nI_2+na^{n-1}b\,N.
        \]

        Donc

        因此
        {: .zh }

        \[
        \boxed{A^n=\begin{pmatrix}a^n&na^{n-1}b\\0&a^n\end{pmatrix}\quad(n\geqslant1),
        \qquad A^0=I_2.}
        \]

3. \(A=\begin{pmatrix}1&1\\0&2\end{pmatrix}\)
    {: .fr-exo }

    !!! sol ""

        <strong>Solution.</strong> On décompose \(A=I_2+U\) où \(U=\begin{pmatrix}0&1\\0&1\end{pmatrix}\).

        <strong>解答。</strong>分解 \(A=I_2+U\)，其中 \(U=\begin{pmatrix}0&1\\0&1\end{pmatrix}\)。
        {: .zh }

        On a \(U^2=U\) et donc \(\forall k\geqslant1\), \(U^k=U\). D'où

        有 \(U^2=U\)，故 \(\forall k\geqslant1\)，\(U^k=U\)。因此
        {: .zh }

        \[
        A^n=\sum_{k=0}^{n}\binom{n}{k}U^k
        =I_2+\left(\sum_{k=1}^{n}\binom{n}{k}\right)U
        =I_2+(2^n-1)U.
        \]

        Ainsi,

        于是
        {: .zh }

        \[
        \boxed{A^n=\begin{pmatrix}1&2^n-1\\0&2^n\end{pmatrix}\quad(n\geqslant0).}
        \]

4. \(A=\begin{pmatrix}1&2\\2&1\end{pmatrix}\)
    {: .fr-exo }

    !!! sol ""

        <strong>Solution.</strong> On écrit

        <strong>解答。</strong>写成
        {: .zh }

        \[
        A=\begin{pmatrix}1&1\\1&1\end{pmatrix}+\begin{pmatrix}0&1\\1&0\end{pmatrix}.
        \]

        On pose

        令
        {: .zh }

        \[
        U=\begin{pmatrix}1&1\\1&1\end{pmatrix}
        \qquad\text{et}\qquad
        V=\begin{pmatrix}0&1\\1&0\end{pmatrix}.
        \]

        Alors

        则
        {: .zh }

        \[
        UV=VU=U.
        \]

        Et pour \(p\geqslant1\), on montre par récurrence \(U^p=2^{p-1}U\). Donc

        且对 \(p\geqslant1\)，可归纳证明 \(U^p=2^{p-1}U\)。因此
        {: .zh }

        \[
        \begin{aligned}
        A^n&=\sum_{p=0}^{n}\binom{n}{p}U^pV^{n-p}\\
        &=\sum_{p=1}^{n}\binom{n}{p}2^{p-1}U+V^n\\
        &=\left(\frac12\sum_{p=0}^{n}\binom{n}{p}2^p-\frac12\right)U+V^n\\
        &=\frac12\left(3^n-1\right)U+V^n.
        \end{aligned}
        \]

        Ainsi,

        于是
        {: .zh }

        \[
        \boxed{A^n=\frac12\begin{pmatrix}
        3^n+(-1)^n&3^n-(-1)^n\\[2pt]
        3^n-(-1)^n&3^n+(-1)^n
        \end{pmatrix}\qquad(n\geqslant0).}
        \]

### Exercice 4 <span class="heading-zh">练习 4</span>

<p class="exo-type">À l'aide de polynômes　借助多项式</p>

On considère la matrice \(A=\begin{pmatrix}7&5\\-6&-4\end{pmatrix}\).
{: .fr-exo }

考虑矩阵 \(A=\begin{pmatrix}7&5\\-6&-4\end{pmatrix}\)。
{: .zh }

1. Calculer \(A^2-3A+2I_2\).
    {: .fr-exo }

    计算 \(A^2-3A+2I_2\)。
    {: .zh }

    !!! sol ""

        <strong>Solution.</strong> On a

        <strong>解答。</strong>有
        {: .zh }

        \[
        A^2=\begin{pmatrix}19&15\\-18&-14\end{pmatrix}.
        \]

        Donc

        因此
        {: .zh }

        \[
        A^2-3A+2I_2
        =\begin{pmatrix}19&15\\-18&-14\end{pmatrix}
        -\begin{pmatrix}21&15\\-18&-12\end{pmatrix}
        +\begin{pmatrix}2&0\\0&2\end{pmatrix}
        =\begin{pmatrix}0&0\\0&0\end{pmatrix}.
        \]

        Ainsi,

        于是
        {: .zh }

        \[
        \boxed{A^2-3A+2I_2=0.}
        \]

2. Soit \(n\geqslant2\). Déterminer le reste de la division euclidienne de \(X^n\) par \(X^2-3X+2\). (On pourra chercher les réels \(a,b\) tels que \(\exists Q\in\mathbb{R}[X],\ X^n=(X^2-3X+2)Q+aX+b\).)
    {: .fr-exo }

    设 \(n\geqslant2\)。求 \(X^n\) 除以 \(X^2-3X+2\) 的欧几里得除法的余式。（可以寻找实数 \(a,b\)，使得 \(\exists Q\in\mathbb{R}[X]\)，\(X^n=(X^2-3X+2)Q+aX+b\)。）
    {: .zh }

    !!! sol ""

        <strong>Solution.</strong> On écrit

        <strong>解答。</strong>写成
        {: .zh }

        \[
        X^n=(X^2-3X+2)Q(X)+aX+b.
        \]

        Or

        而
        {: .zh }

        \[
        X^2-3X+2=(X-1)(X-2).
        \]

        En évaluant en \(1\) et en \(2\), on obtient

        在 \(1\) 与 \(2\) 处求值，得
        {: .zh }

        \[
        1=a+b,\qquad 2^n=2a+b.
        \]

        Donc

        因此
        {: .zh }

        \[
        a=2^n-1,\qquad b=1-a=2-2^n.
        \]

        Le reste cherché est donc

        所求余式因此为
        {: .zh }

        \[
        \boxed{R_n(X)=(2^n-1)X+2-2^n.}
        \]

3. En déduire \(A^n\).
    {: .fr-exo }

    由此推出 \(A^n\)。
    {: .zh }

    !!! sol ""

        <strong>Solution.</strong> Comme \(A^2-3A+2I_2=0\), on a, pour tout \(n\geqslant2\),

        <strong>解答。</strong>由于 \(A^2-3A+2I_2=0\)，对一切 \(n\geqslant2\)，有
        {: .zh }

        \[
        A^n=(2^n-1)A+(2-2^n)I_2.
        \]

        La formule reste d'ailleurs valable pour \(n=0\) et \(n=1\). Donc

        该公式其实对 \(n=0\) 与 \(n=1\) 仍成立。因此
        {: .zh }

        \[
        \boxed{A^n=(2^n-1)A+(2-2^n)I_2}
        \]

        ou encore, explicitement,

        或显式地，
        {: .zh }

        \[
        \boxed{A^n=\begin{pmatrix}
        6\cdot2^n-5&5(2^n-1)\\
        -6(2^n-1)&6-5\cdot2^n
        \end{pmatrix}\qquad(n\geqslant0).}
        \]

### Exercice 5 <span class="heading-zh">练习 5</span>

<p class="exo-type">Matrice circulante　循环矩阵</p>

On note
{: .fr-exo }

记
{: .zh }

\[
J=\begin{pmatrix}0&1&0\\0&0&1\\1&0&0\end{pmatrix}.
\]

1. Calculer \(J^2\) et \(J^3\).
    {: .fr-exo }

    计算 \(J^2\) 与 \(J^3\)。
    {: .zh }

    !!! sol ""

        <strong>Solution.</strong> On calcule

        <strong>解答。</strong>计算得
        {: .zh }

        \[
        J^2=\begin{pmatrix}0&0&1\\1&0&0\\0&1&0\end{pmatrix},
        \]

        puis

        再算
        {: .zh }

        \[
        J^3=\begin{pmatrix}1&0&0\\0&1&0\\0&0&1\end{pmatrix}=I_3.
        \]

        Ainsi,

        于是
        {: .zh }

        \[
        \boxed{J^2=\begin{pmatrix}0&0&1\\1&0&0\\0&1&0\end{pmatrix},
        \qquad J^3=I_3.}
        \]

2. Soient \(A=J+J^2\) et \(n\in\mathbb{N}\). Calculer \(A^n\).
    {: .fr-exo }

    设 \(A=J+J^2\)，\(n\in\mathbb{N}\)。计算 \(A^n\)。
    {: .zh }

    !!! sol ""

        <strong>Solution.</strong> Comme \(J^3=I_3\), on fait la division euclidienne de \((X+X^2)^n\) par \(X^3-1\). Il existe \(Q\in\mathbb{R}[X]\) et \(a,b,c\) réels tels que

        <strong>解答。</strong>由于 \(J^3=I_3\)，将 \((X+X^2)^n\) 除以 \(X^3-1\) 作欧几里得除法。存在 \(Q\in\mathbb{R}[X]\) 及实数 \(a,b,c\)，使
        {: .zh }

        \[
        (X+X^2)^n=(X^3-1)Q+aX^2+bX+c.
        \]

        En \(1\) on a \(2^n=a+b+c\).

        在 \(X=1\) 处，\(2^n=a+b+c\)。
        {: .zh }

        En \(j=e^{2i\pi/3}\), comme \(1+j+j^2=0\), on a \((-1)^n=aj^2+bj+c\).

        在 \(j=e^{2i\pi/3}\) 处，由于 \(1+j+j^2=0\)，有 \((-1)^n=aj^2+bj+c\)。
        {: .zh }

        En \(j^2\), comme \(j^4=j\), on a \((-1)^n=aj+bj^2+c\).

        在 \(j^2\) 处，由于 \(j^4=j\)，有 \((-1)^n=aj+bj^2+c\)。
        {: .zh }

        On trouve donc \((j^2-j)a+(j-j^2)b=0\) et donc \(a=b\). Reste

        由此 \((j^2-j)a+(j-j^2)b=0\)，故 \(a=b\)。剩下
        {: .zh }

        \[
        \begin{cases}
        2a+c=2^n\\
        -a+c=(-1)^n
        \end{cases}
        \]

        On trouve alors \(a=b=\frac13\left(2^n-(-1)^n\right)\) et \(c=\frac13\left(2^n+2(-1)^n\right)\).

        解得 \(a=b=\frac13\left(2^n-(-1)^n\right)\)，\(c=\frac13\left(2^n+2(-1)^n\right)\)。
        {: .zh }

        D'où

        因此
        {: .zh }

        \[
        A^n=\frac13\left(\left(2^n+2(-1)^n\right)I_3+\left(2^n-(-1)^n\right)A\right)
        \]

        ou encore,

        或写成
        {: .zh }

        \[
        \boxed{A^n=(-1)^nI_3+\frac{2^n-(-1)^n}{3}
        \begin{pmatrix}1&1&1\\1&1&1\\1&1&1\end{pmatrix}\qquad(n\geqslant0).}
        \]

### Exercice 6 <span class="heading-zh">练习 6</span>

<p class="exo-type">Commutativité　交换性</p>

Déterminer l'ensemble des matrices \(B\in\mathcal{M}_2(\mathbb{R})\) qui commutent avec \(A=\begin{pmatrix}1&2\\3&4\end{pmatrix}\).
{: .fr-exo }

求所有与 \(A=\begin{pmatrix}1&2\\3&4\end{pmatrix}\) 可交换的矩阵 \(B\in\mathcal{M}_2(\mathbb{R})\) 的集合。
{: .zh }

!!! sol ""

    <strong>Solution.</strong> Soit

    <strong>解答。</strong>设
    {: .zh }

    \[
    B=\begin{pmatrix}a&b\\c&d\end{pmatrix}.
    \]

    La condition \(AB=BA\) donne

    条件 \(AB=BA\) 给出
    {: .zh }

    \[
    \begin{pmatrix}a+2c&b+2d\\3a+4c&3b+4d\end{pmatrix}
    =
    \begin{pmatrix}a+3b&2a+4b\\c+3d&2c+4d\end{pmatrix}.
    \]

    On en déduit

    由此得
    {: .zh }

    \[
    2c=3b,\qquad d=a+\frac32 b.
    \]

    Ainsi,

    于是
    {: .zh }

    \[
    \boxed{B=\begin{pmatrix}a&b\\[2pt]\frac32 b&a+\frac32 b\end{pmatrix},
    \qquad a,b\in\mathbb{R}.}
    \]

    On peut aussi écrire cet ensemble sous la forme

    也可将该集合写成
    {: .zh }

    \[
    \boxed{\{B=\alpha I_2+\beta A\mid \alpha,\beta\in\mathbb{R}\}.}
    \]

!!! warning "Vocabulaire clé<br><span class='zh-title'>重点词汇</span>"

    - <strong>matrice rectangulaire de taille \(m\times n\)</strong>：\(m\times n\) 矩形矩阵
    - <strong>produit matriciel</strong>：矩阵乘法
    - <strong>compatibilité des dimensions</strong>：维数相容
    - <strong>matrice ligne / matrice colonne</strong>：行矩阵 / 列矩阵
    - <strong>transposée</strong>：转置
    - <strong>transposée conjuguée</strong>：共轭转置
    - <strong>matrice nulle</strong>：零矩阵
    - <strong>implication</strong>：蕴含
    - <strong>contre-exemple</strong>：反例
    - <strong>somme de carrés</strong>：平方和
    - <strong>puissance \(n\)-ième</strong>：\(n\) 次幂
    - <strong>formule du binôme de Newton</strong>：牛顿二项式公式
    - <strong>polynôme annulateur</strong>：零化多项式
    - <strong>division euclidienne</strong>：欧几里得除法
    - <strong>reste</strong>：余式
    - <strong>matrice circulante</strong>：循环矩阵
    - <strong>commuter avec \(A\)</strong>：与 \(A\) 可交换
    - <strong>en déduire</strong>：由此推出
    - <strong>vérifier</strong>：验证

## Exercices supplémentaires <span class="heading-zh">补充习题</span>

### Exercice 7 <span class="heading-zh">练习 7</span>

<p class="exo-type">Ensemble commutatif　交换矩阵族</p>

Soit \(E\) l'ensemble des matrices de la forme
{: .fr-exo }

设 \(E\) 为下列形式的矩阵的集合：
{: .zh }

\[
A=\begin{pmatrix}
a&b&c\\
3c&a-3c&b\\
3b&3c-3b&a-3c
\end{pmatrix}
\quad\text{où } a,b,c\in\mathbb{R}.
\]

其中 \(a,b,c\in\mathbb{R}\)。
{: .zh }

Montrer que \(\forall A,B\in E,\ AB=BA\).
{: .fr-exo }

证明 \(\forall A,B\in E,\ AB=BA\)。
{: .zh }

!!! sol ""

    <strong>Solution.</strong> Posons

    <strong>解答。</strong>令
    {: .zh }

    \[
    N=\begin{pmatrix}0&1&0\\0&0&1\\3&-3&0\end{pmatrix}.
    \]

    Alors

    则
    {: .zh }

    \[
    N^2=\begin{pmatrix}0&0&1\\3&-3&0\\0&3&-3\end{pmatrix}.
    \]

    On vérifie que toute matrice \(A\in E\) s'écrit

    可验证 \(E\) 中每个矩阵 \(A\) 都写成
    {: .zh }

    \[
    A=aI_3+bN+cN^2.
    \]

    Ainsi, \(E\) est l'ensemble des polynômes en \(N\) de degré au plus \(2\) :

    因此 \(E\) 是 \(N\) 的次数至多 \(2\) 的多项式集合：
    {: .zh }

    \[
    E=\mathbb{R}[N]=\{P(N)\mid P\in\mathbb{R}[X],\ \deg P\leqslant2\}.
    \]

    Soient \(A=P(N)\) et \(B=Q(N)\) deux matrices de \(E\). Alors

    设 \(A=P(N)\) 与 \(B=Q(N)\) 为 \(E\) 中两个矩阵。则
    {: .zh }

    \[
    AB=P(N)Q(N)=Q(N)P(N)=BA.
    \]

    Donc

    因此
    {: .zh }

    \[
    \boxed{\forall A,B\in E,\qquad AB=BA.}
    \]

### Exercice 8 <span class="heading-zh">练习 8</span>

<p class="exo-type">Matrice nilpotente　幂零矩阵</p>

1. On considère la matrice
    {: .fr-exo }

    考虑矩阵
    {: .zh }

    \[
    M=\begin{pmatrix}
    0&m_{1,2}&\cdots&m_{1,n}\\
    \vdots&0&\ddots&\vdots\\
    \vdots&&\ddots&m_{n-1,n}\\
    0&\cdots&\cdots&0
    \end{pmatrix}\in\mathcal{M}_n(\mathbb{R}).
    \]

    Montrer que \(M\) est nilpotente, c'est-à-dire que \(M^n=0_n\). (On pourra calculer \(M^pe_i\) pour \(e_i\) le vecteur colonne ayant un 1 à la \(i\)-ème ligne et des zéros ailleurs, pour \(1\leqslant i\leqslant n\) et \(1\leqslant p\leqslant n\).)
    {: .fr-exo }

    证明 \(M\) 是幂零的，即 \(M^n=0_n\)。（可以计算 \(M^pe_i\)，其中 \(e_i\) 是第 \(i\) 行为 1、其余为零的列向量，\(1\leqslant i\leqslant n\)，\(1\leqslant p\leqslant n\)。）
    {: .zh }

    !!! sol ""

        <strong>Solution.</strong> Pour \(1\leqslant i\leqslant n\), la colonne \(i\) de \(M\) ne contient que des coefficients nuls à partir de la ligne \(i\) : en effet, \(M\) est strictement triangulaire supérieure. Ainsi,

        <strong>解答。</strong>对 \(1\leqslant i\leqslant n\)，\(M\) 的第 \(i\) 列从第 \(i\) 行起全为零：事实上 \(M\) 是严格上三角矩阵。因此
        {: .zh }

        \[
        Me_i\in\operatorname{Vect}(e_1,\dots,e_{i-1}),
        \]

        avec \(Me_1=0\). Plus généralement, pour tout \(p\geqslant1\),

        且 \(Me_1=0\)。更一般地，对一切 \(p\geqslant1\)，
        {: .zh }

        \[
        M^pe_i\in\operatorname{Vect}(e_1,\dots,e_{i-p})
        \]

        si \(i>p\), et

        若 \(i>p\)；且
        {: .zh }

        \[
        M^pe_i=0
        \]

        si \(p\geqslant i\). En particulier, pour \(p=n\), on a \(M^ne_i=0\) pour tout \(i=1,\dots,n\). Les vecteurs \(e_1,\dots,e_n\) formant une base, on en déduit

        若 \(p\geqslant i\)。特别地，取 \(p=n\)，对一切 \(i=1,\dots,n\) 有 \(M^ne_i=0\)。由于 \(e_1,\dots,e_n\) 构成一组基，推出
        {: .zh }

        \[
        \boxed{M^n=0_n.}
        \]

2. Soit \(M=\begin{pmatrix}3&1&0\\0&3&2\\0&0&3\end{pmatrix}\in\mathcal{M}_3(\mathbb{R})\). Pour tout entier \(p\geqslant1\), calculer \(M^p\).
    {: .fr-exo }

    设 \(M=\begin{pmatrix}3&1&0\\0&3&2\\0&0&3\end{pmatrix}\in\mathcal{M}_3(\mathbb{R})\)。对一切整数 \(p\geqslant1\)，计算 \(M^p\)。
    {: .zh }

    !!! sol ""

        <strong>Solution.</strong> On écrit

        <strong>解答。</strong>写成
        {: .zh }

        \[
        M=3I_3+N,\qquad N=\begin{pmatrix}0&1&0\\0&0&2\\0&0&0\end{pmatrix}.
        \]

        On a

        有
        {: .zh }

        \[
        N^2=\begin{pmatrix}0&0&2\\0&0&0\\0&0&0\end{pmatrix},\qquad N^3=0.
        \]

        Comme \(I_3\) et \(N\) commutent, la formule du binôme donne, pour \(p\geqslant1\),

        由于 \(I_3\) 与 \(N\) 可交换，二项式公式给出，对 \(p\geqslant1\)，
        {: .zh }

        \[
        M^p=(3I_3+N)^p=3^pI_3+p3^{p-1}N+\binom{p}{2}3^{p-2}N^2.
        \]

        Donc

        因此
        {: .zh }

        \[
        \boxed{M^p=
        \begin{pmatrix}
        3^p&p3^{p-1}&p(p-1)3^{p-2}\\
        0&3^p&2p3^{p-1}\\
        0&0&3^p
        \end{pmatrix}\qquad(p\geqslant1),}
        \]

        avec la convention que le coefficient en haut à droite vaut \(0\) pour \(p=1\).

        其中约定右上角系数在 \(p=1\) 时为 \(0\)。
        {: .zh }

!!! warning "Vocabulaire clé<br><span class='zh-title'>重点词汇</span>"

    - <strong>sous-algèbre commutative</strong>：交换子代数
    - <strong>stable par produit</strong>：对乘法封闭
    - <strong>polynôme en \(N\)</strong>：\(N\) 的多项式
    - <strong>matrice triangulaire supérieure stricte</strong>：严格上三角矩阵
    - <strong>vecteur colonne</strong>：列向量
    - <strong>base canonique</strong>：标准基
    - <strong>sous-espace vectoriel engendré</strong>：生成的（子）空间
    - <strong>combinaison linéaire</strong>：线性组合
    - <strong>récurrence</strong>：递推
    - <strong>indice de nilpotence</strong>：幂零指数
    - <strong>c'est-à-dire</strong>：即
    - <strong>on vérifie que</strong>：可以验证
    - <strong>pour tout entier \(p\geqslant1\)</strong>：对一切整数 \(p\geqslant1\)
