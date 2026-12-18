---
title: TD10 矩阵的秩解答
comments: true
---

# 第 10 次习题课　矩阵的秩

<div class="lecture-hero">
<p class="lecture-hero__fr">TD n°10 — Rang des matrices</p>
<p class="lecture-badge">CORRIGÉ · 参考解答</p>
<p class="lecture-hero__meta">中法对照讲义 · 由 LaTeX 源文件渲染</p>
</div>

!!! info "阅读说明"

    每段先列法语原文；其下缩进、带深蓝竖条的小字号段落为中文翻译，仅作阅读辅助，以法语原文为准；居中公式由法、中两段共用，只排版一次。「解答」框为参考答案，其中方框内为最终结果。

## Exercices à préparer <span class="heading-zh">预备习题</span>

### Exercice 1 <span class="heading-zh">练习 1</span>

<p class="exo-type">Rang à déterminer　确定秩</p>

Déterminer le rang des matrices suivantes :
{: .fr-exo }

求下列矩阵的秩：
{: .zh }

\[
\begin{array}{ccc}
\text{(a)}\ \begin{pmatrix}
2&-3&-4\\
3&1&5\\
-1&0&-1\\
0&2&4
\end{pmatrix}
&
\text{(b)}\ \begin{pmatrix}
1&-2&-2&0\\
1&0&-2&2\\
1&2&2&-2\\
1&-3&-6&5
\end{pmatrix}
&
\text{(c)}\ \begin{pmatrix}
1&1&1&1&1\\
2&-1&3&1&-2\\
1&2&4&-1&5\\
3&9&11&-2&19
\end{pmatrix}
\end{array}
\]

!!! sol ""

    <strong>Solution.</strong>
    {: .fr-exo }

    <strong>解答。</strong>
    {: .zh }

    (a) On échelonne la matrice par la méthode du pivot de Gauss :
    {: .fr-exo }

    (a) 用高斯主元法把矩阵化为阶梯形：
    {: .zh }

    \[
    \begin{pmatrix}
    2&-3&-4\\
    3&1&5\\
    -1&0&-1\\
    0&2&4
    \end{pmatrix}
    \quad\begin{array}{l}L_1\leftrightarrow L_3\\ \phantom{L}\\ L_3\leftrightarrow L_1\\ \phantom{L}\end{array}
    \]

    \[
    \begin{pmatrix}
    \boxed{-1}&0&-1\\
    3&1&5\\
    2&-3&-4\\
    0&2&4
    \end{pmatrix}
    \quad\begin{array}{l}L_1\leftarrow -L_1\end{array}
    \]

    \[
    \begin{pmatrix}
    \boxed{1}&0&1\\
    3&1&5\\
    2&-3&-4\\
    0&2&4
    \end{pmatrix}
    \quad\begin{array}{l}\phantom{L}\\ L_2\leftarrow L_2-3L_1\\ L_3\leftarrow L_3-2L_1\\ \phantom{L}\end{array}
    \]

    \[
    \begin{pmatrix}
    \boxed{1}&0&1\\
    0&\boxed{1}&2\\
    0&-3&-6\\
    0&2&4
    \end{pmatrix}
    \quad\begin{array}{l}\phantom{L}\\ \phantom{L}\\ L_3\leftarrow L_3+3L_2\\ L_4\leftarrow L_4-2L_2\end{array}
    \]

    \[
    \begin{pmatrix}
    \boxed{1}&0&1\\
    0&\boxed{1}&2\\
    0&0&0\\
    0&0&0
    \end{pmatrix}.
    \]

    Il y a deux pivots, donc
    {: .fr-exo }

    共有两个主元，因此
    {: .zh }

    \[
    \boxed{\operatorname{rg}(A)=2.}
    \]

    (b) On échelonne :
    {: .fr-exo }

    (b) 作阶梯化：
    {: .zh }

    \[
    \begin{pmatrix}
    1&-2&-2&0\\
    1&0&-2&2\\
    1&2&2&-2\\
    1&-3&-6&5
    \end{pmatrix}
    \quad\begin{array}{l}\phantom{L}\\ L_2\leftarrow L_2-L_1\\ L_3\leftarrow L_3-L_1\\ L_4\leftarrow L_4-L_1\end{array}
    \]

    \[
    \begin{pmatrix}
    \boxed{1}&-2&-2&0\\
    0&2&0&2\\
    0&4&4&-2\\
    0&-1&-4&5
    \end{pmatrix}
    \quad\begin{array}{l}\phantom{L}\\ \phantom{L}\\ L_3\leftarrow L_3-2L_2\\ L_4\leftarrow 2L_4+L_2\end{array}
    \]

    \[
    \begin{pmatrix}
    \boxed{1}&-2&-2&0\\
    0&\boxed{2}&0&2\\
    0&0&4&-6\\
    0&0&-8&12
    \end{pmatrix}
    \quad\begin{array}{l}\phantom{L}\\ \phantom{L}\\ \phantom{L}\\ L_4\leftarrow L_4+2L_3\end{array}
    \]

    \[
    \begin{pmatrix}
    \boxed{1}&-2&-2&0\\
    0&\boxed{2}&0&2\\
    0&0&\boxed{4}&-6\\
    0&0&0&0
    \end{pmatrix}.
    \]

    Il y a trois pivots, donc
    {: .fr-exo }

    共有三个主元，因此
    {: .zh }

    \[
    \boxed{\operatorname{rg}(B)=3.}
    \]

    (c\) On échelonne :
    {: .fr-exo }

    (c\) 作阶梯化：
    {: .zh }

    \[
    \begin{pmatrix}
    1&1&1&1&1\\
    2&-1&3&1&-2\\
    1&2&4&-1&5\\
    3&9&11&-2&19
    \end{pmatrix}
    \quad\begin{array}{l}\phantom{L}\\ L_2\leftarrow L_2-2L_1\\ L_3\leftarrow L_3-L_1\\ L_4\leftarrow L_4-3L_1\end{array}
    \]

    \[
    \begin{pmatrix}
    \boxed{1}&1&1&1&1\\
    0&-3&1&-1&-4\\
    0&1&3&-2&4\\
    0&6&8&-5&16
    \end{pmatrix}
    \quad\begin{array}{l}\phantom{L}\\ L_2\leftrightarrow L_3\\ L_3\leftrightarrow L_2\\ \phantom{L}\end{array}
    \]

    \[
    \begin{pmatrix}
    \boxed{1}&1&1&1&1\\
    0&\boxed{1}&3&-2&4\\
    0&-3&1&-1&-4\\
    0&6&8&-5&16
    \end{pmatrix}
    \quad\begin{array}{l}\phantom{L}\\ \phantom{L}\\ L_3\leftarrow L_3+3L_2\\ L_4\leftarrow L_4-6L_2\end{array}
    \]

    \[
    \begin{pmatrix}
    \boxed{1}&1&1&1&1\\
    0&\boxed{1}&3&-2&4\\
    0&0&10&-7&8\\
    0&0&-10&7&-8
    \end{pmatrix}
    \quad\begin{array}{l}\phantom{L}\\ \phantom{L}\\ \phantom{L}\\ L_4\leftarrow L_4+L_3\end{array}
    \]

    \[
    \begin{pmatrix}
    \boxed{1}&1&1&1&1\\
    0&\boxed{1}&3&-2&4\\
    0&0&\boxed{10}&-7&8\\
    0&0&0&0&0
    \end{pmatrix}.
    \]

    Il y a trois pivots, donc
    {: .fr-exo }

    共有三个主元，因此
    {: .zh }

    \[
    \boxed{\operatorname{rg}(C)=3.}
    \]

