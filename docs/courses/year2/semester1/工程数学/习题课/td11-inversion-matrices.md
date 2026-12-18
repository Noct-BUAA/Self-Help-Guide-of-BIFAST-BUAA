---
title: TD11 矩阵求逆解答
comments: true
---

# 第 11 次习题课　矩阵求逆

<div class="lecture-hero">
<p class="lecture-hero__fr">TD n°11 — Inversion de matrices</p>
<p class="lecture-badge">CORRIGÉ · 参考解答</p>
<p class="lecture-hero__meta">中法对照讲义 · 由 LaTeX 源文件渲染</p>
</div>

!!! info "阅读说明"

    每段先列法语原文；其下缩进、带深蓝竖条的小字号段落为中文翻译，仅作阅读辅助，以法语原文为准；居中公式由法、中两段共用，只排版一次。「解答」框为参考答案，其中方框内为最终结果。

## Exercices à préparer <span class="heading-zh">预备习题</span>

### Exercice 1 <span class="heading-zh">练习 1</span>

<p class="exo-type">Inversion　求逆矩阵</p>

Déterminer si chacune des matrices suivantes est inversible. Si oui, calculer son inverse.
{: .fr-exo }

判断下列各矩阵是否可逆；若可逆，求其逆矩阵。
{: .zh }

\[
\begin{array}{ccc}
\text{(a)}\ \begin{pmatrix}
-1&0&2\\
0&0&1\\
0&-1&1
\end{pmatrix}
&
\text{(b)}\ \begin{pmatrix}
3&2&-1\\
0&1&-2\\
-1&-1&1
\end{pmatrix}
&
\text{(c)}\ \begin{pmatrix}
1&-1&0\\
1&2&1\\
1&1&0
\end{pmatrix}
\end{array}
\]

