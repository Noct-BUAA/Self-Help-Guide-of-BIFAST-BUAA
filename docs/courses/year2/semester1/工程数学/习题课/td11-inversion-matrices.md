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

<p class="exo-type">Inversion　求逆</p>

Déterminer si chacune des matrices suivantes est inversible. Si oui, calculer son inverse.
{: .fr-exo }

判断下列各矩阵是否可逆；若可逆，求出其逆矩阵。
{: .zh }

\[
\text{(a)}\ \begin{pmatrix}-1&0&2\\0&0&1\\0&-1&1\end{pmatrix}
\qquad
\text{(b)}\ \begin{pmatrix}3&2&-1\\0&1&-2\\-1&-1&1\end{pmatrix}
\qquad
\text{(c)}\ \begin{pmatrix}1&-1&0\\1&2&1\\1&1&0\end{pmatrix}
\]

!!! sol ""

    <strong>Solution.</strong> Une matrice carrée \(A\) est inversible si et seulement si \(\det A\neq0\). On calcule le déterminant, puis, lorsqu'il est non nul, l'inverse par la formule
    \(A^{-1}=\dfrac{1}{\det A}\operatorname{Com}(A)^{\mathsf T}\), où \(\operatorname{Com}(A)\) désigne la comatrice de \(A\).
    {: .fr-exo }

    <strong>解答。</strong>方阵 \(A\) 可逆当且仅当 \(\det A\neq0\)。先计算行列式；当它非零时，再用公式
    \(A^{-1}=\dfrac{1}{\det A}\operatorname{Com}(A)^{\mathsf T}\) 求逆，其中 \(\operatorname{Com}(A)\) 表示 \(A\) 的余子式矩阵（comatrice）。
    {: .zh }

    <strong>(a)</strong> On développe le déterminant par rapport à la première colonne, qui ne contient qu'un coefficient non nul :
    {: .fr-exo }

    <strong>(a)</strong> 按第一列展开行列式（该列只有一个非零元）：
    {: .zh }

    \[
    \det A=(-1)\begin{vmatrix}0&1\\-1&1\end{vmatrix}
    =(-1)\bigl(0\cdot1-1\cdot(-1)\bigr)=-1\neq0.
    \]

    La matrice \(A\) est donc inversible. Un calcul de cofacteurs donne
    {: .fr-exo }

    故矩阵 \(A\) 可逆。计算代数余子式得
    {: .zh }

    \[
    \operatorname{Com}(A)=\begin{pmatrix}1&0&0\\-2&-1&-1\\0&1&0\end{pmatrix},
    \]

    d'où, en transposant puis en divisant par \(\det A=-1\) :
    {: .fr-exo }

    转置后除以 \(\det A=-1\)，得
    {: .zh }

    \[
    \boxed{A^{-1}=\begin{pmatrix}-1&2&0\\0&1&-1\\0&1&0\end{pmatrix}.}
    \]

    On vérifie que \(AA^{-1}=I_3\).
    {: .fr-exo }

    可验证 \(AA^{-1}=I_3\)。
    {: .zh }

    <strong>(b)</strong> On développe par rapport à la première ligne :
    {: .fr-exo }

    <strong>(b)</strong> 按第一行展开：
    {: .zh }

    \[
    \begin{aligned}
    \det B&=3\begin{vmatrix}1&-2\\-1&1\end{vmatrix}
          -2\begin{vmatrix}0&-2\\-1&1\end{vmatrix}
          +(-1)\begin{vmatrix}0&1\\-1&-1\end{vmatrix}\\
          &=3(1-2)-2(0-2)-(0+1)=-3+4-1=0.
    \end{aligned}
    \]

    Comme \(\det B=0\), la matrice \(B\) n'est pas inversible.
    {: .fr-exo }

    由于 \(\det B=0\)，矩阵 \(B\) 不可逆。
    {: .zh }

    <strong>Remarque.</strong> On pouvait aussi observer que les colonnes de \(B\) sont liées par la relation \(-C_1+2C_2+C_3=0\), donc \(\operatorname{rg}(B)\leqslant2\text{.}\)
    {: .fr-exo }

    <strong>注。</strong>也可以注意到 \(B\) 的各列满足关系 \(-C_1+2C_2+C_3=0\)，故 \(\operatorname{rg}(B)\leqslant2\)。
    {: .zh }

    <strong>(c\)</strong> On développe par rapport à la première ligne :
    {: .fr-exo }

    <strong>(c\)</strong> 按第一行展开：
    {: .zh }

    \[
    \det C=1\begin{vmatrix}2&1\\1&0\end{vmatrix}
          -(-1)\begin{vmatrix}1&1\\1&0\end{vmatrix}
    =1\cdot(-1)-(-1)\cdot(-1)=-2\neq0.
    \]

    La matrice \(C\) est donc inversible. Un calcul de cofacteurs donne
    {: .fr-exo }

    故矩阵 \(C\) 可逆。计算代数余子式得
    {: .zh }

    \[
    \operatorname{Com}(C)=\begin{pmatrix}-1&1&-1\\0&0&-2\\-1&-1&3\end{pmatrix},
    \]

    d'où, en transposant puis en divisant par \(\det C=-2\) :
    {: .fr-exo }

    转置后除以 \(\det C=-2\)，得
    {: .zh }

    \[
    \boxed{
    C^{-1}=-\frac12\begin{pmatrix}-1&0&-1\\1&0&-1\\-1&-2&3\end{pmatrix}
    =\begin{pmatrix}\frac12&0&\frac12\\-\frac12&0&\frac12\\\frac12&1&-\frac32\end{pmatrix}.}
    \]

    On vérifie que \(C{}C^{-1}=I_3\).
    {: .fr-exo }

    可验证 \(C{}C^{-1}=I_3\)。
    {: .zh }