### Exercice 2 <span class="heading-zh">练习 2</span>

<p class="exo-type">Matrice à paramètre　含参数矩阵</p>

Soient \(n\in\mathbb{N}^*\) et \(a\in\mathbb{C}\). On considère la matrice \(A=(a_{i,j})\in\mathcal{M}_n(\mathbb{C})\) définie par \(a_{i,j}=1\) si \(i=j\) et \(a_{i,j}=a\) si \(i\neq j\). Déterminer le rang de \(A\) en discutant suivant les valeurs de \(a\) et de \(n\).
{: .fr-exo }

设 \(n\in\mathbb{N}^*\)，\(a\in\mathbb{C}\)。考虑矩阵 \(A=(a_{i,j})\in\mathcal{M}_n(\mathbb{C})\)，其定义为：当 \(i=j\) 时 \(a_{i,j}=1\)，当 \(i\neq j\) 时 \(a_{i,j}=a\)。讨论 \(a\) 与 \(n\) 的取值，求 \(A\) 的秩。
{: .zh }

!!! sol ""

    <strong>Solution.</strong> On a \(A=(1-a)I_n+aJ_n\), où \(J_n\) est la matrice dont tous les coefficients valent \(1\).
    {: .fr-exo }

    <strong>解答。</strong>有 \(A=(1-a)I_n+aJ_n\)，其中 \(J_n\) 是所有元素都等于 \(1\) 的矩阵。
    {: .zh }

    <strong>Si \(n=1\).</strong> Alors \(A=(1)\), donc \(\operatorname{rg}(A)=1\) pour tout \(a\).
    {: .fr-exo }

    <strong>若 \(n=1\)。</strong>则 \(A=(1)\)，故对一切 \(a\) 有 \(\operatorname{rg}(A)=1\)。
    {: .zh }

    <strong>Si \(n\geqslant2\).</strong> On effectue les opérations élémentaires sur les lignes
    {: .fr-exo }

    <strong>若 \(n\geqslant2\)。</strong>对行作初等变换
    {: .zh }

    \[
    L_k\leftarrow L_k-L_1\qquad (k=2,\dots,n).
    \]

    On obtient
    {: .fr-exo }

    得到
    {: .zh }

    \[
    \begin{pmatrix}
    1&a&a&\cdots&a\\
    a-1&1-a&0&\cdots&0\\
    a-1&0&1-a&\cdots&0\\
    \vdots&&&\ddots&\vdots\\
    a-1&0&0&\cdots&1-a
    \end{pmatrix}.
    \]

    On effectue ensuite l'opération élémentaire sur les colonnes
    {: .fr-exo }

    接着对列作初等变换
    {: .zh }

    \[
    C_1\leftarrow C_1+C_2+\cdots+C_n.
    \]

    Les coefficients de la première colonne deviennent :
    {: .fr-exo }

    第一列的元素变为：
    {: .zh }

    \[
    \begin{cases}
    1+(n-1)a & \text{pour la ligne } 1,\\
    (a-1)+(1-a)=0 & \text{pour les lignes } k=2,\dots,n.
    \end{cases}
    \]

    La matrice est alors
    {: .fr-exo }

    此时矩阵为
    {: .zh }

    \[
    \begin{pmatrix}
    1+(n-1)a&a&a&\cdots&a\\
    0&1-a&0&\cdots&0\\
    0&0&1-a&\cdots&0\\
    \vdots&&&\ddots&\vdots\\
    0&0&0&\cdots&1-a
    \end{pmatrix}.
    \]

    <strong>Discussion.</strong>
    {: .fr-exo }

    <strong>讨论。</strong>
    {: .zh }

    — Si \(a=1\), la matrice obtenue a pour seule ligne non nulle la première (les autres lignes sont nulles car \(1-a=0\)). Donc \(\operatorname{rg}(A)=1\).
    {: .fr-exo }

    — 若 \(a=1\)，所得矩阵只有第一行非零（其余各行均为零，因为 \(1-a=0\)）。故 \(\operatorname{rg}(A)=1\)。
    {: .zh }

    — Si \(a\neq1\) et \(1+(n-1)a\neq0\), tous les coefficients diagonaux sont non nuls : \(\operatorname{rg}(A)=n\).
    {: .fr-exo }

    — 若 \(a\neq1\) 且 \(1+(n-1)a\neq0\)，所有对角元素均非零：\(\operatorname{rg}(A)=n\)。
    {: .zh }

    — Si \(a\neq1\) et \(1+(n-1)a=0\), c'est-à-dire \(a=-\dfrac{1}{n-1}\), le coefficient diagonal \(1+(n-1)a\) est nul, tandis que les \(n-1\) autres valent \(1-a\neq0\). Donc \(\operatorname{rg}(A)=n-1\).
    {: .fr-exo }

    — 若 \(a\neq1\) 且 \(1+(n-1)a=0\)，即 \(a=-\dfrac{1}{n-1}\)，则对角元素 \(1+(n-1)a\) 为零，而其余 \(n-1\) 个等于 \(1-a\neq0\)。故 \(\operatorname{rg}(A)=n-1\)。
    {: .zh }

    En résumé,
    {: .fr-exo }

    综上，
    {: .zh }

    \[
    \boxed{
    \begin{cases}
    n=1, & \operatorname{rg}(A)=1,\\
    n\geqslant2,\ a=1, & \operatorname{rg}(A)=1,\\[2pt]
    n\geqslant2,\ a=-\dfrac{1}{n-1}, & \operatorname{rg}(A)=n-1,\\[2pt]
    n\geqslant2,\ \text{sinon}, & \operatorname{rg}(A)=n.
    \end{cases}}
    \]

