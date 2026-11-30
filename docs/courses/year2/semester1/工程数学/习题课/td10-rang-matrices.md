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

<p class="exo-type">Rang à déterminer　求矩阵的秩</p>

Déterminer le rang des matrices suivantes :
{: .fr-exo }

求下列矩阵的秩：
{: .zh }

\[
\text{(a)}\
\begin{pmatrix}2&-3&-4\\3&1&5\\-1&0&-1\\0&2&4\end{pmatrix}
\]

\[
\text{(b)}\
\begin{pmatrix}1&-2&-2&0\\1&0&-2&2\\1&2&2&-2\\1&-3&-6&5\end{pmatrix}
\]

\[
\text{(c)}\
\begin{pmatrix}1&1&1&1&1\\2&-1&3&1&-2\\1&2&4&-1&5\\3&9&11&-2&19\end{pmatrix}
\]

!!! sol ""

    <strong>Solution.</strong> On échelonne chaque matrice par opérations élémentaires sur les lignes ; le rang est le nombre de lignes non nulles de la forme échelonnée obtenue.
    {: .fr-exo }

    <strong>解答。</strong>对每个矩阵作初等行变换化为行阶梯形；其秩等于所得阶梯形中非零行的个数。
    {: .zh }

    <strong>(a)</strong> On échange \(L_1\) et \(L_3\), on multiplie la nouvelle première ligne par \(-1\), puis on élimine sous le pivot :
    {: .fr-exo }

    <strong>(a)</strong> 交换 \(L_1\) 与 \(L_3\)，将新的第一行乘以 \(-1\)，然后在主元下方消元：
    {: .zh }

    \[
    \begin{aligned}
    A&=\begin{pmatrix}2&-3&-4\\3&1&5\\-1&0&-1\\0&2&4\end{pmatrix}
    \xrightarrow{\textstyle\begin{array}{l}L_1\leftrightarrow L_3\\ L_1\leftarrow -L_1\\ L_2\leftarrow L_2-3L_1\\ L_3\leftarrow L_3-2L_1\end{array}}
    \begin{pmatrix}1&0&1\\0&1&2\\0&-3&-6\\0&2&4\end{pmatrix}\\
    &\xrightarrow{\textstyle\begin{array}{l}L_3\leftarrow L_3+3L_2\\ L_4\leftarrow L_4-2L_2\end{array}}
    \begin{pmatrix}1&0&1\\0&1&2\\0&0&0\\0&0&0\end{pmatrix}.
    \end{aligned}
    \]

    La forme échelonnée comporte deux lignes non nulles, donc
    {: .fr-exo }

    阶梯形有两个非零行，因此
    {: .zh }

    \[
    \boxed{\operatorname{rg}(A)=2.}
    \]

    <strong>(b)</strong> On élimine sous le premier pivot, puis sous le deuxième :
    {: .fr-exo }

    <strong>(b)</strong> 先在第一个主元下方消元，再在第二个主元下方消元：
    {: .zh }

    \[
    \begin{aligned}
    B&=\begin{pmatrix}1&-2&-2&0\\1&0&-2&2\\1&2&2&-2\\1&-3&-6&5\end{pmatrix}
    \xrightarrow{\textstyle\begin{array}{l}L_2\leftarrow L_2-L_1\\ L_3\leftarrow L_3-L_1\\ L_4\leftarrow L_4-L_1\end{array}}
    \begin{pmatrix}1&-2&-2&0\\0&2&0&2\\0&4&4&-2\\0&-1&-4&5\end{pmatrix}\\
    &\xrightarrow{\textstyle\begin{array}{l}L_3\leftarrow L_3-2L_2\\ L_4\leftarrow 2L_4+L_2\end{array}}
    \begin{pmatrix}1&-2&-2&0\\0&2&0&2\\0&0&4&-6\\0&0&-8&12\end{pmatrix}
    \xrightarrow{\textstyle L_4\leftarrow L_4+2L_3}
    \begin{pmatrix}1&-2&-2&0\\0&2&0&2\\0&0&4&-6\\0&0&0&0\end{pmatrix}.
    \end{aligned}
    \]

    Trois lignes non nulles subsistent :
    {: .fr-exo }

    剩下三个非零行：
    {: .zh }

    \[
    \boxed{\operatorname{rg}(B)=3.}
    \]

    <strong>(c\)</strong> On élimine sous le premier pivot, on échange \(L_2\) et \(L_3\), puis on poursuit l'échelonnement :
    {: .fr-exo }

    <strong>(c\)</strong> 先在第一个主元下方消元，交换 \(L_2\) 与 \(L_3\)，再继续消元：
    {: .zh }

    \[
    \begin{aligned}
    C&=\begin{pmatrix}1&1&1&1&1\\2&-1&3&1&-2\\1&2&4&-1&5\\3&9&11&-2&19\end{pmatrix}
    \xrightarrow{\textstyle\begin{array}{l}L_2\leftarrow L_2-2L_1\\ L_3\leftarrow L_3-L_1\\ L_4\leftarrow L_4-3L_1\end{array}}
    \begin{pmatrix}1&1&1&1&1\\0&-3&1&-1&-4\\0&1&3&-2&4\\0&6&8&-5&16\end{pmatrix}\\
    &\xrightarrow{\textstyle\begin{array}{l}L_2\leftrightarrow L_3\\ L_3\leftarrow L_3+3L_2\\ L_4\leftarrow L_4-6L_2\end{array}}
    \begin{pmatrix}1&1&1&1&1\\0&1&3&-2&4\\0&0&10&-7&8\\0&0&-10&7&-8\end{pmatrix}
    \xrightarrow{\textstyle L_4\leftarrow L_4+L_3}
    \begin{pmatrix}1&1&1&1&1\\0&1&3&-2&4\\0&0&10&-7&8\\0&0&0&0&0\end{pmatrix}.
    \end{aligned}
    \]

    La forme échelonnée comporte trois lignes non nulles :
    {: .fr-exo }

    阶梯形有三个非零行：
    {: .zh }

    \[
    \boxed{\operatorname{rg}(C)=3.}
    \]

    En résumé :
    {: .fr-exo }

    综上所述：
    {: .zh }

    \[
    \boxed{\operatorname{rg}(A)=2,\qquad \operatorname{rg}(B)=3,\qquad \operatorname{rg}(C)=3.}
    \]