### Exercice 2 <span class="heading-zh">练习 2</span>

<p class="exo-type">Vandermonde et j　范德蒙德矩阵与 j</p>

Soient \(a,b,c\in\mathbb{C}\). On veut résoudre le système d'équations
{: .fr-exo }

设 \(a,b,c\in\mathbb{C}\)。要求解方程组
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

    将方程组写成矩阵形式 \(VX=Y\)。
    {: .zh }

2. Calculer \(V^2\).
    {: .fr-exo }

    计算 \(V^2\)。
    {: .zh }

3. En déduire que \(V\) est inversible et déterminer \(V^{-1}\).
    {: .fr-exo }

    由此推出 \(V\) 可逆，并求出 \(V^{-1}\)。
    {: .zh }

4. Résoudre le système linéaire.
    {: .fr-exo }

    求解该线性方程组。
    {: .zh }

!!! sol ""

    <strong>Solution.</strong> <strong>1.</strong> En posant \(X=\begin{pmatrix}x\\y\\z\end{pmatrix}\) et \(Y=\begin{pmatrix}a\\b\\c\end{pmatrix}\), le système s'écrit \(VX=Y\) avec
    {: .fr-exo }

    <strong>解答。</strong><strong>1.</strong> 令 \(X=\begin{pmatrix}x\\y\\z\end{pmatrix}\)、\(Y=\begin{pmatrix}a\\b\\c\end{pmatrix}\)，则方程组写成 \(VX=Y\)，其中
    {: .zh }

    \[
    V=\begin{pmatrix}1&1&1\\1&j&j^2\\1&j^2&j\end{pmatrix}.
    \]

    <strong>2.</strong> On calcule les coefficients de \(V^2\) en utilisant \(j^3=1\) et \(1+j+j^2=0\). Par exemple,
    {: .fr-exo }

    <strong>2.</strong> 利用 \(j^3=1\) 与 \(1+j+j^2=0\) 计算 \(V^2\) 的各个系数。例如
    {: .zh }

    \[
    (V^2)_{11}=1+1+1=3,\qquad
    (V^2)_{12}=1+j+j^2=0,\qquad
    (V^2)_{22}=1+j^2+j^4=1+j+j^2=0,
    \]

    et \((V^2)_{23}=1+j^3+j^3=3\). Tous calculs faits :
    {: .fr-exo }

    又 \((V^2)_{23}=1+j^3+j^3=3\)。全部算完得
    {: .zh }

    \[
    V^2=\begin{pmatrix}3&0&0\\0&0&3\\0&3&0\end{pmatrix}=3P,
    \qquad
    P=\begin{pmatrix}1&0&0\\0&0&1\\0&1&0\end{pmatrix}.
    \]

    Attention : \(V^2\) n'est pas \(3I_3\). La matrice \(P\) échange les deuxième et troisième coordonnées et vérifie \(P^2=I_3\).
    {: .fr-exo }

    注意：\(V^2\) 并不是 \(3I_3\)。矩阵 \(P\) 交换第二、第三坐标，且满足 \(P^2=I_3\)。
    {: .zh }

    <strong>3.</strong> En multipliant \(V^2=3P\) à droite par \(P\), on obtient \(V^2P=3P^2=3I_3\), c'est-à-dire \(V\left(\frac13VP\right)=I_3\). La matrice \(V\) est donc inversible, d'inverse
    {: .fr-exo }

    <strong>3.</strong> 将 \(V^2=3P\) 右乘 \(P\)，得 \(V^2P=3P^2=3I_3\)，即 \(V\left(\frac13VP\right)=I_3\)。故矩阵 \(V\) 可逆，其逆为
    {: .zh }

    \[
    \boxed{
    V^{-1}=\frac13VP=\frac13\begin{pmatrix}1&1&1\\1&j^2&j\\1&j&j^2\end{pmatrix}.}
    \]

    En effet, multiplier \(V\) à droite par \(P\) échange ses colonnes \(2\) et \(3\). On a bien \(\det(V^2)=\det(3P)=-27\neq0\), donc \(\det V\neq0\text{.}\)
    {: .fr-exo }

    事实上，右乘 \(P\) 将 \(V\) 的第 \(2\)、\(3\) 列交换。又有 \(\det(V^2)=\det(3P)=-27\neq0\)，故 \(\det V\neq0\)。
    {: .zh }

    <strong>4.</strong> Enfin \(X=V^{-1}Y=\frac13VP\,Y\) ; comme \(PY=\begin{pmatrix}a\\c\\b\end{pmatrix}\), on obtient
    {: .fr-exo }

    <strong>4.</strong> 最后 \(X=V^{-1}Y=\frac13VP\,Y\)；由于 \(PY=\begin{pmatrix}a\\c\\b\end{pmatrix}\)，得
    {: .zh }

    \[
    \boxed{
    x=\frac{a+b+c}{3},\qquad
    y=\frac{a+j^2b+jc}{3},\qquad
    z=\frac{a+jb+j^2c}{3}.}
    \]

    <strong>Vérification.</strong> Pour \((a,b,c)=(3,0,0)\), on trouve \(x=y=z=1\) : la première équation donne bien \(3\), et les deux autres \(1+j+j^2=0\).
    {: .fr-exo }

    <strong>验证。</strong>当 \((a,b,c)=(3,0,0)\) 时得 \(x=y=z=1\)：第一个方程确实给出 \(3\)，其余两个给出 \(1+j+j^2=0\)。
    {: .zh }