### Exercice 3 <span class="heading-zh">练习 3</span>

<p class="exo-type">Rang et système à paramètre　秩与含参数方程组</p>

Soient \(\lambda\in\mathbb{R}\) et \((a,b,c)\in\mathbb{R}^3\). On considère le système linéaire
{: .fr-exo }

设 \(\lambda\in\mathbb{R}\)，\((a,b,c)\in\mathbb{R}^3\)。考虑线性方程组
{: .zh }

\[
\begin{cases}
-(4+\lambda)x-2y-5z=a\\
x-(1+\lambda)y+z=b\\
2x+2y+(3-\lambda)z=c
\end{cases}
\]

1. En déterminant le rang de la matrice associée, trouver les valeurs de \(\lambda\) pour lesquelles ce système n'a pas de solution unique.
    {: .fr-exo }

    通过求系数矩阵的秩，找出使该方程组没有唯一解的 \(\lambda\) 值。
    {: .zh }

    !!! sol ""

        <strong>Solution.</strong> On écrit la matrice associée au système :
        {: .fr-exo }

        <strong>解答。</strong>写出方程组的系数矩阵：
        {: .zh }

        \[
        A_\lambda=
        \begin{pmatrix}
        -(4+\lambda)&-2&-5\\
        1&-(1+\lambda)&1\\
        2&2&3-\lambda
        \end{pmatrix}.
        \]

        On effectue les opérations élémentaires sur les lignes
        {: .fr-exo }

        对行作初等变换
        {: .zh }

        \[
        L_1\leftarrow L_2,\qquad
        L_2\leftarrow L_1+(4+\lambda)L_2,\qquad
        L_3\leftarrow L_3-2L_2.
        \]

        On obtient
        {: .fr-exo }

        得到
        {: .zh }

        \[
        \begin{pmatrix}
        1&-(1+\lambda)&1\\
        0&-(\lambda+2)(\lambda+3)&\lambda-1\\
        0&2(\lambda+2)&1-\lambda
        \end{pmatrix}.
        \]

        On échange ensuite les colonnes 2 et 3, ce qui ne change pas le rang :
        {: .fr-exo }

        再交换第 2、3 列，这不改变秩：
        {: .zh }

        \[
        \begin{pmatrix}
        1&1&-(1+\lambda)\\
        0&\lambda-1&-(\lambda+2)(\lambda+3)\\
        0&1-\lambda&2(\lambda+2)
        \end{pmatrix}.
        \]

        Enfin, on effectue \(L_3\leftarrow L_3+L_2\) :
        {: .fr-exo }

        最后作 \(L_3\leftarrow L_3+L_2\)：
        {: .zh }

        \[
        \begin{pmatrix}
        1&1&-(1+\lambda)\\
        0&\lambda-1&-(\lambda+2)(\lambda+3)\\
        0&0&-(\lambda+2)(\lambda+1)
        \end{pmatrix}.
        \]

        Cette matrice est triangulaire. Ses coefficients diagonaux sont
        {: .fr-exo }

        该矩阵为三角形矩阵。其对角元素为
        {: .zh }

        \[
        1,\qquad \lambda-1,\qquad -(\lambda+2)(\lambda+1).
        \]

        Le système n'admet pas de solution unique si et seulement si l'un de ces coefficients diagonaux est nul, c'est-à-dire si
        {: .fr-exo }

        方程组没有唯一解当且仅当其中某个对角元素为零，即
        {: .zh }

        \[
        \boxed{\lambda\in\{-2,-1,1\}.}
        \]

        Pour \(\lambda\notin\{-2,-1,1\}\), le rang vaut 3 et le système admet une unique solution.
        {: .fr-exo }

        当 \(\lambda\notin\{-2,-1,1\}\) 时，秩为 3，方程组有唯一解。
        {: .zh }