!!! sol ""

    <strong>Solution.</strong>
    {: .fr-exo }

    <strong>解答。</strong>
    {: .zh }

    (a) On écrit \([A\mid I_3]\) et on échelonne :
    {: .fr-exo }

    (a) 写出增广矩阵 \([A\mid I_3]\) 并作阶梯化：
    {: .zh }

    \[
    \left(\begin{array}{ccc|ccc}
    -1&0&2&1&0&0\\
    0&0&1&0&1&0\\
    0&-1&1&0&0&1
    \end{array}\right)
    \quad\begin{array}{l}L_1\leftarrow -L_1\end{array}
    \]

    \[
    \left(\begin{array}{ccc|ccc}
    \boxed{1}&0&-2&-1&0&0\\
    0&0&1&0&1&0\\
    0&-1&1&0&0&1
    \end{array}\right)
    \quad\begin{array}{l}\phantom{L}\\ L_2\leftrightarrow L_3\\ L_3\leftrightarrow L_2\end{array}
    \]

    \[
    \left(\begin{array}{ccc|ccc}
    \boxed{1}&0&-2&-1&0&0\\
    0&-1&1&0&0&1\\
    0&0&1&0&1&0
    \end{array}\right)
    \quad\begin{array}{l}\phantom{L}\\ L_2\leftarrow -L_2\\ \phantom{L}\end{array}
    \]

    \[
    \left(\begin{array}{ccc|ccc}
    \boxed{1}&0&-2&-1&0&0\\
    0&\boxed{1}&-1&0&0&-1\\
    0&0&1&0&1&0
    \end{array}\right)
    \quad\begin{array}{l}L_1\leftarrow L_1+2L_3\\ L_2\leftarrow L_2+L_3\\ \phantom{L}\end{array}
    \]

    \[
    \left(\begin{array}{ccc|ccc}
    \boxed{1}&0&0&-1&2&0\\
    0&\boxed{1}&0&0&1&-1\\
    0&0&\boxed{1}&0&1&0
    \end{array}\right).
    \]

    La matrice de rang maximal est donc inversible et
    {: .fr-exo }

    该矩阵满秩，因此可逆，且
    {: .zh }

    \[
    \boxed{
    \begin{pmatrix}
    -1&0&2\\
    0&0&1\\
    0&-1&1
    \end{pmatrix}^{-1}
    =
    \begin{pmatrix}
    -1&2&0\\
    0&1&-1\\
    0&1&0
    \end{pmatrix}.}
    \]

    (b) On écrit
    {: .fr-exo }

    (b) 写出
    {: .zh }

    \[
    \left(\begin{array}{ccc|ccc}
    3&2&-1&1&0&0\\
    0&1&-2&0&1&0\\
    -1&-1&1&0&0&1
    \end{array}\right)
    \quad\begin{array}{l}L_1\leftrightarrow L_3\\ \phantom{L}\\ L_3\leftrightarrow L_1\end{array}
    \]

    puis
    {: .fr-exo }

    然后
    {: .zh }

    \[
    \left(\begin{array}{ccc|ccc}
    \boxed{1}&1&-1&0&0&-1\\
    0&1&-2&0&1&0\\
    3&2&-1&1&0&0
    \end{array}\right)
    \quad\begin{array}{l}\phantom{L}\\ \phantom{L}\\ L_3\leftarrow L_3-3L_1\end{array}
    \]

    \[
    \left(\begin{array}{ccc|ccc}
    \boxed{1}&1&-1&0&0&-1\\
    0&\boxed{1}&-2&0&1&0\\
    0&-1&2&1&0&3
    \end{array}\right)
    \quad\begin{array}{l}\phantom{L}\\ \phantom{L}\\ L_3\leftarrow L_3+L_2\end{array}
    \]

    \[
    \left(\begin{array}{ccc|ccc}
    \boxed{1}&1&-1&0&0&-1\\
    0&\boxed{1}&-2&0&1&0\\
    0&0&0&1&1&3
    \end{array}\right).
    \]

    La dernière ligne de la partie gauche est nulle : la matrice n'est pas de rang 3, donc elle n'est pas inversible.
    {: .fr-exo }

    左半部分最后一行全为零：该矩阵的秩不是 3，因此不可逆。
    {: .zh }

    \[
    \boxed{\text{La matrice (b) n'est pas inversible.}}
    \]

    矩阵 (b) 不可逆。
    {: .zh }

    (c\) On écrit
    {: .fr-exo }

    (c\) 写出
    {: .zh }

    \[
    \left(\begin{array}{ccc|ccc}
    1&-1&0&1&0&0\\
    1&2&1&0&1&0\\
    1&1&0&0&0&1
    \end{array}\right)
    \quad\begin{array}{l}\phantom{L}\\ L_2\leftarrow L_2-L_1\\ L_3\leftarrow L_3-L_1\end{array}
    \]

    \[
    \left(\begin{array}{ccc|ccc}
    \boxed{1}&-1&0&1&0&0\\
    0&3&1&-1&1&0\\
    0&2&0&-1&0&1
    \end{array}\right)
    \quad\begin{array}{l}\phantom{L}\\ L_2\leftrightarrow L_3\\ L_3\leftrightarrow L_2\end{array}
    \]

    \[
    \left(\begin{array}{ccc|ccc}
    \boxed{1}&-1&0&1&0&0\\
    0&2&0&-1&0&1\\
    0&3&1&-1&1&0
    \end{array}\right)
    \quad\begin{array}{l}\phantom{L}\\ L_2\leftarrow \frac12 L_2\\ \phantom{L}\end{array}
    \]

    \[
    \left(\begin{array}{ccc|ccc}
    \boxed{1}&-1&0&1&0&0\\
    0&\boxed{1}&0&-\frac12&0&\frac12\\
    0&3&1&-1&1&0
    \end{array}\right)
    \quad\begin{array}{l}L_1\leftarrow L_1+L_2\\ \phantom{L}\\ L_3\leftarrow L_3-3L_2\end{array}
    \]

    \[
    \left(\begin{array}{ccc|ccc}
    \boxed{1}&0&0&\frac12&0&\frac12\\
    0&\boxed{1}&0&-\frac12&0&\frac12\\
    0&0&\boxed{1}&\frac12&1&-\frac32
    \end{array}\right).
    \]

    Donc la matrice, de rang maximal, est inversible et
    {: .fr-exo }

    因此该矩阵满秩、可逆，且
    {: .zh }

    \[
    \boxed{
    \begin{pmatrix}
    1&-1&0\\
    1&2&1\\
    1&1&0
    \end{pmatrix}^{-1}
    =
    \frac12
    \begin{pmatrix}
    1&0&1\\
    -1&0&1\\
    1&2&-3
    \end{pmatrix}.}
    \]

### Exercice 2 <span class="heading-zh">练习 2</span>

<p class="exo-type">Vandermonde et j　范德蒙德矩阵与 j</p>

Soient \(a,b,c\in\mathbb{C}\). On veut résoudre le système d'équations
{: .fr-exo }

设 \(a,b,c\in\mathbb{C}\)。求解方程组
{: .zh }

\[
\begin{cases}
x+y+z=a\\
x+jy+j^2z=b\\
x+j^2y+jz=c
\end{cases}
\]

où \(j=e^{2i\pi/3}\) vérifie \(1+j+j^2=0\).
{: .fr-exo }

其中 \(j=e^{2i\pi/3}\) 满足 \(1+j+j^2=0\)。
{: .zh }

1. Écrire le système sous la forme matricielle \(VX=Y\).
    {: .fr-exo }

    把方程组写成矩阵形式 \(VX=Y\)。
    {: .zh }

    !!! sol ""

        <strong>Solution.</strong> On pose
        {: .fr-exo }

        <strong>解答。</strong>令
        {: .zh }

        \[
        V=\begin{pmatrix}
        1&1&1\\
        1&j&j^2\\
        1&j^2&j
        \end{pmatrix},\qquad
        X=\begin{pmatrix}x\\y\\z\end{pmatrix},\qquad
        Y=\begin{pmatrix}a\\b\\c\end{pmatrix},
        \]

        alors le système équivaut à
        {: .fr-exo }

        则方程组等价于
        {: .zh }

        \[
        \boxed{VX=Y.}
        \]

2. Calculer \(V^2\).
    {: .fr-exo }

    计算 \(V^2\)。
    {: .zh }

    !!! sol ""

        <strong>Solution.</strong> En utilisant \(1+j+j^2=0\) et \(j^3=1\), on obtient
        {: .fr-exo }

        <strong>解答。</strong>利用 \(1+j+j^2=0\) 与 \(j^3=1\)，得
        {: .zh }

        \[
        V^2=\begin{pmatrix}
        3&0&0\\
        0&0&3\\
        0&3&0
        \end{pmatrix}=3P,\qquad
        P=\begin{pmatrix}
        1&0&0\\
        0&0&1\\
        0&1&0
        \end{pmatrix}.
        \]

        Donc
        {: .fr-exo }

        因此
        {: .zh }

        \[
        \boxed{V^2=\begin{pmatrix}
        3&0&0\\
        0&0&3\\
        0&3&0
        \end{pmatrix}.}
        \]

3. En déduire que \(V\) est inversible et déterminer \(V^{-1}\).
    {: .fr-exo }

    由此推出 \(V\) 可逆，并求 \(V^{-1}\)。
    {: .zh }

    !!! sol ""

        <strong>Solution.</strong> On a \(P^2=I_3\) et \(V^2=3P\). Donc
        {: .fr-exo }

        <strong>解答。</strong>有 \(P^2=I_3\) 且 \(V^2=3P\)。因此
        {: .zh }

        \[
        V\left(\frac13VP\right)=I_3.
        \]

        Ainsi \(V\) est inversible et
        {: .fr-exo }

        故 \(V\) 可逆，且
        {: .zh }

        \[
        V^{-1}=\frac13VP=\frac13\begin{pmatrix}
        1&1&1\\
        1&j^2&j\\
        1&j&j^2
        \end{pmatrix}.
        \]

        Donc
        {: .fr-exo }

        因此
        {: .zh }

        \[
        \boxed{V^{-1}=\frac13\begin{pmatrix}
        1&1&1\\
        1&j^2&j\\
        1&j&j^2
        \end{pmatrix}.}
        \]

4. Résoudre le système linéaire.
    {: .fr-exo }

    解该线性方程组。
    {: .zh }

    !!! sol ""

        <strong>Solution.</strong> On a \(X=V^{-1}Y\). Donc
        {: .fr-exo }

        <strong>解答。</strong>有 \(X=V^{-1}Y\)。因此
        {: .zh }

        \[
        \boxed{
        x=\frac{a+b+c}{3},\qquad
        y=\frac{a+j^2b+jc}{3},\qquad
        z=\frac{a+jb+j^2c}{3}.}
        \]

### Exercice 3 <span class="heading-zh">练习 3</span>

<p class="exo-type">Matrice complexe　复矩阵</p>

Inverser la matrice complexe suivante :
{: .fr-exo }

求下列复矩阵的逆：
{: .zh }

\[
\begin{pmatrix}
1&i&-i\\
-i&1&i\\
i&-i&1
\end{pmatrix}
\]

!!! sol ""

    <strong>Solution.</strong> On écrit \([A\mid I_3]\) et on échelonne :
    {: .fr-exo }

    <strong>解答。</strong>写出 \([A\mid I_3]\) 并作阶梯化：
    {: .zh }

    \[
    \left(\begin{array}{ccc|ccc}
    1&i&-i&1&0&0\\
    -i&1&i&0&1&0\\
    i&-i&1&0&0&1
    \end{array}\right)
    \quad\begin{array}{l}\phantom{L}\\ L_2\leftarrow L_2+iL_1\\ L_3\leftarrow L_3-iL_1\end{array}
    \]

    \[
    \left(\begin{array}{ccc|ccc}
    \boxed{1}&i&-i&1&0&0\\
    0&0&1+i&i&1&0\\
    0&1-i&0&-i&0&1
    \end{array}\right)
    \quad\begin{array}{l}\phantom{L}\\ L_2\leftrightarrow L_3\\ L_3\leftrightarrow L_2\end{array}
    \]

    \[
    \left(\begin{array}{ccc|ccc}
    \boxed{1}&i&-i&1&0&0\\
    0&1-i&0&-i&0&1\\
    0&0&1+i&i&1&0
    \end{array}\right)
    \quad\begin{array}{l}\phantom{L}\\ L_2\leftarrow \frac{1+i}{2}L_2\\ L_3\leftarrow \frac{1-i}{2}L_3\end{array}
    \]

    \[
    \left(\begin{array}{ccc|ccc}
    \boxed{1}&i&-i&1&0&0\\
    0&\boxed{1}&0&\frac{1-i}{2}&0&\frac{1+i}{2}\\
    0&0&\boxed{1}&\frac{1+i}{2}&\frac{1-i}{2}&0
    \end{array}\right)
    \quad\begin{array}{l}L_1\leftarrow L_1-iL_2+iL_3\\ \phantom{L}\\ \phantom{L}\end{array}
    \]

    \[
    \left(\begin{array}{ccc|ccc}
    \boxed{1}&0&0&0&\frac{1+i}{2}&\frac{1-i}{2}\\
    0&\boxed{1}&0&\frac{1-i}{2}&0&\frac{1+i}{2}\\
    0&0&\boxed{1}&\frac{1+i}{2}&\frac{1-i}{2}&0
    \end{array}\right).
    \]

    Donc \(A\), de rang maximal, est inversible et
    {: .fr-exo }

    因此 \(A\) 满秩、可逆，且
    {: .zh }

    \[
    \boxed{
    A^{-1}=\frac12\begin{pmatrix}
    0&1+i&1-i\\
    1-i&0&1+i\\
    1+i&1-i&0
    \end{pmatrix}.}
    \]

### Exercice 4 <span class="heading-zh">练习 4</span>

<p class="exo-type">Matrice à paramètres　含参数矩阵</p>

Soit \((a,b,c)\in\mathbb{R}^3\), on considère la matrice
{: .fr-exo }

设 \((a,b,c)\in\mathbb{R}^3\)，考虑矩阵
{: .zh }

\[
M=\begin{pmatrix}
1+a&1&1\\
1&1+b&1\\
1&1&1+c
\end{pmatrix}
\]

1. Trouver une condition nécessaire et suffisante sous laquelle la matrice \(M\) est inversible.
    {: .fr-exo }

    求矩阵 \(M\) 可逆的充分必要条件。
    {: .zh }

    !!! sol ""

        <strong>Solution.</strong> On écrit \([M\mid I_3]\) et on échelonne :
        {: .fr-exo }

        <strong>解答。</strong>写出 \([M\mid I_3]\) 并作阶梯化：
        {: .zh }

        \[
        \left(\begin{array}{ccc|ccc}
        1+a&1&1&1&0&0\\
        1&1+b&1&0&1&0\\
        1&1&1+c&0&0&1
        \end{array}\right)
        \quad\begin{array}{l}L_1\leftrightarrow L_3\\ \phantom{L}\\ L_3\leftrightarrow L_1\end{array}
        \]

        \[
        \left(\begin{array}{ccc|ccc}
        \boxed{1}&1&1+c&0&0&1\\
        1&1+b&1&0&1&0\\
        1+a&1&1&1&0&0
        \end{array}\right)
        \quad\begin{array}{l}\phantom{L}\\ L_2\leftarrow L_2-L_1\\ L_3\leftarrow L_3-(1+a)L_1\end{array}
        \]

        \[
        \left(\begin{array}{ccc|ccc}
        \boxed{1}&1&1+c&0&0&1\\
        0&b&-c&0&1&-1\\
        0&-a&-(a+c+ac)&1&0&-(1+a)
        \end{array}\right)
        \quad\begin{array}{l}\phantom{L}\\ \phantom{L}\\ L_3\leftarrow bL_3+aL_2\end{array}
        \]

        Si \(b\neq0\),
        {: .fr-exo }

        若 \(b\neq0\)，
        {: .zh }

        \[
        \left(\begin{array}{ccc|ccc}
        \boxed{1}&1&1+c&0&0&1\\
        0&\boxed{b}&-c&0&1&-1\\
        0&0&-\Delta&b&a&-b(1+a)-a
        \end{array}\right).
        \]

        avec
        {: .fr-exo }

        其中
        {: .zh }

        \[
        \Delta=abc+ab+ac+bc.
        \]

        Si \(b\neq0\), les pivots sont \(1\), \(b\), \(-\Delta\). La matrice est inversible si et seulement si \(\Delta\neq0\).
        {: .fr-exo }

        若 \(b\neq0\)，主元为 \(1\)、\(b\)、\(-\Delta\)。矩阵可逆当且仅当 \(\Delta\neq0\)。
        {: .zh }

        Si \(b=0\), le même échelonnage (en échangeant \(L_2\) et \(L_3\)) conduit aux pivots \(1\), \(-a\), \(-c\), et la condition est encore \(ac\neq0\), c'est-à-dire \(\Delta\neq0\).
        {: .fr-exo }

        若 \(b=0\)，同样的阶梯化（交换 \(L_2\) 与 \(L_3\)）给出主元 \(1\)、\(-a\)、\(-c\)，条件仍为 \(ac\neq0\)，即 \(\Delta\neq0\)。
        {: .zh }

        Finalement,
        {: .fr-exo }

        综上，
        {: .zh }

        \[
        \boxed{M\ \text{est inversible}\Longleftrightarrow \Delta=abc+ab+ac+bc\neq0.}
        \]

2. On suppose que cette condition est vérifiée.
    {: .fr-exo }

    假设该条件成立。
    {: .zh }

    1. Résoudre le système linéaire
        {: .fr-exo }

        解线性方程组
        {: .zh }

        \[
        M\begin{pmatrix}x\\y\\z\end{pmatrix}=\begin{pmatrix}1\\0\\0\end{pmatrix}
        \]

        !!! sol ""

            <strong>Solution.</strong> On échelonne le système avec membre de droite
            {: .fr-exo }

            <strong>解答。</strong>对带右端项的方程组作阶梯化
            {: .zh }

            \[
            \left(\begin{array}{ccc|c}
            1+a&1&1&1\\
            1&1+b&1&0\\
            1&1&1+c&0
            \end{array}\right)
            \]

            avec les mêmes opérations que ci-dessus. On obtient
            {: .fr-exo }

            采用与上面相同的运算。得到
            {: .zh }

            \[
            \boxed{x=\frac{b+c+bc}{\Delta},\qquad y=-\frac{c}{\Delta},\qquad z=-\frac{b}{\Delta}.}
            \]

    2. En déduire \(M^{-1}\).
        {: .fr-exo }

        由此求 \(M^{-1}\)。
        {: .zh }

        !!! sol ""

            <strong>Solution.</strong> La première colonne de \(M^{-1}\) est la solution du système \(MX=e_1\), c'est-à-dire
            {: .fr-exo }

            <strong>解答。</strong>\(M^{-1}\) 的第一列是方程组 \(MX=e_1\) 的解，即
            {: .zh }

            \[
            \frac{1}{\Delta}
            \begin{pmatrix}
            b+c+bc\\
            -c\\
            -b
            \end{pmatrix}.
            \]

            Par symétrie de \(M\) sous les permutations de \((a,b,c)\), on obtient les deuxième et troisième colonnes :
            {: .fr-exo }

            由 \(M\) 在 \((a,b,c)\) 置换下的对称性，得到第二、第三列：
            {: .zh }

            \[
            \boxed{
            M^{-1}=\frac{1}{\Delta}
            \begin{pmatrix}
            b+c+bc&-c&-b\\
            -c&a+c+ac&-a\\
            -b&-a&a+b+ab
            \end{pmatrix}.}
            \]

### Exercice 5 <span class="heading-zh">练习 5</span>

<p class="exo-type">Matrice 4×4　4×4 矩阵</p>

Inverser la matrice suivante :
{: .fr-exo }

求下列矩阵的逆：
{: .zh }

\[
A=\begin{pmatrix}
1&1&1&1\\
1&2&3&4\\
1&3&6&10\\
1&4&10&20
\end{pmatrix}
\]

!!! sol ""

    <strong>Solution.</strong> On écrit \([A\mid I_4]\) et on échelonne :
    {: .fr-exo }

    <strong>解答。</strong>写出 \([A\mid I_4]\) 并作阶梯化：
    {: .zh }

    \[
    \left(\begin{array}{cccc|cccc}
    1&1&1&1&1&0&0&0\\
    1&2&3&4&0&1&0&0\\
    1&3&6&10&0&0&1&0\\
    1&4&10&20&0&0&0&1
    \end{array}\right)
    \quad\begin{array}{l}\phantom{L}\\ L_2\leftarrow L_2-L_1\\ L_3\leftarrow L_3-L_1\\ L_4\leftarrow L_4-L_1\end{array}
    \]

    \[
    \left(\begin{array}{cccc|cccc}
    \boxed{1}&1&1&1&1&0&0&0\\
    0&1&2&3&-1&1&0&0\\
    0&2&5&9&-1&0&1&0\\
    0&3&9&19&-1&0&0&1
    \end{array}\right)
    \quad\begin{array}{l}\phantom{L}\\ \phantom{L}\\ L_3\leftarrow L_3-2L_2\\ L_4\leftarrow L_4-3L_2\end{array}
    \]

    \[
    \left(\begin{array}{cccc|cccc}
    \boxed{1}&1&1&1&1&0&0&0\\
    0&\boxed{1}&2&3&-1&1&0&0\\
    0&0&1&3&1&-2&1&0\\
    0&0&3&10&2&-3&0&1
    \end{array}\right)
    \quad\begin{array}{l}\phantom{L}\\ \phantom{L}\\ \phantom{L}\\ L_4\leftarrow L_4-3L_3\end{array}
    \]

    \[
    \left(\begin{array}{cccc|cccc}
    \boxed{1}&1&1&1&1&0&0&0\\
    0&\boxed{1}&2&3&-1&1&0&0\\
    0&0&\boxed{1}&3&1&-2&1&0\\
    0&0&0&\boxed{1}&-1&3&-3&1
    \end{array}\right)
    \quad\begin{array}{l}\phantom{L}\\ \phantom{L}\\ L_3\leftarrow L_3-3L_4\\ \phantom{L}\end{array}
    \]

    On remonte ensuite pour éliminer les coefficients au-dessus de la diagonale :
    {: .fr-exo }

    然后回代，消去对角线以上的元素：
    {: .zh }

    \[
    \left(\begin{array}{cccc|cccc}
    1&1&1&1&1&0&0&0\\
    0&1&2&3&-1&1&0&0\\
    0&0&1&0&4&-11&10&-3\\
    0&0&0&1&-1&3&-3&1
    \end{array}\right)
    \quad\begin{array}{l}\phantom{L}\\ L_2\leftarrow L_2-2L_3-3L_4\\ \phantom{L}\\ \phantom{L}\end{array}
    \]

    \[
    \left(\begin{array}{cccc|cccc}
    1&1&1&1&1&0&0&0\\
    0&1&0&0&-6&14&-11&3\\
    0&0&1&0&4&-11&10&-3\\
    0&0&0&1&-1&3&-3&1
    \end{array}\right)
    \quad\begin{array}{l}L_1\leftarrow L_1-L_2-L_3-L_4\\ \phantom{L}\\ \phantom{L}\\ \phantom{L}\end{array}
    \]

    \[
    \left(\begin{array}{cccc|cccc}
    \boxed{1}&0&0&0&4&-6&4&-1\\
    0&\boxed{1}&0&0&-6&14&-11&3\\
    0&0&\boxed{1}&0&4&-11&10&-3\\
    0&0&0&\boxed{1}&-1&3&-3&1
    \end{array}\right).
    \]

    Donc \(A\), de rang maximal, est inversible et
    {: .fr-exo }

    因此 \(A\) 满秩、可逆，且
    {: .zh }

    \[
    \boxed{
    A^{-1}=\begin{pmatrix}
    4&-6&4&-1\\
    -6&14&-11&3\\
    4&-11&10&-3\\
    -1&3&-3&1
    \end{pmatrix}.}
    \]

### Exercice 6 <span class="heading-zh">练习 6</span>

<p class="exo-type">Système à paramètres　含参数方程组</p>

Résoudre en discutant selon les valeurs de \(a\) et de \(b\) :
{: .fr-exo }

讨论 \(a\) 与 \(b\) 的取值并求解：
{: .zh }

\[
\begin{cases}
ax+2z=2\\
5x+2y=1\\
x-2y+bz=3
\end{cases}
\]

!!! sol ""

    <strong>Solution.</strong> On écrit la matrice avec membre de droite du système et on échelonne :
    {: .fr-exo }

    <strong>解答。</strong>写出方程组的增广矩阵并作阶梯化：
    {: .zh }

    \[
    \left(\begin{array}{ccc|c}
    a&0&2&2\\
    5&2&0&1\\
    1&-2&b&3
    \end{array}\right)
    \quad\begin{array}{l}L_1\leftrightarrow L_3\\ \phantom{L}\\ L_3\leftrightarrow L_1\end{array}
    \]

    \[
    \left(\begin{array}{ccc|c}
    \boxed{1}&-2&b&3\\
    5&2&0&1\\
    a&0&2&2
    \end{array}\right)
    \quad\begin{array}{l}\phantom{L}\\ L_2\leftarrow L_2-5L_1\\ L_3\leftarrow L_3-aL_1\end{array}
    \]

    \[
    \left(\begin{array}{ccc|c}
    \boxed{1}&-2&b&3\\
    0&12&-5b&-14\\
    0&2a&2-ab&2-3a
    \end{array}\right)
    \quad\begin{array}{l}\phantom{L}\\ \phantom{L}\\ L_3\leftarrow 6L_3-aL_2\end{array}
    \]

    \[
    \left(\begin{array}{ccc|c}
    \boxed{1}&-2&b&3\\
    0&\boxed{12}&-5b&-14\\
    0&0&12-ab&12-4a
    \end{array}\right).
    \]

    <strong>Si \(ab\neq12\).</strong> Le dernier pivot \(12-ab\) est non nul. Le système admet une unique solution :
    {: .fr-exo }

    <strong>若 \(ab\neq12\)。</strong>最后一个主元 \(12-ab\) 非零。方程组有唯一解：
    {: .zh }

    \[
    \boxed{
    x=\frac{2(4-b)}{12-ab},\qquad
    y=\frac{b(10-a)-28}{2(12-ab)},\qquad
    z=\frac{4(3-a)}{12-ab}.}
    \]

    <strong>Si \(ab=12\).</strong> La dernière ligne devient
    {: .fr-exo }

    <strong>若 \(ab=12\)。</strong>最后一行变为
    {: .zh }

    \[
    0=12-4a.
    \]

    Le système n'est compatible que si \(a=3\), ce qui impose \(b=4\). Pour \((a,b)=(3,4)\), le système admet une infinité de solutions :
    {: .fr-exo }

    方程组仅当 \(a=3\) 时相容，此时必有 \(b=4\)。对 \((a,b)=(3,4)\)，方程组有无穷多解：
    {: .zh }

    \[
    \boxed{
    \mathcal{S}=\left\{\left(t,\frac{1-5t}{2},\frac{2-3t}{2}\right)\ \middle|\ t\in\mathbb{R}\right\}.}
    \]

    Pour tous les autres couples \((a,b)\) tels que \(ab=12\), le système n'a pas de solution :
    {: .fr-exo }

    对其他一切满足 \(ab=12\) 的 \((a,b)\)，方程组无解：
    {: .zh }

    \[
    \boxed{\mathcal{S}=\varnothing.}
    \]

!!! warning "Vocabulaire clé<br><span class='zh-title'>重点词汇</span>"

    - <strong>inversible</strong>：可逆的
    - <strong>rang maximal</strong>：满秩
    - <strong>inverse</strong>：逆矩阵
    - <strong>écrire \([A\mid I_3]\)</strong>：写出增广矩阵 \([A\mid I_3]\)
    - <strong>échelonner</strong>：把矩阵化为阶梯形
    - <strong>pivot</strong>：主元
    - <strong>opération élémentaire</strong>：初等变换
    - <strong>remonter</strong>：回代
    - <strong>condition nécessaire et suffisante</strong>：充分必要条件
    - <strong>par symétrie</strong>：由对称性
    - <strong>permutation</strong>：置换
    - <strong>matrice complexe</strong>：复矩阵
    - <strong>compatible</strong>：相容
    - <strong>solution unique</strong>：唯一解
    - <strong>infinité de solutions</strong>：无穷多解
    - <strong>méthode du pivot de Gauss</strong>：高斯消元法

## Exercices supplémentaires <span class="heading-zh">补充习题</span>

### Exercice 7 <span class="heading-zh">练习 7</span>

<p class="exo-type">Solutions entières　整数解</p>

Résoudre et donner toutes les solutions entières :
{: .fr-exo }

求解并给出全部整数解：
{: .zh }

\[
\begin{cases}
6x+3y+2z+3t+4u=5\\
4x+2y+z+2t+3u=4\\
4x+2y+3z+2t+u=0\\
2x+y+7z+3t+2u=1
\end{cases}
\]

!!! sol ""

    <strong>Solution.</strong> On écrit la matrice avec membre de droite du système et on applique la méthode du pivot de Gauss :
    {: .fr-exo }

    <strong>解答。</strong>写出方程组的增广矩阵并应用高斯消元法：
    {: .zh }

    \[
    \left(\begin{array}{ccccc|c}
    6&3&2&3&4&5\\
    4&2&1&2&3&4\\
    4&2&3&2&1&0\\
    2&1&7&3&2&1
    \end{array}\right)
    \quad\begin{array}{l}L_1\leftrightarrow L_4\\ \phantom{L}\\ \phantom{L}\\ L_4\leftrightarrow L_1\end{array}
    \]

    \[
    \left(\begin{array}{ccccc|c}
    \boxed{2}&1&7&3&2&1\\
    4&2&1&2&3&4\\
    4&2&3&2&1&0\\
    6&3&2&3&4&5
    \end{array}\right)
    \quad\begin{array}{l}\phantom{L}\\ L_2\leftarrow L_2-2L_1\\ L_3\leftarrow L_3-2L_1\\ L_4\leftarrow L_4-3L_1\end{array}
    \]

    \[
    \left(\begin{array}{ccccc|c}
    \boxed{2}&1&7&3&2&1\\
    0&0&-13&-4&-1&2\\
    0&0&-11&-4&-3&-2\\
    0&0&-19&-6&-2&2
    \end{array}\right)
    \quad\begin{array}{l}\phantom{L}\\ \phantom{L}\\ L_3\leftarrow 13L_3-11L_2\\ L_4\leftarrow 13L_4-19L_2\end{array}
    \]

    \[
    \left(\begin{array}{ccccc|c}
    \boxed{2}&1&7&3&2&1\\
    0&0&\boxed{-13}&-4&-1&2\\
    0&0&0&-8&-28&-48\\
    0&0&0&-2&-7&-12
    \end{array}\right)
    \quad\begin{array}{l}\phantom{L}\\ \phantom{L}\\ \phantom{L}\\ L_4\leftarrow 4L_4-L_3\end{array}
    \]

    \[
    \left(\begin{array}{ccccc|c}
    \boxed{2}&1&7&3&2&1\\
    0&0&\boxed{-13}&-4&-1&2\\
    0&0&0&\boxed{-8}&-28&-48\\
    0&0&0&0&0&0
    \end{array}\right).
    \]

    On obtient donc le système échelonné équivalent :
    {: .fr-exo }

    于是得到等价的阶梯形方程组：
    {: .zh }

    \[
    \begin{cases}
    2x+y+7z+3t+2u=1,\\
    -13z-4t-u=2,\\
    -8t-28u=-48.
    \end{cases}
    \]

    La dernière équation se simplifie en
    {: .fr-exo }

    最后一个方程化简为
    {: .zh }

    \[
    2t+7u=12.
    \]

    Comme \(t,u\in\mathbb{Z}\), l'entier \(u\) est nécessairement pair. Posons
    {: .fr-exo }

    由于 \(t,u\in\mathbb{Z}\)，整数 \(u\) 必为偶数。令
    {: .zh }

    \[
    u=2k,\qquad k\in\mathbb{Z}.
    \]

    Alors
    {: .fr-exo }

    则
    {: .zh }

    \[
    2t=12-7u=12-14k,\qquad t=6-7k.
    \]

    De la deuxième équation,
    {: .fr-exo }

    由第二个方程，
    {: .zh }

    \[
    -13z=2+4t+u=2+4(6-7k)+2k=26-26k,
    \]

    donc
    {: .fr-exo }

    故
    {: .zh }

    \[
    z=2k-2.
    \]

    Enfin, la première équation donne
    {: .fr-exo }

    最后，第一个方程给出
    {: .zh }

    \[
    2x+y=1-7z-3t-2u=1-7(2k-2)-3(6-7k)-2(2k)=-3+3k.
    \]

    Ainsi,
    {: .fr-exo }

    于是，
    {: .zh }

    \[
    y=3k-3-2x.
    \]

    Les solutions entières sont donc
    {: .fr-exo }

    因此全部整数解为
    {: .zh }

    \[
    \boxed{\{(x,3k-3-2x,2k-2,6-7k,2k)\mid x\in\mathbb{Z},\ k\in\mathbb{Z}\}.}
    \]

!!! warning "Vocabulaire clé<br><span class='zh-title'>重点词汇</span>"

    - <strong>solutions entières</strong>：整数解
    - <strong>entier pair</strong>：偶数
    - <strong>se simplifier en</strong>：化简为
    - <strong>poser \(u=2k\)</strong>：令 \(u=2k\)
    - <strong>système échelonné</strong>：阶梯形方程组
    - <strong>équivalent</strong>：等价的
    - <strong>en appliquant la méthode du pivot de Gauss</strong>：应用高斯消元法
    - <strong>on obtient</strong>：得到
    - <strong>donc</strong>：故
    - <strong>enfin</strong>：最后
    - <strong>ainsi</strong>：于是
    - <strong>impose</strong>：迫使，推出