### Exercice 3 <span class="heading-zh">练习 3</span>

<p class="exo-type">Matrice complexe　复矩阵</p>

Inverser la matrice complexe suivante :
{: .fr-exo }

求下列复矩阵的逆矩阵：
{: .zh }

\[
A=\begin{pmatrix}1&i&-i\\-i&1&i\\i&-i&1\end{pmatrix}
\]

!!! sol ""

    <strong>Solution.</strong> On calcule d'abord le déterminant en développant par rapport à la première ligne :
    {: .fr-exo }

    <strong>解答。</strong>先按第一行展开计算行列式：
    {: .zh }

    \[
    \begin{aligned}
    \det A&=1\bigl(1-i\cdot(-i)\bigr)-i\bigl(-i-i^2\bigr)+(-i)\bigl(i^2-i\bigr)\\
    &=0-i(1-i)+(-i)(-1-i)=-2\neq0.
    \end{aligned}
    \]

    La matrice \(A\) est donc inversible. Un calcul de cofacteurs donne
    {: .fr-exo }

    故矩阵 \(A\) 可逆。计算代数余子式得
    {: .zh }

    \[
    \operatorname{Com}(A)=
    \begin{pmatrix}
    0&-1+i&-1-i\\
    -1-i&0&-1+i\\
    -1+i&-1-i&0
    \end{pmatrix}.
    \]

    En transposant et en divisant par \(\det A=-2\), on obtient
    {: .fr-exo }

    转置后除以 \(\det A=-2\)，得
    {: .zh }

    \[
    \boxed{
    A^{-1}=\frac12
    \begin{pmatrix}
    0&1+i&1-i\\
    1-i&0&1+i\\
    1+i&1-i&0
    \end{pmatrix}.}
    \]

    On vérifie que \(AA^{-1}=I_3\).
    {: .fr-exo }

    可验证 \(AA^{-1}=I_3\)。
    {: .zh }

    <strong>Remarque.</strong> La matrice \(A\) est hermitienne (\(A^*=A\)) ; son inverse l'est aussi, ce que l'on vérifie sur le résultat : \(\overline{(A^{-1})_{21}}=(A^{-1})_{12}\).
    {: .fr-exo }

    <strong>注。</strong>\(A\) 是埃尔米特矩阵（\(A^*=A\)）；其逆矩阵也是埃尔米特矩阵，可在结果上验证：\(\overline{(A^{-1})_{21}}=(A^{-1})_{12}\)。
    {: .zh }