2. On suppose \(a=b=c=0\), pour chacune des valeurs de \(\lambda\) précédemment trouvées, déterminer l'ensemble solution associé.
    {: .fr-exo }

    设 \(a=b=c=0\)，对前面求出的每一个 \(\lambda\) 值，确定相应的解集。
    {: .zh }

    !!! sol ""

        <strong>Solution.</strong>
        {: .fr-exo }

        <strong>解答。</strong>
        {: .zh }

        <strong>Pour \(\lambda=-2\).</strong> Le système s'écrit
        {: .fr-exo }

        <strong>当 \(\lambda=-2\) 时。</strong>方程组写为
        {: .zh }

        \[
        \begin{cases}
        -2x-2y-5z=0,\\
        x+y+z=0,\\
        2x+2y+5z=0.
        \end{cases}
        \]

        De la deuxième équation, \(x+y=-z\). En reportant dans la première,
        {: .fr-exo }

        由第二个方程得 \(x+y=-z\)。代入第一个方程，
        {: .zh }

        \[
        -2(-z)-5z=-3z=0,
        \]

        donc \(z=0\), puis \(y=-x\). Ainsi
        {: .fr-exo }

        故 \(z=0\)，进而 \(y=-x\)。于是
        {: .zh }

        \[
        \boxed{\mathcal{S}_{-2}=\{(t,-t,0):t\in\mathbb{R}\}.}
        \]

        <strong>Pour \(\lambda=-1\).</strong> Le système s'écrit
        {: .fr-exo }

        <strong>当 \(\lambda=-1\) 时。</strong>方程组写为
        {: .zh }

        \[
        \begin{cases}
        -3x-2y-5z=0,\\
        x+z=0,\\
        2x+2y+4z=0.
        \end{cases}
        \]

        La deuxième équation donne \(z=-x\). La première donne alors
        {: .fr-exo }

        第二个方程给出 \(z=-x\)。于是第一个方程给出
        {: .zh }

        \[
        -3x-2y+5x=2x-2y=0,
        \]

        donc \(y=x\). La troisième est vérifiée. Ainsi
        {: .fr-exo }

        故 \(y=x\)。第三个方程成立。于是
        {: .zh }

        \[
        \boxed{\mathcal{S}_{-1}=\{(t,t,-t):t\in\mathbb{R}\}.}
        \]

        <strong>Pour \(\lambda=1\).</strong> Le système s'écrit
        {: .fr-exo }

        <strong>当 \(\lambda=1\) 时。</strong>方程组写为
        {: .zh }

        \[
        \begin{cases}
        -5x-2y-5z=0,\\
        x-2y+z=0,\\
        2x+2y+2z=0.
        \end{cases}
        \]

        La troisième équation donne \(x+y+z=0\). La deuxième donne \(x+z=2y\). En combinant,
        {: .fr-exo }

        第三个方程给出 \(x+y+z=0\)。第二个方程给出 \(x+z=2y\)。联立得
        {: .zh }

        \[
        x+z=-y=2y,
        \]

        donc \(y=0\), puis \(z=-x\). La première équation est alors vérifiée. Ainsi
        {: .fr-exo }

        故 \(y=0\)，进而 \(z=-x\)。此时第一个方程成立。于是
        {: .zh }

        \[
        \boxed{\mathcal{S}_1=\{(t,0,-t):t\in\mathbb{R}\}.}
        \]

### Exercice 4 <span class="heading-zh">练习 4</span>

<p class="exo-type">Vandermonde　范德蒙德</p>

Résoudre le système suivant en discutant suivant les valeurs de \(a\), \(b\) et \(c\) :
{: .fr-exo }

讨论 \(a\)、\(b\)、\(c\) 的取值，解下列方程组：
{: .zh }

\[
\begin{cases}
x+y+z=1\\
ax+by+cz=1\\
a^2x+b^2y+c^2z=1
\end{cases}
\]