### Exercice 2 <span class="heading-zh">练习 2</span>

<p class="exo-type">Matrice à paramètre　含参数的矩阵</p>

Soient \(n\in\mathbb{N}^*\) et \(a\in\mathbb{C}\). On considère la matrice \(A=(a_{i,j})\in\mathcal{M}_n(\mathbb{C})\) définie par \(a_{i,j}=1\) si \(i=j\) et \(a_{i,j}=a\) si \(i\neq j\). Déterminer le rang de \(A\) en discutant suivant les valeurs de \(a\) et de \(n\).
{: .fr-exo }

设 \(n\in\mathbb{N}^*\)、\(a\in\mathbb{C}\)。考虑矩阵 \(A=(a_{i,j})\in\mathcal{M}_n(\mathbb{C})\)，其定义为：当 \(i=j\) 时 \(a_{i,j}=1\)，当 \(i\neq j\) 时 \(a_{i,j}=a\)。按 \(a\) 与 \(n\) 的取值讨论，确定 \(A\) 的秩。
{: .zh }

!!! sol ""

    <strong>Solution.</strong> On écrit \(A=aJ_n+(1-a)I_n\), où \(J_n\in\mathcal{M}_n(\mathbb{C})\) est la matrice dont tous les coefficients valent \(1\).
    {: .fr-exo }

    <strong>解答。</strong>记 \(A=aJ_n+(1-a)I_n\)，其中 \(J_n\in\mathcal{M}_n(\mathbb{C})\) 为全 1 矩阵。
    {: .zh }

    <strong>Cas \(a=1\).</strong> Alors \(A=J_n\) : toutes les colonnes sont égales à la colonne non nulle \(\mathbf{1}=(1,\dots,1)^{\mathsf{T}}\). Donc
    {: .fr-exo }

    <strong>情形 \(a=1\)。</strong>此时 \(A=J_n\)：所有列都等于非零列向量 \(\mathbf{1}=(1,\dots,1)^{\mathsf{T}}\)。故
    {: .zh }

    \[
    \boxed{a=1\ \Longrightarrow\ \operatorname{rg}(A)=1.}
    \]

    <strong>Cas \(a\neq1\).</strong> Déterminons le noyau de \(A\). Pour \(X=(x_1,\dots,x_n)^{\mathsf{T}}\) et \(\sigma=\sum_{j=1}^{n}x_j\), la \(i\)-ème coordonnée de \(AX\) vaut
    {: .fr-exo }

    <strong>情形 \(a\neq1\)。</strong>求 \(A\) 的核。对 \(X=(x_1,\dots,x_n)^{\mathsf{T}}\)，记 \(\sigma=\sum_{j=1}^{n}x_j\)，则 \(AX\) 的第 \(i\) 个分量为
    {: .zh }

    \[
    (AX)_i=x_i+a\sum_{j\neq i}x_j=(1-a)x_i+a\sigma.
    \]

    Ainsi \(AX=0\) si et seulement si \((1-a)x_i=-a\sigma\) pour tout \(i\) : comme \(1-a\neq0\), toutes les coordonnées de \(X\) sont égales. Le noyau est donc contenu dans la droite \(\operatorname{Vect}(\mathbf{1})\). Or, pour \(X=c\,\mathbf{1}\), on a \(\sigma=nc\) et
    {: .fr-exo }

    因此 \(AX=0\) 当且仅当对一切 \(i\) 有 \((1-a)x_i=-a\sigma\)：由于 \(1-a\neq0\)，\(X\) 的各分量都相等。故核包含于直线 \(\operatorname{Vect}(\mathbf{1})\) 中。而对于 \(X=c\,\mathbf{1}\)，有 \(\sigma=nc\)，且
    {: .zh }

    \[
    AX=0\iff (1-a)c+anc=0\iff c\bigl(1+(n-1)a\bigr)=0.
    \]

    Par conséquent : si \(1+(n-1)a\neq0\), alors \(\ker A=\{0\}\) et \(\operatorname{rg}(A)=n\) ; si \(1+(n-1)a=0\), alors \(\ker A=\operatorname{Vect}(\mathbf{1})\) est de dimension \(1\) et \(\operatorname{rg}(A)=n-1\).
    {: .fr-exo }

    因此：若 \(1+(n-1)a\neq0\)，则 \(\ker A=\{0\}\)，\(\operatorname{rg}(A)=n\)；若 \(1+(n-1)a=0\)，则 \(\ker A=\operatorname{Vect}(\mathbf{1})\) 的维数为 \(1\)，\(\operatorname{rg}(A)=n-1\)。
    {: .zh }

    <strong>Vérification par le déterminant.</strong> Le vecteur \(\mathbf{1}\) est vecteur propre de \(A\) pour la valeur propre \(1+(n-1)a\) ; tout vecteur orthogonal à \(\mathbf{1}\) est vecteur propre pour la valeur propre \(1-a\), de multiplicité \(n-1\). Donc
    {: .fr-exo }

    <strong>用行列式验证。</strong>向量 \(\mathbf{1}\) 是 \(A\) 关于特征值 \(1+(n-1)a\) 的特征向量；与 \(\mathbf{1}\) 正交的一切向量都是关于特征值 \(1-a\) 的特征向量（重数为 \(n-1\)）。故
    {: .zh }

    \[
    \det A=\bigl(1+(n-1)a\bigr)(1-a)^{n-1}.
    \]

    On retrouve bien \(\det A\neq0\) lorsque \(a\neq1\) et \(a\neq-\dfrac{1}{n-1}\), et \(\det A=0\) sinon (pour \(n\geqslant2\)).
    {: .fr-exo }

    确实得到：当 \(a\neq1\) 且 \(a\neq-\dfrac{1}{n-1}\) 时 \(\det A\neq0\)，其余情形（\(n\geqslant2\)）\(\det A=0\)。
    {: .zh }

    <strong>Bilan.</strong> Pour \(n=1\), la matrice \(A=(1)\) est de rang \(1\) quelle que soit la valeur de \(a\). Pour \(n\geqslant2\) :
    {: .fr-exo }

    <strong>结论。</strong>当 \(n=1\) 时，矩阵 \(A=(1)\) 对任何 \(a\) 的秩都为 \(1\)。当 \(n\geqslant2\) 时：
    {: .zh }

    \[
    \boxed{
    \begin{aligned}
    n=1 &: \quad \operatorname{rg}(A)=1\quad\text{pour tout } a\in\mathbb{C};\\
    n\geqslant2 &: \quad
    \begin{cases}
    \operatorname{rg}(A)=1 & \text{si } a=1,\\[2pt]
    \operatorname{rg}(A)=n-1 & \text{si } a=-\dfrac{1}{n-1},\\[6pt]
    \operatorname{rg}(A)=n & \text{sinon}.
    \end{cases}
    \end{aligned}}
    \]