### Exercice 4 <span class="heading-zh">练习 4</span>

<p class="exo-type">Matrice à paramètres　含参数的矩阵</p>

Soit \((a,b,c)\in\mathbb{R}^3\), on considère la matrice
{: .fr-exo }

设 \((a,b,c)\in\mathbb{R}^3\)，考虑矩阵
{: .zh }

\[
M=\begin{pmatrix}1+a&1&1\\1&1+b&1\\1&1&1+c\end{pmatrix}
\]

1. Trouver une condition nécessaire et suffisante sous laquelle la matrice \(M\) est inversible.
    {: .fr-exo }

    求 \(M\) 可逆的一个充分必要条件。
    {: .zh }

2. On suppose que cette condition est vérifiée.
    {: .fr-exo }

    假设该条件成立。
    {: .zh }

    1. Résoudre le système linéaire
        {: .fr-exo }

        求解线性方程组
        {: .zh }

        \[
        M\begin{pmatrix}x\\y\\z\end{pmatrix}=\begin{pmatrix}1\\0\\0\end{pmatrix}
        \]

    2. En déduire \(M^{-1}\).
        {: .fr-exo }

        由此求出 \(M^{-1}\)。
        {: .zh }

!!! sol ""

    <strong>Solution.</strong> <strong>1.</strong> On développe le déterminant par rapport à la première ligne :
    {: .fr-exo }

    <strong>解答。</strong><strong>1.</strong> 按第一行展开行列式：
    {: .zh }

    \[
    \begin{aligned}
    \det M&=(1+a)\bigl((1+b)(1+c)-1\bigr)-\bigl((1+c)-1\bigr)+\bigl(1-(1+b)\bigr)\\
    &=(1+a)(b+c+bc)-c-b\\
    &=abc+ab+ac+bc.
    \end{aligned}
    \]

    Comme \(M\) est carrée d'ordre \(3\), elle est inversible si et seulement si \(\det M\neq0\) :
    {: .fr-exo }

    由于 \(M\) 是 \(3\) 阶方阵，它可逆当且仅当 \(\det M\neq0\)：
    {: .zh }

    \[
    \boxed{M\ \text{est inversible}\iff abc+ab+bc+ca\neq0.}
    \]

    <strong>2.</strong> On suppose cette condition vérifiée et l'on pose \(\Delta=abc+ab+bc+ca=\det M\neq0\).
    {: .fr-exo }

    <strong>2.</strong> 设该条件成立，并记 \(\Delta=abc+ab+bc+ca=\det M\neq0\)。
    {: .zh }

    <strong>(a)</strong> On résout \(MX=e_1\) par la règle de Cramer, en remplaçant successivement chaque colonne par \(e_1=(1,0,0)^{\mathsf T}\) :
    {: .fr-exo }

    <strong>(a)</strong> 用克拉默法则求解 \(MX=e_1\)，依次把每一列换成 \(e_1=(1,0,0)^{\mathsf T}\)：
    {: .zh }

    \[
    \Delta_x=\begin{vmatrix}1&1&1\\0&1+b&1\\0&1&1+c\end{vmatrix}=b+c+bc,
    \qquad
    \Delta_y=\begin{vmatrix}1+a&1&1\\1&0&1\\1&0&1+c\end{vmatrix}=-c,
    \]

    \[
    \Delta_z=\begin{vmatrix}1+a&1&1\\1&1+b&0\\1&1&0\end{vmatrix}=-b.
    \]

    d'où
    {: .fr-exo }

    因此
    {: .zh }

    \[
    x=\frac{b+c+bc}{\Delta},\qquad
    y=-\frac{c}{\Delta},\qquad
    z=-\frac{b}{\Delta}.
    \]

    <strong>(b)</strong> La première colonne de \(M^{-1}\) est la solution de \(MX=e_1\) que l'on vient de calculer. Les deux autres colonnes s'obtiennent de la même façon en résolvant \(MX=e_2\) puis \(MX=e_3\), c'est-à-dire en permutant les rôles de \(a\), \(b\), \(c\) (et des variables). On obtient
    {: .fr-exo }

    <strong>(b)</strong> \(M^{-1}\) 的第一列就是上面求得的 \(MX=e_1\) 的解。另外两列同样通过求解 \(MX=e_2\) 与 \(MX=e_3\) 得到，即交换 \(a\)、\(b\)、\(c\)（以及相应变量）的角色。于是
    {: .zh }

    \[
    \boxed{
    M^{-1}=\frac{1}{\Delta}
    \begin{pmatrix}
    b+c+bc & -c & -b\\
    -c & a+c+ac & -a\\
    -b & -a & a+b+ab
    \end{pmatrix},
    \qquad
    \Delta=abc+ab+bc+ca.}
    \]

    <strong>Vérification.</strong> Par exemple, la première ligne de \(M\) multipliée par la première colonne de \(M^{-1}\) vaut
    \((1+a)(b+c+bc)-c-b=bc+a(b+c+bc)=\Delta\), et de même pour les autres coefficients.
    {: .fr-exo }

    <strong>验证。</strong>例如 \(M\) 的第一行与 \(M^{-1}\) 的第一列相乘得
    \((1+a)(b+c+bc)-c-b=bc+a(b+c+bc)=\Delta\)，其余系数同理。
    {: .zh }