!!! sol ""

    <strong>Solution.</strong> On écrit la matrice avec membre de droite et on échelonne :
    {: .fr-exo }

    <strong>解答。</strong>写出带右端项的矩阵并作阶梯化：
    {: .zh }

    \[
    \left(\begin{array}{ccc|c}
    1&1&1&1\\
    a&b&c&1\\
    a^2&b^2&c^2&1
    \end{array}\right)
    \quad\begin{array}{l}\phantom{L}\\ L_2\leftarrow L_2-aL_1\\ L_3\leftarrow L_3-a^2L_1\end{array}
    \]

    \[
    \left(\begin{array}{ccc|c}
    \boxed{1}&1&1&1\\
    0&b-a&c-a&1-a\\
    0&b^2-a^2&c^2-a^2&1-a^2
    \end{array}\right)
    \quad\begin{array}{l}\phantom{L}\\ \phantom{L}\\ L_3\leftarrow L_3-(a+b)L_2\end{array}
    \]

    \[
    \left(\begin{array}{ccc|c}
    \boxed{1}&1&1&1\\
    0&\boxed{b-a}&c-a&1-a\\
    0&0&(c-a)(c-b)&(1-a)(1-b)
    \end{array}\right).
    \]

    <strong>Cas où \(a,b,c\) sont deux à deux distincts.</strong> Les trois pivots sont non nuls et le système admet une unique solution. On obtient
    {: .fr-exo }

    <strong>\(a,b,c\) 两两互异的情形。</strong>三个主元均非零，方程组有唯一解。解得
    {: .zh }

    \[
    \boxed{
    x=\frac{(1-b)(1-c)}{(a-b)(a-c)},\qquad
    y=\frac{(1-a)(1-c)}{(b-a)(b-c)},\qquad
    z=\frac{(1-a)(1-b)}{(c-a)(c-b)}.}
    \]

    <strong>Cas où deux paramètres sont égaux.</strong> À permutation près, on suppose \(a=b\neq c\). L'échelonnage conduit à
    {: .fr-exo }

    <strong>两个参数相等的情形。</strong>不计排列顺序，设 \(a=b\neq c\)。阶梯化得到
    {: .zh }

    \[
    \left(\begin{array}{ccc|c}
    1&1&1&1\\
    0&0&c-a&1-a\\
    0&0&(c-a)^2&(1-a)^2
    \end{array}\right).
    \]

    — Si \(a=1\) (et \(a=b=1\), \(c\neq1\)), la deuxième ligne donne \((c-1)z=0\), donc \(z=0\), et l'on a \(x+y=1\) : le système admet une infinité de solutions
    {: .fr-exo }

    — 若 \(a=1\)（且 \(a=b=1\)，\(c\neq1\)），第二行给出 \((c-1)z=0\)，故 \(z=0\)，并且 \(x+y=1\)：方程组有无穷多解
    {: .zh }

    \[
    \boxed{\mathcal{S}=\{(t,1-t,0):t\in\mathbb{R}\}.}
    \]

    — Si \(a\neq1\) et \(c=1\), le système admet une infinité de solutions
    {: .fr-exo }

    — 若 \(a\neq1\) 且 \(c=1\)，方程组有无穷多解
    {: .zh }

    \[
    \boxed{\mathcal{S}=\{(t,-t,1):t\in\mathbb{R}\}.}
    \]

    — Si \(a\notin\{1,c\}\) et \(c\neq1\), les équations \((c-a)z=1-a\) et \((c-a)^2z=(1-a)^2\) donnent \(z=\dfrac{1-a}{c-a}\) et \(z=\left(\dfrac{1-a}{c-a}\right)^2\), ce qui impose \(\dfrac{1-a}{c-a}\in\{0,1\}\) : impossible. Donc
    {: .fr-exo }

    — 若 \(a\notin\{1,c\}\) 且 \(c\neq1\)，方程 \((c-a)z=1-a\) 与 \((c-a)^2z=(1-a)^2\) 给出 \(z=\dfrac{1-a}{c-a}\) 及 \(z=\left(\dfrac{1-a}{c-a}\right)^2\)，这要求 \(\dfrac{1-a}{c-a}\in\{0,1\}\)：不可能。因此
    {: .zh }

    \[
    \boxed{\mathcal{S}=\varnothing.}
    \]

    <strong>Cas où \(a=b=c\).</strong> Le système se réduit à \(x+y+z=1\) et \(a(x+y+z)=1\). Si \(a=1\), il y a une infinité de solutions \(\mathcal{S}=\{(x,y,z):x+y+z=1\}\). Si \(a\neq1\), il n'y a pas de solution.
    {: .fr-exo }

    <strong>\(a=b=c\) 的情形。</strong>方程组化为 \(x+y+z=1\) 与 \(a(x+y+z)=1\)。若 \(a=1\)，有无穷多解 \(\mathcal{S}=\{(x,y,z):x+y+z=1\}\)。若 \(a\neq1\)，无解。
    {: .zh }

### Exercice 5 <span class="heading-zh">练习 5</span>

<p class="exo-type">Systèmes à résoudre　解线性方程组</p>

Résoudre les systèmes linéaires suivants :
{: .fr-exo }

解下列线性方程组：
{: .zh }

\[
\text{(a)}\quad
\begin{cases}
2x+3y-2z=5\\
x-2y+3z=2\\
4x-y+4z=\lambda
\end{cases}
\qquad\text{où }\lambda\in\mathbb{R}
\]

（a）其中 \(\lambda\in\mathbb{R}\)。
{: .zh }

!!! sol ""

    <strong>Solution.</strong> On échelonne :
    {: .fr-exo }

    <strong>解答。</strong>作阶梯化：
    {: .zh }

    \[
    \left(\begin{array}{ccc|c}
    2&3&-2&5\\
    1&-2&3&2\\
    4&-1&4&\lambda
    \end{array}\right)
    \quad\begin{array}{l}L_1\leftrightarrow L_2\\ \phantom{L}\\ L_3\leftrightarrow L_1\end{array}
    \]

    \[
    \left(\begin{array}{ccc|c}
    \boxed{1}&-2&3&2\\
    2&3&-2&5\\
    4&-1&4&\lambda
    \end{array}\right)
    \quad\begin{array}{l}\phantom{L}\\ L_2\leftarrow L_2-2L_1\\ L_3\leftarrow L_3-4L_1\end{array}
    \]

    \[
    \left(\begin{array}{ccc|c}
    \boxed{1}&-2&3&2\\
    0&7&-8&1\\
    0&7&-8&\lambda-8
    \end{array}\right)
    \quad\begin{array}{l}\phantom{L}\\ \phantom{L}\\ L_3\leftarrow L_3-L_2\end{array}
    \]

    \[
    \left(\begin{array}{ccc|c}
    \boxed{1}&-2&3&2\\
    0&\boxed{7}&-8&1\\
    0&0&0&\lambda-9
    \end{array}\right).
    \]

    Si \(\lambda\neq9\), la dernière équation \(0=\lambda-9\) est incompatible et
    {: .fr-exo }

    若 \(\lambda\neq9\)，最后一个方程 \(0=\lambda-9\) 不相容，并且
    {: .zh }

    \[
    \boxed{\mathcal{S}=\varnothing.}
    \]

    Si \(\lambda=9\), la variable \(z\) est auxiliaire. Posons \(z=t\). Alors
    {: .fr-exo }

    若 \(\lambda=9\)，变量 \(z\) 为自由变量。令 \(z=t\)。则
    {: .zh }

    \[
    7y-8t=1\implies y=\frac{1+8t}{7},\qquad x=2+2y-3t=\frac{16-5t}{7}.
    \]

    Donc
    {: .fr-exo }

    因此
    {: .zh }

    \[
    \boxed{\mathcal{S}=\left\{\left(\frac{16-5t}{7},\frac{1+8t}{7},t\right):t\in\mathbb{R}\right\}.}
    \]

\[
\text{(b)}\quad
\begin{cases}
x-2y+z-3t=1\\
2x+y-z+t=-1
\end{cases}
\]

（b）
{: .zh }