### Exercice 3 <span class="heading-zh">练习 3</span>

<p class="exo-type">Rang et système à paramètre　秩与含参数方程组</p>

Soient \(\lambda\in\mathbb{R}\) et \((a,b,c)\in\mathbb{R}^3\). On considère le système linéaire
{: .fr-exo }

设 \(\lambda\in\mathbb{R}\)、\((a,b,c)\in\mathbb{R}^3\)。考虑线性方程组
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

    通过确定系数矩阵的秩，求使该方程组没有唯一解的 \(\lambda\) 值。
    {: .zh }

    !!! sol ""

        <strong>Solution.</strong> La matrice associée est
        {: .fr-exo }

        <strong>解答。</strong>系数矩阵为
        {: .zh }

        \[
        M(\lambda)=\begin{pmatrix}-(4+\lambda)&-2&-5\\1&-(1+\lambda)&1\\2&2&3-\lambda\end{pmatrix}.
        \]

        En développant son déterminant par rapport à la première ligne :
        {: .fr-exo }

        按第一行展开其行列式：
        {: .zh }

        \[
        \begin{aligned}
        \det M(\lambda)
        &=-(4+\lambda)\bigl(-(1+\lambda)(3-\lambda)-2\bigr)+2(1-\lambda)-5(4+2\lambda)\\
        &=-\lambda^3-2\lambda^2+\lambda+2
        =-(\lambda+2)(\lambda-1)(\lambda+1).
        \end{aligned}
        \]

        La matrice \(M(\lambda)\) est carrée d'ordre \(3\) : le système admet une solution unique si et seulement si \(\operatorname{rg} M(\lambda)=3\), c'est-à-dire \(\det M(\lambda)\neq0\). Or \(\det M(\lambda)=0\) exactement pour \(\lambda\in\{-2,-1,1\}\). Pour ces trois valeurs, \(\operatorname{rg} M(\lambda)\leqslant2<3\) : le système n'a pas de solution unique (il est soit incompatible, soit d'ensemble de solutions de dimension au moins \(1\)).
        {: .fr-exo }

        矩阵 \(M(\lambda)\) 为 \(3\) 阶方阵：方程组有唯一解当且仅当 \(\operatorname{rg} M(\lambda)=3\)，即 \(\det M(\lambda)\neq0\)。而 \(\det M(\lambda)=0\) 当且仅当 \(\lambda\in\{-2,-1,1\}\)。对这三个值，\(\operatorname{rg} M(\lambda)\leqslant2<3\)：方程组没有唯一解（或不相容，或解集维数至少为 \(1\)）。
        {: .zh }

        \[
        \boxed{\text{Le système n'a pas de solution unique }\iff \lambda\in\{-2,-1,1\}.}
        \]

2. On suppose \(a=b=c=0\) ; pour chacune des valeurs de \(\lambda\) précédemment trouvées, déterminer l'ensemble solution associé.
    {: .fr-exo }

    设 \(a=b=c=0\)；对前面求得的每个 \(\lambda\) 值，确定相应的解集。
    {: .zh }

    !!! sol ""

        <strong>Solution.</strong> Le système est alors homogène et son ensemble de solutions est \(\ker M(\lambda)\). On échelonne pour chaque valeur.
        {: .fr-exo }

        <strong>解答。</strong>此时方程组为齐次方程组，其解集为 \(\ker M(\lambda)\)。对每个值作行变换：
        {: .zh }

        <strong>Pour \(\lambda=1\) :</strong>
        {: .fr-exo }

        <strong>当 \(\lambda=1\) 时：</strong>
        {: .zh }

        \[
        M(1)=\begin{pmatrix}-5&-2&-5\\1&-2&1\\2&2&2\end{pmatrix}
        \xrightarrow{\textstyle\begin{array}{l}L_1\leftrightarrow L_2\\ L_2\leftarrow L_2+5L_1\\ L_3\leftarrow L_3-2L_1\end{array}}
        \begin{pmatrix}1&-2&1\\0&-12&0\\0&6&0\end{pmatrix}
        \]

        d'où \(y=0\) et \(x+z=0\) :
        {: .fr-exo }

        由此 \(y=0\) 且 \(x+z=0\)：
        {: .zh }

        \[
        \boxed{S_1=\{(t,0,-t),\ t\in\mathbb{R}\}=\operatorname{Vect}\bigl((1,0,-1)\bigr).}
        \]

        <strong>Pour \(\lambda=-1\) :</strong>
        {: .fr-exo }

        <strong>当 \(\lambda=-1\) 时：</strong>
        {: .zh }

        \[
        M(-1)=\begin{pmatrix}-3&-2&-5\\1&0&1\\2&2&4\end{pmatrix}
        \xrightarrow{\textstyle\begin{array}{l}L_1\leftrightarrow L_2\\ L_2\leftarrow L_2+3L_1\\ L_3\leftarrow L_3-2L_1\end{array}}
        \begin{pmatrix}1&0&1\\0&-2&-2\\0&2&2\end{pmatrix}
        \]

        d'où \(x+z=0\) et \(y+z=0\) :
        {: .fr-exo }

        由此 \(x+z=0\) 且 \(y+z=0\)：
        {: .zh }

        \[
        \boxed{S_{-1}=\{(t,t,-t),\ t\in\mathbb{R}\}=\operatorname{Vect}\bigl((1,1,-1)\bigr).}
        \]

        <strong>Pour \(\lambda=-2\) :</strong>
        {: .fr-exo }

        <strong>当 \(\lambda=-2\) 时：</strong>
        {: .zh }

        \[
        M(-2)=\begin{pmatrix}-2&-2&-5\\1&1&1\\2&2&5\end{pmatrix}
        \xrightarrow{\textstyle\begin{array}{l}L_1\leftrightarrow L_2\\ L_2\leftarrow L_2+2L_1\\ L_3\leftarrow L_3-2L_1\end{array}}
        \begin{pmatrix}1&1&1\\0&0&-3\\0&0&3\end{pmatrix}
        \]

        d'où \(z=0\) et \(x+y=0\) :
        {: .fr-exo }

        由此 \(z=0\) 且 \(x+y=0\)：
        {: .zh }

        \[
        \boxed{S_{-2}=\{(t,-t,0),\ t\in\mathbb{R}\}=\operatorname{Vect}\bigl((1,-1,0)\bigr).}
        \]

        Dans chaque cas le rang vaut \(2\), donc l'ensemble des solutions est une droite vectorielle de \(\mathbb{R}^3\).
        {: .fr-exo }

        每种情形的秩都为 \(2\)，故解集是 \(\mathbb{R}^3\) 中的一条过原点的直线。
        {: .zh }

### Exercice 4 <span class="heading-zh">练习 4</span>

<p class="exo-type">Vandermonde　范德蒙德矩阵</p>

Résoudre le système suivant en discutant suivant les valeurs de \(a\), \(b\) et \(c\) :
{: .fr-exo }

按 \(a\)、\(b\)、\(c\) 的取值讨论并求解下列方程组：
{: .zh }

\[
\begin{cases}
x+y+z=1\\
ax+by+cz=1\\
a^2x+b^2y+c^2z=1
\end{cases}
\]

!!! sol ""

    <strong>Solution.</strong> La matrice du système est une matrice de Vandermonde :
    {: .fr-exo }

    <strong>解答。</strong>方程组的系数矩阵为范德蒙德矩阵：
    {: .zh }

    \[
    V=\begin{pmatrix}1&1&1\\a&b&c\\a^2&b^2&c^2\end{pmatrix},
    \qquad
    \det V=(b-a)(c-a)(c-b).
    \]

    <strong>Cas 1 : \(a\), \(b\), \(c\) deux à deux distincts.</strong> Alors \(\det V\neq0\) : le système est de Cramer. Pour \(P(t)=x+yt+zt^2\), les trois équations s'écrivent \(P(a)=P(b)=P(c)=1\). Le polynôme \(P-1\) est de degré au plus \(2\) et admet trois racines distinctes, donc \(P=1\) :
    {: .fr-exo }

    <strong>情形 1：\(a\)、\(b\)、\(c\) 两两互异。</strong>此时 \(\det V\neq0\)，方程组为克拉默方程组。令 \(P(t)=x+yt+zt^2\)，三个方程即 \(P(a)=P(b)=P(c)=1\)。多项式 \(P-1\) 的次数不超过 \(2\) 却有三个互异根，故 \(P=1\)：
    {: .zh }

    \[
    \boxed{S=\{(1,0,0)\}.}
    \]

    <strong>Cas 2 : \(a=b=c\).</strong> Les trois équations sont identiques et se réduisent à
    {: .fr-exo }

    <strong>情形 2：\(a=b=c\)。</strong>三个方程完全相同，化为
    {: .zh }

    \[
    x+ay+a^2z=1,
    \]

    qui définit un plan affine de \(\mathbb{R}^3\) :
    {: .fr-exo }

    它定义 \(\mathbb{R}^3\) 中的一个仿射平面：
    {: .zh }

    \[
    \boxed{S=\{(x,y,z)\in\mathbb{R}^3 : x+ay+a^2z=1\}.}
    \]

    <strong>Cas 3 : exactement deux des trois nombres sont égaux.</strong> Notons \(r\) la valeur double et \(s\) la valeur restante (\(r\neq s\)). Les deux équations distinctes sont
    {: .fr-exo }

    <strong>情形 3：三个数中恰有两个相等。</strong>记 \(r\) 为二重值，\(s\) 为另一个值（\(r\neq s\)）。两个不同的方程为
    {: .zh }

    \[
    x+ry+r^2z=1,\qquad x+sy+s^2z=1.
    \]

    Par différence, \((r-s)\bigl(y+(r+s)z\bigr)=0\), d'où \(y=-(r+s)z\), puis \(x=1-ry-r^2z=1+rsz\). Ainsi
    {: .fr-exo }

    两式相减得 \((r-s)\bigl(y+(r+s)z\bigr)=0\)，故 \(y=-(r+s)z\)，进而 \(x=1-ry-r^2z=1+rsz\)。因此
    {: .zh }

    \[
    \boxed{S=\{(1+rst,\,-(r+s)t,\,t),\ t\in\mathbb{R}\}.}
    \]

    En particulier : si \(a=b\neq c\), alors \(r=a\) et \(s=c\) ; si \(b=c\neq a\), alors \(r=b\) et \(s=a\) ; si \(a=c\neq b\), alors \(r=a\) et \(s=b\).
    {: .fr-exo }

    具体地：若 \(a=b\neq c\)，则 \(r=a\)、\(s=c\)；若 \(b=c\neq a\)，则 \(r=b\)、\(s=a\)；若 \(a=c\neq b\)，则 \(r=a\)、\(s=b\)。
    {: .zh }

    On vérifie que la solution \((1,0,0)\) du cas 1 s'obtient aussi pour \(t=0\) dans les cas 2 et 3 : les formules sont cohérentes.
    {: .fr-exo }

    可以验证：情形 1 的解 \((1,0,0)\) 在情形 2、3 中对应于参数 \(t=0\)，各公式彼此相容。
    {: .zh }

### Exercice 5 <span class="heading-zh">练习 5</span>

<p class="exo-type">Systèmes à résoudre　求解线性方程组</p>

Résoudre les systèmes linéaires suivants :
{: .fr-exo }

求解下列线性方程组：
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

\[
\text{(b)}\quad
\begin{cases}
x-2y+z-3t=1\\
2x+y-z+t=-1
\end{cases}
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

!!! sol ""

    <strong>(a)</strong> On écrit la matrice augmentée et on échelonne :
    {: .fr-exo }

    <strong>(a)</strong> 写出增广矩阵并消元：
    {: .zh }

    \[
    \begin{aligned}
    &\left(\begin{array}{ccc|c}
    2&3&-2&5\\
    1&-2&3&2\\
    4&-1&4&\lambda
    \end{array}\right)
    \xrightarrow{\textstyle\begin{array}{l}L_1\leftarrow L_1-2L_2\\ L_3\leftarrow L_3-4L_2\end{array}}
    \left(\begin{array}{ccc|c}
    0&7&-8&1\\
    1&-2&3&2\\
    0&7&-8&\lambda-8
    \end{array}\right)\\
    &\xrightarrow{\textstyle L_3\leftarrow L_3-L_1}
    \left(\begin{array}{ccc|c}
    0&7&-8&1\\
    1&-2&3&2\\
    0&0&0&\lambda-9
    \end{array}\right)
    \end{aligned}
    \]

    La dernière ligne s'écrit \(0=\lambda-9\) : si \(\lambda\neq9\), le système est incompatible ; si \(\lambda=9\), elle est triviale et le rang vaut \(2\) pour \(3\) inconnues, d'où une infinité de solutions (une droite affine). Pour \(\lambda=9\), les équations restantes sont \(7y-8z=1\) et \(x-2y+3z=2\) ; en posant \(z=t\),
    {: .fr-exo }

    最后一行即 \(0=\lambda-9\)：若 \(\lambda\neq9\)，方程组不相容；若 \(\lambda=9\)，该行是平凡的，秩为 \(2\) 而未知量有 \(3\) 个，故有无穷多解（一条仿射直线）。当 \(\lambda=9\) 时，剩余方程为 \(7y-8z=1\) 与 \(x-2y+3z=2\)；令 \(z=t\)，得
    {: .zh }

    \[
    y=\frac{1+8t}{7},\qquad x=2+2y-3z=\frac{16-5t}{7}.
    \]

    \[
    \boxed{
    \begin{aligned}
    \lambda\neq9 &: \quad S=\varnothing,\\
    \lambda=9 &: \quad S=\left\{\left(\frac{16-5t}{7},\ \frac{1+8t}{7},\ t\right),\ t\in\mathbb{R}\right\}.
    \end{aligned}}
    \]

    <strong>(b)</strong> On échelonne la matrice augmentée :
    {: .fr-exo }

    <strong>(b)</strong> 对增广矩阵消元：
    {: .zh }

    \[
    \left(\begin{array}{cccc|c}
    1&-2&1&-3&1\\
    2&1&-1&1&-1
    \end{array}\right)
    \xrightarrow{\textstyle L_2\leftarrow L_2-2L_1}
    \left(\begin{array}{cccc|c}
    1&-2&1&-3&1\\
    0&5&-3&7&-3
    \end{array}\right)
    \]

    Les deux lignes sont non proportionnelles, donc le rang vaut \(2\) : il y a \(4-2=2\) inconnues libres. En prenant \(z=s\) et \(t=u\),
    {: .fr-exo }

    两行不成比例，故秩为 \(2\)：有 \(4-2=2\) 个自由未知量。令 \(z=s\)、\(t=u\)，得
    {: .zh }

    \[
    5y=3s-7u-3,\qquad y=\frac{3s-7u-3}{5},\qquad
    x=1+2y-s+3u=\frac{s+u-1}{5}.
    \]

    \[
    \boxed{S=\left\{\left(\frac{s+u-1}{5},\ \frac{3s-7u-3}{5},\ s,\ u\right),\ (s,u)\in\mathbb{R}^2\right\}.}
    \]

    <strong>(c\)</strong> On échelonne la matrice augmentée :
    {: .fr-exo }

    <strong>(c\)</strong> 对增广矩阵消元：
    {: .zh }

    \[
    \begin{aligned}
    &\left(\begin{array}{ccc|c}
    1&2&-3&4\\
    1&3&-1&11\\
    2&5&-5&13\\
    1&4&1&18
    \end{array}\right)
    \xrightarrow{\textstyle\begin{array}{l}L_2\leftarrow L_2-L_1\\ L_3\leftarrow L_3-2L_1\\ L_4\leftarrow L_4-L_1\end{array}}
    \left(\begin{array}{ccc|c}
    1&2&-3&4\\
    0&1&2&7\\
    0&1&1&5\\
    0&2&4&14
    \end{array}\right)\\
    &\xrightarrow{\textstyle\begin{array}{l}L_3\leftarrow L_3-L_2\\ L_4\leftarrow L_4-2L_2\end{array}}
    \left(\begin{array}{ccc|c}
    1&2&-3&4\\
    0&1&2&7\\
    0&0&-1&-2\\
    0&0&0&0
    \end{array}\right)
    \end{aligned}
    \]

    On en déduit \(z=2\), puis \(y=7-2z=3\), puis \(x=4-2y+3z=4\). Le rang vaut \(3\), égal au nombre d'inconnues : la solution est unique.
    {: .fr-exo }

    由此得 \(z=2\)，再得 \(y=7-2z=3\)，最后 \(x=4-2y+3z=4\)。秩为 \(3\)，等于未知量个数：解唯一。
    {: .zh }

    \[
    \boxed{S=\{(4,3,2)\}.}
    \]

    <strong>Remarque.</strong> La quatrième équation du système (c\) est redondante : elle s'écrit \(L_4=2L_2-L_1\) sur la matrice augmentée.
    {: .fr-exo }

    <strong>注。</strong>方程组 (c\) 的第四个方程是多余的：在增广矩阵上它满足 \(L_4=2L_2-L_1\)。
    {: .zh }

!!! warning "Vocabulaire clé<br><span class='zh-title'>重点词汇</span>"

    - <strong>rang d'une matrice</strong>：矩阵的秩
    - <strong>forme échelonnée</strong>：行阶梯形
    - <strong>opérations élémentaires sur les lignes</strong>：初等行变换
    - <strong>pivot</strong>：主元
    - <strong>matrice inversible</strong>：可逆矩阵
    - <strong>noyau d'une matrice</strong>：矩阵的核
    - <strong>matrice augmentée</strong>：增广矩阵
    - <strong>système compatible</strong>：相容方程组
    - <strong>système incompatible</strong>：不相容方程组
    - <strong>ensemble des solutions</strong>：解集
    - <strong>inconnue libre</strong>：自由未知量
    - <strong>discuter suivant les valeurs de</strong>：按……的取值讨论
    - <strong>matrice de Vandermonde</strong>：范德蒙德矩阵
    - <strong>système de Cramer</strong>：克拉默方程组
    - <strong>droite affine</strong>：仿射直线
    - <strong>plan affine</strong>：仿射平面
    - <strong>vecteur propre</strong>：特征向量

## Exercices supplémentaires <span class="heading-zh">补充习题</span>

### Exercice 6 <span class="heading-zh">练习 6</span>

<p class="exo-type">Système à paramètre　含参数方程组</p>

Résoudre le système suivant en discutant suivant les valeurs du paramètre complexe \(a\) :
{: .fr-exo }

按复参数 \(a\) 的取值讨论并求解下列方程组：
{: .zh }

\[
\begin{cases}
x-ay+a^2z=a\\
ax-a^2y+az=1\\
ax+y-a^3z=1
\end{cases}
\]

!!! sol ""

    <strong>Solution.</strong> La matrice du système est
    {: .fr-exo }

    <strong>解答。</strong>方程组的系数矩阵为
    {: .zh }

    \[
    M(a)=\begin{pmatrix}1&-a&a^2\\a&-a^2&a\\a&1&-a^3\end{pmatrix}.
    \]

    Un calcul de déterminant donne
    {: .fr-exo }

    计算行列式得
    {: .zh }

    \[
    \det M(a)=a^5-a=a(a-1)(a+1)(a^2+1).
    \]

    Les racines complexes de \(\det M(a)\) sont donc \(0\), \(1\), \(-1\), \(i\) et \(-i\).
    {: .fr-exo }

    故 \(\det M(a)\) 的复根为 \(0\)、\(1\)、\(-1\)、\(i\)、\(-i\)。
    {: .zh }

    <strong>Cas \(a\notin\{0,1,-1,i,-i\}\).</strong> La matrice est inversible : la solution est unique. De la première équation, \(x=a+ay-a^2z\). En reportant dans la deuxième,
    {: .fr-exo }

    <strong>情形 \(a\notin\{0,1,-1,i,-i\}\)。</strong>矩阵可逆，解唯一。由第一个方程得 \(x=a+ay-a^2z\)。代入第二个方程得
    {: .zh }

    \[
    a^2+a(1-a^2)z=1\iff a(1-a^2)z=1-a^2,
    \]

    d'où \(z=\dfrac{1}{a}\) car \(a\neq0\) et \(a^2\neq1\). En reportant dans la troisième équation,
    {: .fr-exo }

    由于 \(a\neq0\) 且 \(a^2\neq1\)，故 \(z=\dfrac{1}{a}\)。再代入第三个方程得
    {: .zh }

    \[
    y(1+a^2)+a^2-2a^3z=1\iff y(1+a^2)=1+a^2,
    \]

    d'où \(y=1\) car \(a^2\neq-1\). Enfin \(x=a+a-a=a\).
    {: .fr-exo }

    由于 \(a^2\neq-1\)，故 \(y=1\)。最后 \(x=a+a-a=a\)。
    {: .zh }

    \[
    \boxed{a\notin\{0,\pm1,\pm i\}:\quad S=\left\{\left(a,1,\frac{1}{a}\right)\right\}.}
    \]

    <strong>Cas \(a=1\).</strong> Les trois équations deviennent
    {: .fr-exo }

    <strong>情形 \(a=1\)。</strong>三个方程变为
    {: .zh }

    \[
    x-y+z=1,\qquad x-y+z=1,\qquad x+y-z=1.
    \]

    Les deux premières sont identiques ; en ajoutant la première et la troisième, \(2x=2\), donc \(x=1\), puis \(y=z\).
    {: .fr-exo }

    前两个方程相同；将第一个与第三个相加得 \(2x=2\)，故 \(x=1\)，进而 \(y=z\)。
    {: .zh }

    \[
    \boxed{a=1:\quad S=\{(1,t,t),\ t\in\mathbb{C}\}.}
    \]

    <strong>Cas \(a=-1\).</strong> Les équations deviennent
    {: .fr-exo }

    <strong>情形 \(a=-1\)。</strong>方程变为
    {: .zh }

    \[
    x+y+z=-1,\qquad -x-y-z=1,\qquad -x+y+z=1.
    \]

    Les deux premières sont équivalentes ; en ajoutant la première et la troisième, \(2y+2z=0\), donc \(y=-z\), puis \(x=-1\).
    {: .fr-exo }

    前两个方程等价；将第一个与第三个相加得 \(2y+2z=0\)，故 \(y=-z\)，进而 \(x=-1\)。
    {: .zh }

    \[
    \boxed{a=-1:\quad S=\{(-1,t,-t),\ t\in\mathbb{C}\}.}
    \]

    <strong>Cas \(a=0\).</strong> La deuxième équation devient \(0=1\), donc le système est incompatible :
    {: .fr-exo }

    <strong>情形 \(a=0\)。</strong>第二个方程变为 \(0=1\)，故方程组不相容：
    {: .zh }

    \[
    \boxed{a=0:\quad S=\varnothing.}
    \]

    <strong>Cas \(a=i\).</strong> Les équations deviennent
    {: .fr-exo }

    <strong>情形 \(a=i\)。</strong>方程变为
    {: .zh }

    \[
    x-iy-z=i,\qquad ix+y+iz=1,\qquad ix+y+iz=1.
    \]

    De la première équation, \(x=i+iy+z\) ; en reportant dans la deuxième, \(-1+2iz=1\), donc \(z=\dfrac{1}{i}=-i\), puis \(x=iy\).
    {: .fr-exo }

    由第一个方程得 \(x=i+iy+z\)；代入第二个方程得 \(-1+2iz=1\)，故 \(z=\dfrac{1}{i}=-i\)，进而 \(x=iy\)。
    {: .zh }

    \[
    \boxed{a=i:\quad S=\{(it,t,-i),\ t\in\mathbb{C}\}.}
    \]

    <strong>Cas \(a=-i\).</strong> Les équations deviennent
    {: .fr-exo }

    <strong>情形 \(a=-i\)。</strong>方程变为
    {: .zh }

    \[
    x+iy-z=-i,\qquad -ix+y-iz=1,\qquad -ix+y-iz=1.
    \]

    De la première équation, \(x=-i-iy+z\) ; en reportant dans la deuxième, \(-1-2iz=1\), donc \(z=-\dfrac{1}{i}=i\), puis \(x=-iy\).
    {: .fr-exo }

    由第一个方程得 \(x=-i-iy+z\)；代入第二个方程得 \(-1-2iz=1\)，故 \(z=-\dfrac{1}{i}=i\)，进而 \(x=-iy\)。
    {: .zh }

    \[
    \boxed{a=-i:\quad S=\{(-it,t,i),\ t\in\mathbb{C}\}.}
    \]

    <strong>Bilan.</strong> Le système admet une solution unique pour \(a\notin\{0,\pm1,\pm i\}\), une infinité de solutions (une droite affine) pour \(a\in\{\pm1,\pm i\}\), et aucune solution pour \(a=0\).
    {: .fr-exo }

    <strong>结论。</strong>当 \(a\notin\{0,\pm1,\pm i\}\) 时方程组有唯一解；当 \(a\in\{\pm1,\pm i\}\) 时有无穷多解（一条仿射直线）；当 \(a=0\) 时无解。
    {: .zh }

### Exercice 7 <span class="heading-zh">练习 7</span>

<p class="exo-type">Fractions rationnelles　有理分式</p>

Soit \(n\in\mathbb{N}^*\). Résoudre le système linéaire de \(n\) équations à \(n\) inconnues \((x_j)_{1\leqslant j\leqslant n}\)
{: .fr-exo }

设 \(n\in\mathbb{N}^*\)。求解含 \(n\) 个未知量 \((x_j)_{1\leqslant j\leqslant n}\) 的 \(n\) 元线性方程组
{: .zh }

\[
\forall i\in[\![1,n]\!],\qquad \sum_{j=1}^{n}\frac{x_j}{j+i}=1
\]

On pourra pour cela utiliser la décomposition en éléments simples de la fraction rationnelle
{: .fr-exo }

可借助下列有理分式的部分分式分解：
{: .zh }

\[
F:x\mapsto-\frac{(x-1)\ldots(x-n)}{(x+1)\ldots(x+n)}
\]

!!! sol ""

    <strong>Solution.</strong> Notons \(P(X)=\prod_{k=1}^{n}(X+k)\) et, pour \(X\notin\{-1,\dots,-n\}\),
    {: .fr-exo }

    <strong>解答。</strong>记 \(P(X)=\prod_{k=1}^{n}(X+k)\)，并对 \(X\notin\{-1,\dots,-n\}\) 令
    {: .zh }

    \[
    G(X)=\sum_{j=1}^{n}\frac{x_j}{X+j}.
    \]

    Le système s'écrit exactement \(G(i)=1\) pour \(i=1,\dots,n\).
    {: .fr-exo }

    原方程组恰好等价于 \(G(i)=1\)（\(i=1,\dots,n\)）。
    {: .zh }

    Écrivons \(G(X)-1=\dfrac{N(X)}{P(X)}\), où
    {: .fr-exo }

    写出 \(G(X)-1=\dfrac{N(X)}{P(X)}\)，其中
    {: .zh }

    \[
    N(X)=\sum_{j=1}^{n}x_j\prod_{\substack{k=1\\k\neq j}}^{n}(X+k)-\prod_{k=1}^{n}(X+k).
    \]

    \(N\) est un polynôme de degré au plus \(n\) (de coefficient dominant \(-1\)). Les conditions \(G(i)=1\) pour \(i=1,\dots,n\) équivalent à \(N(i)=0\) pour \(i=1,\dots,n\). Comme les entiers \(1,\dots,n\) sont deux à deux distincts,
    {: .fr-exo }

    \(N\) 是次数不超过 \(n\) 的多项式（首项系数为 \(-1\)）。条件 \(G(i)=1\)（\(i=1,\dots,n\)）等价于 \(N(i)=0\)（\(i=1,\dots,n\)）。由于 \(1,\dots,n\) 两两互异，
    {: .zh }

    \[
    N(X)=c\prod_{k=1}^{n}(X-k),\qquad c\in\mathbb{C}.
    \]

    Ainsi
    {: .fr-exo }

    于是
    {: .zh }

    \[
    G(X)=1+c\,\frac{\prod_{k=1}^{n}(X-k)}{\prod_{k=1}^{n}(X+k)}.
    \]

    En faisant tendre \(X\) vers \(+\infty\), on a \(G(X)\to0\) et le quotient tend vers \(1\), donc \(1+c=0\), c'est-à-dire \(c=-1\) :
    {: .fr-exo }

    令 \(X\to+\infty\)，则 \(G(X)\to0\)，而商趋于 \(1\)，故 \(1+c=0\)，即 \(c=-1\)：
    {: .zh }

    \[
    G(X)=1-\frac{A(X)}{B(X)}=1+F(X),
    \]

    où l'on a posé \(A(X)=\prod_{k=1}^{n}(X-k)\) et \(B(X)=\prod_{k=1}^{n}(X+k)\) ; on reconnaît la fraction \(F\) de l'énoncé.
    {: .fr-exo }

    其中已记 \(A(X)=\prod_{k=1}^{n}(X-k)\)、\(B(X)=\prod_{k=1}^{n}(X+k)\)；这正是题中给出的分式 \(F\)。
    {: .zh }

    Décomposons \(F\) en éléments simples. Comme \(A\) et \(B\) ont même degré \(n\) et que les pôles \(-1,\dots,-n\) sont simples, il existe des constantes \(c_k\) telles que
    {: .fr-exo }

    对 \(F\) 作部分分式分解。由于 \(A\)、\(B\) 次数同为 \(n\)，且极点 \(-1,\dots,-n\) 都是单极点，故存在常数 \(c_k\) 使
    {: .zh }

    \[
    F(X)=-1-\sum_{k=1}^{n}\frac{c_k}{X+k},
    \qquad
    c_k=\frac{A(-k)}{B'(-k)}.
    \]

    Or
    {: .fr-exo }

    而
    {: .zh }

    \[
    A(-k)=\prod_{l=1}^{n}(-k-l)=(-1)^n\prod_{l=1}^{n}(k+l)=(-1)^n\frac{(n+k)!}{k!},
    \]

    \[
    B'(-k)=\prod_{\substack{l=1\\l\neq k}}^{n}(l-k)=(-1)^{k-1}(k-1)!\,(n-k)!.
    \]

    Donc
    {: .fr-exo }

    因此
    {: .zh }

    \[
    c_k=(-1)^{n-k+1}\frac{(n+k)!}{k!\,(k-1)!\,(n-k)!}.
    \]

    Par conséquent
    {: .fr-exo }

    从而
    {: .zh }

    \[
    G(X)=1+F(X)=-\sum_{k=1}^{n}\frac{c_k}{X+k}=\sum_{k=1}^{n}\frac{-c_k}{X+k}.
    \]

    En identifiant avec \(G(X)=\sum_{j=1}^{n}\dfrac{x_j}{X+j}\) (identification licite, car les fractions \(\dfrac{1}{X+j}\) sont linéairement indépendantes), on obtient
    {: .fr-exo }

    与 \(G(X)=\sum_{j=1}^{n}\dfrac{x_j}{X+j}\) 比较系数（这是合法的，因为分式 \(\dfrac{1}{X+j}\) 线性无关），得
    {: .zh }

    \[
    \boxed{
    x_k=(-1)^{n-k}\frac{(n+k)!}{k!\,(k-1)!\,(n-k)!}
    =(-1)^{n-k}\,k\binom{n}{k}\binom{n+k}{n},
    \qquad 1\leqslant k\leqslant n.}
    \]

    <strong>Vérification pour \(n=2\).</strong> La formule donne \(x_1=-6\) et \(x_2=12\) ; alors
    {: .fr-exo }

    <strong>验证 \(n=2\)。</strong>公式给出 \(x_1=-6\)、\(x_2=12\)；于是
    {: .zh }

    \[
    \frac{x_1}{2}+\frac{x_2}{3}=-3+4=1,
    \qquad
    \frac{x_1}{3}+\frac{x_2}{4}=-2+3=1.
    \]

    Pour \(n=3\), on trouve \((x_1,x_2,x_3)=(12,-60,60)\) et l'on vérifie de même les trois équations.
    {: .fr-exo }

    当 \(n=3\) 时得到 \((x_1,x_2,x_3)=(12,-60,60)\)，同样可验证三个方程。
    {: .zh }

    <strong>Remarque.</strong> La matrice du système est la matrice de Cauchy \(H=\left(\dfrac{1}{i+j}\right)_{1\leqslant i,j\leqslant n}\), dont le déterminant vaut
    {: .fr-exo }

    <strong>注。</strong>方程组的系数矩阵是柯西矩阵 \(H=\left(\dfrac{1}{i+j}\right)_{1\leqslant i,j\leqslant n}\)，其行列式为
    {: .zh }

    \[
    \det H=\frac{\prod_{1\leqslant i<j\leqslant n}(j-i)^2}{\prod_{i,j=1}^{n}(i+j)}\neq0,
    \]

    ce qui confirme l'unicité de la solution trouvée.
    {: .fr-exo }

    它非零，这验证了所求得的解是唯一的。
    {: .zh }

!!! warning "Vocabulaire clé<br><span class='zh-title'>重点词汇</span>"

    - <strong>système homogène</strong>：齐次方程组
    - <strong>paramètre complexe</strong>：复参数
    - <strong>ensemble vide</strong>：空集
    - <strong>discussion selon les valeurs de</strong>：按……的取值讨论
    - <strong>décomposition en éléments simples</strong>：部分分式分解
    - <strong>pôle simple</strong>：单极点
    - <strong>fraction rationnelle</strong>：有理分式
    - <strong>coefficient dominant</strong>：首项系数
    - <strong>racines deux à deux distinctes</strong>：两两互异的根
    - <strong>identifier les coefficients</strong>：比较系数
    - <strong>linéairement indépendants</strong>：线性无关
    - <strong>matrice de Cauchy</strong>：柯西矩阵
    - <strong>solution unique</strong>：唯一解
    - <strong>vérification</strong>：验证
    - <strong>en déduire que</strong>：由此推出
    - <strong>pour tout</strong>：对一切