### Exercice 5 <span class="heading-zh">练习 5</span>

<p class="exo-type">Matrice 4×4　4×4 矩阵</p>

Inverser la matrice suivante :
{: .fr-exo }

求下列矩阵的逆矩阵：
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

    <strong>Solution.</strong> On applique la méthode du pivot de Gauss–Jordan : on transforme \(A\) en \(I_4\) par opérations élémentaires sur les lignes, en appliquant simultanément ces opérations à \(I_4\) ; la matrice obtenue à droite est \(A^{-1}\).
    {: .fr-exo }

    <strong>解答。</strong>采用高斯–约当消元法：通过初等行变换把 \(A\) 化为 \(I_4\)，同时把同样的变换施加于 \(I_4\)；右侧所得的矩阵就是 \(A^{-1}\)。
    {: .zh }

    On élimine d'abord sous le premier pivot, puis sous les suivants :
    {: .fr-exo }

    先在第一个主元下方消元，再依次在后续主元下方消元：
    {: .zh }

    \[
    \begin{aligned}
    &\left(\begin{array}{cccc|cccc}
    1&1&1&1&1&0&0&0\\
    1&2&3&4&0&1&0&0\\
    1&3&6&10&0&0&1&0\\
    1&4&10&20&0&0&0&1
    \end{array}\right)\\
    &\xrightarrow{\textstyle\begin{array}{l}L_2\leftarrow L_2-L_1\\ L_3\leftarrow L_3-L_1\\ L_4\leftarrow L_4-L_1\end{array}}
    \left(\begin{array}{cccc|cccc}
    1&1&1&1&1&0&0&0\\
    0&1&2&3&-1&1&0&0\\
    0&2&5&9&-1&0&1&0\\
    0&3&9&19&-1&0&0&1
    \end{array}\right)\\
    &\xrightarrow{\textstyle\begin{array}{l}L_3\leftarrow L_3-2L_2\\ L_4\leftarrow L_4-3L_2\end{array}}
    \left(\begin{array}{cccc|cccc}
    1&1&1&1&1&0&0&0\\
    0&1&2&3&-1&1&0&0\\
    0&0&1&3&1&-2&1&0\\
    0&0&3&10&2&-3&0&1
    \end{array}\right)\\
    &\xrightarrow{\textstyle L_4\leftarrow L_4-3L_3}
    \left(\begin{array}{cccc|cccc}
    1&1&1&1&1&0&0&0\\
    0&1&2&3&-1&1&0&0\\
    0&0&1&3&1&-2&1&0\\
    0&0&0&1&-1&3&-3&1
    \end{array}\right).
    \end{aligned}
    \]

    On remonte ensuite l'élimination pour faire apparaître \(I_4\) à gauche :
    {: .fr-exo }

    再自下而上回代，使左侧化为 \(I_4\)：
    {: .zh }

    \[
    \begin{aligned}
    &\xrightarrow{\textstyle\begin{array}{l}L_3\leftarrow L_3-3L_4\\ L_2\leftarrow L_2-3L_4\\ L_1\leftarrow L_1-L_4\end{array}}
    \left(\begin{array}{cccc|cccc}
    1&1&1&0&2&-3&3&-1\\
    0&1&2&0&2&-8&9&-3\\
    0&0&1&0&4&-11&10&-3\\
    0&0&0&1&-1&3&-3&1
    \end{array}\right)\\
    &\xrightarrow{\textstyle\begin{array}{l}L_2\leftarrow L_2-2L_3\\ L_1\leftarrow L_1-L_3\end{array}}
    \left(\begin{array}{cccc|cccc}
    1&1&0&0&-2&8&-7&2\\
    0&1&0&0&-6&14&-11&3\\
    0&0&1&0&4&-11&10&-3\\
    0&0&0&1&-1&3&-3&1
    \end{array}\right)\\
    &\xrightarrow{\textstyle L_1\leftarrow L_1-L_2}
    \left(\begin{array}{cccc|cccc}
    1&0&0&0&4&-6&4&-1\\
    0&1&0&0&-6&14&-11&3\\
    0&0&1&0&4&-11&10&-3\\
    0&0&0&1&-1&3&-3&1
    \end{array}\right).
    \end{aligned}
    \]

    On lit donc
    {: .fr-exo }

    因此读出
    {: .zh }

    \[
    \boxed{
    A^{-1}=
    \begin{pmatrix}
    4&-6&4&-1\\
    -6&14&-11&3\\
    4&-11&10&-3\\
    -1&3&-3&1
    \end{pmatrix}.}
    \]

    <strong>Remarque.</strong> Les pivots successifs valent tous \(1\), donc \(\det A=1\) : la matrice \(A\) est unimodulaire et son inverse est à coefficients entiers.
    {: .fr-exo }

    <strong>注。</strong>各主元都等于 \(1\)，故 \(\det A=1\)：矩阵 \(A\) 是幺模矩阵，其逆矩阵的元素全为整数。
    {: .zh }