!!! sol ""

    <strong>Solution.</strong> On échelonne :
    {: .fr-exo }

    <strong>解答。</strong>作阶梯化：
    {: .zh }

    \[
    \left(\begin{array}{cccc|c}
    1&-2&1&-3&1\\
    2&1&-1&1&-1
    \end{array}\right)
    \quad\begin{array}{l}\phantom{L}\\ L_2\leftarrow L_2-2L_1\end{array}
    \]

    \[
    \left(\begin{array}{cccc|c}
    \boxed{1}&-2&1&-3&1\\
    0&\boxed{5}&-3&7&-3
    \end{array}\right).
    \]

    Les variables \(z\) et \(t\) sont auxiliaires. Posons \(z=u\) et \(t=v\). Alors
    {: .fr-exo }

    变量 \(z\) 与 \(t\) 为自由变量。令 \(z=u\)，\(t=v\)。则
    {: .zh }

    \[
    5y-3u+7v=-3\implies y=\frac{-3+3u-7v}{5},
    \]

    puis
    {: .fr-exo }

    进而
    {: .zh }

    \[
    x=1+2y-u+3v=\frac{-1+u+v}{5}.
    \]

    Donc
    {: .fr-exo }

    因此
    {: .zh }

    \[
    \boxed{\mathcal{S}=\left\{\left(\frac{-1+u+v}{5},\frac{-3+3u-7v}{5},u,v\right):(u,v)\in\mathbb{R}^2\right\}.}
    \]

\[
\text{(c)}\quad
\begin{cases}
x+2y-3z=4\\
x+3y-z=11\\
2x+5y-5z=13\\
x+4y+z=18
\end{cases}
\]

（c）
{: .zh }

!!! sol ""

    <strong>Solution.</strong> On échelonne :
    {: .fr-exo }

    <strong>解答。</strong>作阶梯化：
    {: .zh }

    \[
    \left(\begin{array}{ccc|c}
    1&2&-3&4\\
    1&3&-1&11\\
    2&5&-5&13\\
    1&4&1&18
    \end{array}\right)
    \quad\begin{array}{l}\phantom{L}\\ L_2\leftarrow L_2-L_1\\ L_3\leftarrow L_3-2L_1\\ L_4\leftarrow L_4-L_1\end{array}
    \]

    \[
    \left(\begin{array}{ccc|c}
    \boxed{1}&2&-3&4\\
    0&1&2&7\\
    0&1&1&5\\
    0&2&4&14
    \end{array}\right)
    \quad\begin{array}{l}\phantom{L}\\ \phantom{L}\\ L_3\leftarrow L_3-L_2\\ L_4\leftarrow L_4-2L_2\end{array}
    \]

    \[
    \left(\begin{array}{ccc|c}
    \boxed{1}&2&-3&4\\
    0&\boxed{1}&2&7\\
    0&0&\boxed{-1}&-2\\
    0&0&0&0
    \end{array}\right).
    \]

    De la troisième ligne, \(z=2\). Puis \(y+2z=7\), donc \(y=3\). Enfin \(x+2y-3z=4\), donc \(x=4\). Ainsi
    {: .fr-exo }

    由第三行得 \(z=2\)。再由 \(y+2z=7\) 得 \(y=3\)。最后 \(x+2y-3z=4\)，故 \(x=4\)。于是
    {: .zh }

    \[
    \boxed{\mathcal{S}=\{(4,3,2)\}.}
    \]

!!! warning "Vocabulaire clé<br><span class='zh-title'>重点词汇</span>"

    - <strong>rang</strong>：秩
    - <strong>échelonner</strong>：把矩阵化为阶梯形
    - <strong>méthode du pivot de Gauss</strong>：高斯主元法
    - <strong>pivot</strong>：主元
    - <strong>opération élémentaire sur les lignes</strong>：初等行变换
    - <strong>opération élémentaire sur les colonnes</strong>：初等列变换
    - <strong>coefficient diagonal</strong>：对角元素
    - <strong>matrice associée au système</strong>：方程组的系数矩阵
    - <strong>membre de droite</strong>：右端项
    - <strong>variable auxiliaire</strong>：自由变量
    - <strong>compatible / incompatible</strong>：相容 / 不相容
    - <strong>solution unique</strong>：唯一解
    - <strong>infinité de solutions</strong>：无穷多解
    - <strong>ensemble solution</strong>：解集
    - <strong>deux à deux distincts</strong>：两两互异
    - <strong>à permutation près</strong>：不计排列（不妨设）
    - <strong>en reportant</strong>：代入
    - <strong>en résumé</strong>：综上

## Exercices supplémentaires <span class="heading-zh">补充习题</span>

### Exercice 6 <span class="heading-zh">练习 6</span>

<p class="exo-type">Système à paramètre　含参数方程组</p>

Résoudre le système suivant en discutant suivant les valeurs du paramètre complexe \(a\) :
{: .fr-exo }

讨论复参数 \(a\) 的取值，解下列方程组：
{: .zh }

\[
\begin{cases}
x-ay+a^2z=a\\
ax-a^2y+az=1\\
ax+y-a^3z=1
\end{cases}
\]