### Exercice 6 <span class="heading-zh">练习 6</span>

<p class="exo-type">Système à paramètres　含参数的方程组</p>

Résoudre en discutant selon les valeurs de \(a\) et de \(b\) :
{: .fr-exo }

按 \(a\) 与 \(b\) 的取值讨论并求解：
{: .zh }

\[
\begin{cases}
ax+2z=2\\
5x+2y=1\\
x-2y+bz=3
\end{cases}
\]

!!! sol ""

    <strong>Solution.</strong> La matrice du système est
    {: .fr-exo }

    <strong>解答。</strong>方程组的系数矩阵为
    {: .zh }

    \[
    M(a,b)=\begin{pmatrix}a&0&2\\5&2&0\\1&-2&b\end{pmatrix},
    \qquad
    \det M(a,b)=2ab-24=2(ab-12).
    \]

    <strong>Cas \(ab\neq12\).</strong> La matrice est inversible : le système admet une solution unique. De \(5x+2y=1\) on tire \(y=\dfrac{1-5x}{2}\) ; en reportant dans la troisième équation, on obtient
    {: .fr-exo }

    <strong>情形 \(ab\neq12\)。</strong>矩阵可逆：方程组有唯一解。由 \(5x+2y=1\) 得 \(y=\dfrac{1-5x}{2}\)；代入第三个方程得
    {: .zh }

    \[
    x-2y+bz=3\iff 6x+bz=4.
    \]

    Avec \(z=\dfrac{2-ax}{2}\) (première équation), il vient
    {: .fr-exo }

    再由第一个方程得 \(z=\dfrac{2-ax}{2}\)，于是
    {: .zh }

    \[
    12x+2b-abx=8
    \iff
    x=\frac{8-2b}{12-ab}=\frac{2b-8}{ab-12}.
    \]

    puis
    {: .fr-exo }

    进而
    {: .zh }

    \[
    y=\frac{1-5x}{2}=\frac{ab-10b+28}{2(ab-12)},
    \qquad
    z=\frac{2-ax}{2}=\frac{4(a-3)}{ab-12}.
    \]

    Ainsi, pour \(ab\neq12\) :
    {: .fr-exo }

    因此，当 \(ab\neq12\) 时：
    {: .zh }

    \[
    \boxed{
    ab\neq12:\quad
    S=\left\{\left(\frac{2b-8}{ab-12},\ \frac{ab-10b+28}{2(ab-12)},\ \frac{4(a-3)}{ab-12}\right)\right\}.}
    \]

    <strong>Cas \(ab=12\).</strong> Alors \(\det M=0\). Comme \(ab=12\) entraîne \(a\neq0\), la première équation multipliée par \(3\) s'écrit \(3ax+6z=6\), tandis que \(6x+bz=4\) multipliée par \(\dfrac{a}{2}\) donne \(3ax+6z=2a\). Ces deux équations ne sont compatibles que si \(2a=6\), c'est-à-dire \(a=3\), puis \(b=4\).
    {: .fr-exo }

    <strong>情形 \(ab=12\)。</strong>此时 \(\det M=0\)。由 \(ab=12\) 知 \(a\neq0\)。第一个方程乘以 \(3\) 得 \(3ax+6z=6\)；而 \(6x+bz=4\) 乘以 \(\dfrac{a}{2}\) 得 \(3ax+6z=2a\)。两式相容当且仅当 \(2a=6\)，即 \(a=3\)，从而 \(b=4\)。
    {: .zh }

    <strong>Sous-cas \((a,b)=(3,4)\).</strong> Les équations se réduisent à \(3x+2z=2\) et \(5x+2y=1\) ; en posant \(x=t\),
    {: .fr-exo }

    <strong>子情形 \((a,b)=(3,4)\)。</strong>方程化为 \(3x+2z=2\) 与 \(5x+2y=1\)；令 \(x=t\)，得
    {: .zh }

    \[
    \boxed{
    (a,b)=(3,4):\quad
    S=\left\{\left(t,\ \frac{1-5t}{2},\ \frac{2-3t}{2}\right),\ t\in\mathbb{R}\right\}.}
    \]

    <strong>Sous-cas \(ab=12\) et \((a,b)\neq(3,4)\).</strong> Les deux équations ci-dessus sont incompatibles :
    {: .fr-exo }

    <strong>子情形 \(ab=12\) 且 \((a,b)\neq(3,4)\)。</strong>上面两式不相容：
    {: .zh }

    \[
    \boxed{S=\varnothing.}
    \]

    <strong>Bilan.</strong> Le système admet une solution unique si et seulement si \(ab\neq12\), une infinité de solutions (une droite affine) si \((a,b)=(3,4)\), et aucune solution si \(ab=12\) avec \((a,b)\neq(3,4)\).
    {: .fr-exo }

    <strong>结论。</strong>方程组有唯一解当且仅当 \(ab\neq12\)；当 \((a,b)=(3,4)\) 时有无穷多解（一条仿射直线）；当 \(ab=12\) 且 \((a,b)\neq(3,4)\) 时无解。
    {: .zh }