!!! sol ""

    <strong>Solution.</strong> On écrit la matrice avec membre de droite et on échelonne :
    {: .fr-exo }

    <strong>解答。</strong>写出带右端项的矩阵并作阶梯化：
    {: .zh }

    \[
    \left(\begin{array}{ccc|c}
    1&-a&a^2&a\\
    a&-a^2&a&1\\
    a&1&-a^3&1
    \end{array}\right)
    \quad\begin{array}{l}\phantom{L}\\ L_2\leftarrow L_2-aL_1\\ L_3\leftarrow L_3-aL_1\end{array}
    \]

    \[
    \left(\begin{array}{ccc|c}
    \boxed{1}&-a&a^2&a\\
    0&0&a(1-a^2)&1-a^2\\
    0&1+a^2&-2a^3&1-a^2
    \end{array}\right)
    \quad\begin{array}{l}\phantom{L}\\ L_2\leftrightarrow L_3\\ L_3\leftrightarrow L_2\end{array}
    \]

    \[
    \left(\begin{array}{ccc|c}
    \boxed{1}&-a&a^2&a\\
    0&\boxed{1+a^2}&-2a^3&1-a^2\\
    0&0&a(1-a^2)&1-a^2
    \end{array}\right).
    \]

    <strong>Cas \(a\notin\{0,-1,1,i,-i\}\).</strong> Les trois pivots \(1\), \(1+a^2\) et \(a(1-a^2)\) sont non nuls. Le système admet une unique solution :
    {: .fr-exo }

    <strong>情形 \(a\notin\{0,-1,1,i,-i\}\)。</strong>三个主元 \(1\)、\(1+a^2\) 与 \(a(1-a^2)\) 均非零。方程组有唯一解：
    {: .zh }

    \[
    z=\frac{1-a^2}{a(1-a^2)}=\frac{1}{a},\qquad
    y=\frac{1-a^2+2a^3z}{1+a^2}=1,\qquad
    x=a+ay-a^2z=a.
    \]

    Donc
    {: .fr-exo }

    因此
    {: .zh }

    \[
    \boxed{\mathcal{S}=\left\{\left(a,1,\frac{1}{a}\right)\right\}.}
    \]

    <strong>Cas \(a=0\).</strong> La dernière ligne devient \(0=1\), donc
    {: .fr-exo }

    <strong>情形 \(a=0\)。</strong>最后一行变为 \(0=1\)，因此
    {: .zh }

    \[
    \boxed{\mathcal{S}=\varnothing.}
    \]

    <strong>Cas \(a=1\).</strong> Le système devient
    {: .fr-exo }

    <strong>情形 \(a=1\)。</strong>方程组变为
    {: .zh }

    \[
    x-y+z=1,\qquad x-y+z=1,\qquad x+y-z=1.
    \]

    Les première et deuxième équations sont identiques. On en déduit \(x=1\) et \(y=z\). Donc
    {: .fr-exo }

    第一、第二个方程相同。由此推出 \(x=1\) 且 \(y=z\)。因此
    {: .zh }

    \[
    \boxed{\mathcal{S}=\{(1,t,t):t\in\mathbb{C}\}.}
    \]

    <strong>Cas \(a=-1\).</strong> Le système devient
    {: .fr-exo }

    <strong>情形 \(a=-1\)。</strong>方程组变为
    {: .zh }

    \[
    x+y+z=-1,\qquad -x-y-z=1,\qquad -x+y+z=1.
    \]

    La première et la deuxième équation sont identiques. On en déduit \(x=-1\) et \(z=-y\). Donc
    {: .fr-exo }

    第一、第二个方程相同。由此推出 \(x=-1\) 且 \(z=-y\)。因此
    {: .zh }

    \[
    \boxed{\mathcal{S}=\{(-1,t,-t):t\in\mathbb{C}\}.}
    \]

    <strong>Cas \(a=i\).</strong> Alors \(1+a^2=0\), \(a^2=-1\), \(a^3=-i\), et \(1-a^2=2\). La matrice échelonnée devient
    {: .fr-exo }

    <strong>情形 \(a=i\)。</strong>此时 \(1+a^2=0\)，\(a^2=-1\)，\(a^3=-i\)，且 \(1-a^2=2\)。阶梯形矩阵变为
    {: .zh }

    \[
    \left(\begin{array}{ccc|c}
    \boxed{1}&-i&-1&i\\
    0&0&2i&2\\
    0&0&2i&2
    \end{array}\right).
    \]

    Les deux dernières lignes sont identiques. On obtient
    {: .fr-exo }

    后两行相同。得
    {: .zh }

    \[
    2iz=2\implies z=-i,
    \]

    puis la première équation donne
    {: .fr-exo }

    再由第一个方程得
    {: .zh }

    \[
    x-iy-z=i\implies x-iy+i=i\implies x=iy.
    \]

    Donc
    {: .fr-exo }

    因此
    {: .zh }

    \[
    \boxed{\mathcal{S}=\{(it,t,-i):t\in\mathbb{C}\}.}
    \]

    <strong>Cas \(a=-i\).</strong> Alors \(1+a^2=0\), \(a^2=-1\), \(a^3=i\), et \(1-a^2=2\). La matrice échelonnée devient
    {: .fr-exo }

    <strong>情形 \(a=-i\)。</strong>此时 \(1+a^2=0\)，\(a^2=-1\)，\(a^3=i\)，且 \(1-a^2=2\)。阶梯形矩阵变为
    {: .zh }

    \[
    \left(\begin{array}{ccc|c}
    \boxed{1}&i&-1&-i\\
    0&0&-2i&2\\
    0&0&-2i&2
    \end{array}\right).
    \]

    Les deux dernières lignes sont identiques. On obtient
    {: .fr-exo }

    后两行相同。得
    {: .zh }

    \[
    -2iz=2\implies z=i,
    \]

    puis la première équation donne
    {: .fr-exo }

    再由第一个方程得
    {: .zh }

    \[
    x+iy-z=-i\implies x+iy-i=-i\implies x=-iy.
    \]

    Donc
    {: .fr-exo }

    因此
    {: .zh }

    \[
    \boxed{\mathcal{S}=\{(-it,t,i):t\in\mathbb{C}\}.}
    \]

### Exercice 7 <span class="heading-zh">练习 7</span>

<p class="exo-type">Fractions rationnelles　有理分式</p>

Soit \(n\in\mathbb{N}^*\). Résoudre le système linéaire de \(n\) équations à \(n\) inconnues \((x_j)_{1\leqslant j\leqslant n}\)
{: .fr-exo }