!!! warning "Vocabulaire clé<br><span class='zh-title'>重点词汇</span>"

    - <strong>matrice inversible</strong>：可逆矩阵
    - <strong>matrice inverse</strong>：逆矩阵
    - <strong>déterminant</strong>：行列式
    - <strong>comatrice (matrice des cofacteurs)</strong>：余子式矩阵（代数余子式矩阵）
    - <strong>cofacteur</strong>：代数余子式
    - <strong>transposée</strong>：转置
    - <strong>règle de Cramer</strong>：克拉默法则
    - <strong>système de Cramer</strong>：克拉默方程组
    - <strong>pivot de Gauss–Jordan</strong>：高斯–约当主元消元
    - <strong>opérations élémentaires sur les lignes</strong>：初等行变换
    - <strong>matrice hermitienne</strong>：埃尔米特矩阵
    - <strong>matrice de Vandermonde</strong>：范德蒙德矩阵
    - <strong>matrice de permutation</strong>：置换矩阵
    - <strong>condition nécessaire et suffisante</strong>：充分必要条件
    - <strong>discuter selon les valeurs de</strong>：按……的取值讨论
    - <strong>en déduire que</strong>：由此推出
    - <strong>vérifier que</strong>：验证
    - <strong>solution unique</strong>：唯一解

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

    <strong>Solution.</strong> La première équation est une combinaison des trois autres : \(4L_1=5L_2+L_3\) (pour les coefficients comme pour les seconds membres). Elle est donc redondante ; on conserve les équations \((2)\), \((3)\) et \((4)\). En posant \(w=2x+y\), le système se réécrit
    {: .fr-exo }

    <strong>解答。</strong>第一个方程是其余三个方程的线性组合：\(4L_1=5L_2+L_3\)（系数与右端项均成立），因而是多余的；只需保留方程 \((2)\)、\((3)\)、\((4)\)。令 \(w=2x+y\)，方程组化为
    {: .zh }

    \[
    \begin{cases}
    2w+z+2t+3u=4\\
    2w+3z+2t+u=0\\
    w+7z+3t+2u=1
    \end{cases}
    \]

    On élimine : \((3)-(2)\) donne \(2z-2u=-4\), soit \(z=u-2\). En reportant dans \((2)\) :
    {: .fr-exo }

    消元：\((3)-(2)\) 得 \(2z-2u=-4\)，即 \(z=u-2\)。代入 \((2)\)：
    {: .zh }

    \[
    2w+(u-2)+2t+3u=4\iff w+t+2u=3\iff w=3-t-2u.
    \]

    En reportant dans \((4)\) :
    {: .fr-exo }

    再代入 \((4)\)：
    {: .zh }

    \[
    (3-t-2u)+7(u-2)+3t+2u=1\iff 2t+7u=12.
    \]

    Les solutions réelles s'écrivent donc, avec deux paramètres \(\lambda,\mu\in\mathbb{R}\) :
    {: .fr-exo }

    因此实数解可写成（含两个参数 \(\lambda,\mu\in\mathbb{R}\)）：
    {: .zh }

    \[
    \boxed{
    \text{Solutions réelles :}\quad
    (x,y,z,t,u)=\left(\mu,\ \frac{3\lambda-6}{2}-2\mu,\ \lambda-2,\ \frac{12-7\lambda}{2},\ \lambda\right).}
    \]

    <strong>Recherche des solutions entières.</strong> On impose \(x,y,z,t,u\in\mathbb{Z}\). D'abord \(u=\lambda\in\mathbb{Z}\) ; ensuite \(t=\dfrac{12-7u}{2}\in\mathbb{Z}\) exige que \(u\) soit pair : en effet, \(12-7u\) doit être pair, donc \(7u\) aussi, donc \(u\) est pair. On pose \(u=2k\), \(k\in\mathbb{Z}\) :
    {: .fr-exo }

    <strong>求整数解。</strong>要求 \(x,y,z,t,u\in\mathbb{Z}\)。首先 \(u=\lambda\in\mathbb{Z}\)；其次 \(t=\dfrac{12-7u}{2}\in\mathbb{Z}\) 要求 \(u\) 为偶数：因为 \(12-7u\) 必须为偶数，故 \(7u\) 为偶数，从而 \(u\) 为偶数。令 \(u=2k\)，\(k\in\mathbb{Z}\)，则
    {: .zh }

    \[
    t=6-7k,\qquad z=2k-2,\qquad w=3k-3.
    \]

    Enfin \(2x+y=w\) avec \(x=m\in\mathbb{Z}\) donne \(y=3k-3-2m\). Toutes les solutions entières sont donc :
    {: .fr-exo }

    最后由 \(2x+y=w\) 及 \(x=m\in\mathbb{Z}\) 得 \(y=3k-3-2m\)。故全部整数解为：
    {: .zh }

    \[
    \boxed{
    (x,y,z,t,u)=\bigl(m,\ 3k-3-2m,\ 2k-2,\ 6-7k,\ 2k\bigr),
    \qquad (m,k)\in\mathbb{Z}^2.}
    \]

    <strong>Vérification.</strong> Pour \(k=m=0\), on obtient \((x,y,z,t,u)=(0,-3,-2,6,0)\), et les quatre équations donnent bien \(5\), \(4\), \(0\) et \(1\).
    {: .fr-exo }

    <strong>验证。</strong>当 \(k=m=0\) 时得 \((x,y,z,t,u)=(0,-3,-2,6,0)\)，四个方程确实分别给出 \(5\)、\(4\)、\(0\)、\(1\)。
    {: .zh }

!!! warning "Vocabulaire clé<br><span class='zh-title'>重点词汇</span>"

    - <strong>solutions entières</strong>：整数解
    - <strong>équation redondante</strong>：多余方程
    - <strong>combinaison linéaire</strong>：线性组合
    - <strong>paramètre entier</strong>：整数参数
    - <strong>parité</strong>：奇偶性
    - <strong>inconnue libre</strong>：自由未知量
    - <strong>système sous-déterminé</strong>：欠定方程组
    - <strong>ensemble des solutions</strong>：解集
    - <strong>condition de compatibilité</strong>：相容条件
    - <strong>système incompatible</strong>：不相容方程组
    - <strong>poser</strong>：令
    - <strong>en reportant dans</strong>：代入……
    - <strong>pour tout entier</strong>：对任意整数
    - <strong>couple d'entiers</strong>：整数对