设 \(n\in\mathbb{N}^*\)。解含 \(n\) 个方程、\(n\) 个未知数 \((x_j)_{1\leqslant j\leqslant n}\) 的线性方程组
{: .zh }

\[
\forall i\in[\![1,n]\!]\qquad \sum_{j=1}^{n}\frac{x_j}{j+i}=1
\]

On pourra pour cela utiliser la décomposition en éléments simples de la fraction rationnelle
{: .fr-exo }

为此可以利用有理分式的部分分式分解
{: .zh }

\[
F:x\mapsto-\frac{(x-1)\cdots(x-n)}{(x+1)\cdots(x+n)}
\]

!!! sol ""

    <strong>Solution. Existence :</strong> La fraction rationnelle \(F\) a des pôles simples en \(-1,-2,\dots,-n\) et tend vers \(-1\) en \(+\infty\). Sa décomposition en éléments simples est donc
    {: .fr-exo }

    <strong>解答。存在性：</strong>有理分式 \(F\) 在 \(-1,-2,\dots,-n\) 处有单极点，且当 \(x\to+\infty\) 时趋于 \(-1\)。因此它的部分分式分解为
    {: .zh }

    \[
    F(x)=-1+\sum_{k=1}^{n}\frac{A_k}{x+k},
    \]

    où le résidu \(A_k\) vaut
    {: .fr-exo }

    其中留数 \(A_k\) 为
    {: .zh }

    \[
    A_k=\lim_{x\to-k}(x+k)F(x).
    \]

    On calcule
    {: .fr-exo }

    计算得
    {: .zh }

    \[
    A_k=(-1)^{n-k}\frac{(n+k)!}{k!(k-1)!(n-k)!}.
    \]

    Pour \(i\in\{1,\dots,n\}\), on évalue \(F(i)\). Le numérateur de \(F\) s'annule en \(x=i\), donc \(F(i)=0\). En utilisant la décomposition,
    {: .fr-exo }

    对 \(i\in\{1,\dots,n\}\)，计算 \(F(i)\)。\(F\) 的分子在 \(x=i\) 处为零，故 \(F(i)=0\)。利用上述分解，
    {: .zh }

    \[
    0=F(i)=-1+\sum_{k=1}^{n}\frac{A_k}{i+k},
    \]

    c'est-à-dire
    {: .fr-exo }

    即
    {: .zh }

    \[
    \sum_{k=1}^{n}\frac{A_k}{i+k}=1.
    \]

    Cette relation est exactement la \(i\)-ème équation du système avec \(x_k=A_k\). Donc
    {: .fr-exo }

    这个关系恰好是方程组（取 \(x_k=A_k\)）的第 \(i\) 个方程。因此
    {: .zh }

    \[
    \boxed{x_k=(-1)^{n-k}\frac{(n+k)!}{k!(k-1)!(n-k)!},\qquad k=1,\dots,n.}
    \]

    est solution du système linéaire.
    {: .fr-exo }

    是该线性方程组的解。
    {: .zh }

    <strong>Unicité :</strong> Si \((x_k)\) est solution du système, alors le polynôme \(P\) tel que \(\forall x\neq-1\cdots-n\)
    {: .fr-exo }

    <strong>唯一性：</strong>若 \((x_k)\) 是方程组的解，则满足 \(\forall x\neq-1\cdots-n\) 的多项式 \(P\)
    {: .zh }

    \[
    \sum_{k=1}^{n}\frac{x_k}{x+k}-1=-\frac{P(x)}{(x+1)\cdots(x+n)}
    \]

    est unitaire de degré \(n\) et vérifie \(P(j)=0\) pour tout \(1\leqslant j\leqslant n\). Les nombres \(1\leqslant j\leqslant n\) sont exactement les \(n\) racines de \(P\). D'où \(\forall x\in\mathbb{R}\), \(P(x)=(x-1)\cdots(x-n)\). On a donc \(\forall x\neq-1\cdots-n\)
    {: .fr-exo }

    是 \(n\) 次首一多项式，并且对一切 \(1\leqslant j\leqslant n\) 有 \(P(j)=0\)。数 \(1\leqslant j\leqslant n\) 恰好是 \(P\) 的 \(n\) 个根。因此 \(\forall x\in\mathbb{R}\)，\(P(x)=(x-1)\cdots(x-n)\)。于是 \(\forall x\neq-1\cdots-n\)
    {: .zh }

    \[
    \sum_{k=1}^{n}\frac{x_k}{x+k}-1=F(x)
    \]

    Par unicité du développement en éléments simples, on a \(\forall k\in[\![1,n]\!]\), \(x_k=A_k\). Finalement l'unique solution est :
    {: .fr-exo }

    由部分分式展开的唯一性，对一切 \(k\in[\![1,n]\!]\) 有 \(x_k=A_k\)。最终，唯一解为：
    {: .zh }

    \[
    \boxed{x_k=(-1)^{n-k}\,k\binom{n+k}{k}\binom{n}{k}.}
    \]

!!! warning "Vocabulaire clé<br><span class='zh-title'>重点词汇</span>"

    - <strong>fraction rationnelle</strong>：有理分式
    - <strong>décomposition en éléments simples</strong>：部分分式分解
    - <strong>pôle simple</strong>：单极点
    - <strong>résidu</strong>：留数
    - <strong>numérateur</strong>：分子
    - <strong>s'annuler en \(x=i\)</strong>：在 \(x=i\) 处为零
    - <strong>unitaire</strong>：首一（最高次项系数为 1）
    - <strong>racines</strong>：根
    - <strong>existence / unicité</strong>：存在性 / 唯一性
    - <strong>par unicité</strong>：由唯一性
    - <strong>on obtient</strong>：得
    - <strong>vérifie</strong>：满足
    - <strong>en résumé</strong>：综上
