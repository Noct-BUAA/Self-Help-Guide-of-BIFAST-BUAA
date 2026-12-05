---
title: TD9 矩阵问题解答
comments: true
---

# 第 9 次习题课　矩阵问题

<div class="lecture-hero">
<p class="lecture-hero__fr">TD n°9 — Problèmes avec des matrices</p>
<p class="lecture-badge">CORRIGÉ · 参考解答</p>
<p class="lecture-hero__meta">中法对照讲义 · 由 LaTeX 源文件渲染</p>
</div>

!!! info "阅读说明"

    每段先列法语原文；其下缩进、带深蓝竖条的小字号段落为中文翻译。<strong>加粗</strong>为关键词，括号内为中文释义。

## Exercices à préparer <span class="heading-zh">预备习题</span>

### Exercice 1 <span class="heading-zh">练习 1</span>

<p class="exo-type">Matrices 2×2　2×2 矩阵</p>

On considère \(M=\begin{pmatrix}a&b\\c&d\end{pmatrix}\in\mathcal{M}_2(\mathbb{R})\) telle que \(\delta=ad-bc<0\).
{: .fr-exo }

设 \(M=\begin{pmatrix}a&b\\c&d\end{pmatrix}\in\mathcal{M}_2(\mathbb{R})\)，满足 \(\delta=ad-bc<0\)。
{: .zh }

Soit le réel \(\tau=a+d\) et la fonction polynomiale \(P:x\mapsto x^2-\tau x+\delta\).
{: .fr-exo }

设实数 \(\tau=a+d\)，多项式函数 \(P:x\mapsto x^2-\tau x+\delta\)。
{: .zh }

1. Montrer que \(P(M)=O_2\).
    {: .fr-exo }

    证明 \(P(M)=O_2\)。
    {: .zh }

    !!! sol ""

        <strong>Solution.</strong> On calcule directement :

        <strong>解答。</strong>直接计算：
        {: .zh }

        \[
        M^2=\begin{pmatrix}a^2+bc&ab+bd\\ac+cd&bc+d^2\end{pmatrix}.
        \]

        D'une part,

        一方面，
        {: .zh }

        \[
        \tau M=(a+d)M=\begin{pmatrix}a^2+ad&ab+bd\\ac+cd&ad+d^2\end{pmatrix},
        \]

        et

        且
        {: .zh }

        \[
        \delta I_2=(ad-bc)I_2=\begin{pmatrix}ad-bc&0\\0&ad-bc\end{pmatrix}.
        \]

        Donc

        因此
        {: .zh }

        \[
        M^2-\tau M+\delta I_2=\begin{pmatrix}0&0\\0&0\end{pmatrix}.
        \]

        Ainsi,

        于是
        {: .zh }

        \[
        \boxed{P(M)=O_2.}
        \]

2. Montrer qu'il existe deux réels \(\lambda,\mu\) distincts tels que \(\lambda+\mu=\tau\) et \(\lambda\mu=\delta\).
    {: .fr-exo }

    证明存在两个互异实数 \(\lambda,\mu\)，使 \(\lambda+\mu=\tau\) 且 \(\lambda\mu=\delta\)。
    {: .zh }

    !!! sol ""

        <strong>Solution.</strong> Les réels \(\lambda\) et \(\mu\) cherchés sont les racines du polynôme \(X^2-\tau X+\delta\). Son discriminant vaut

        <strong>解答。</strong>所求实数 \(\lambda,\mu\) 是多项式 \(X^2-\tau X+\delta\) 的根。其判别式为
        {: .zh }

        \[
        \Delta=\tau^2-4\delta.
        \]

        Or \(\delta<0\), donc \(-4\delta>0\), et par suite

        由于 \(\delta<0\)，故 \(-4\delta>0\)，从而
        {: .zh }

        \[
        \Delta=\tau^2-4\delta>0.
        \]

        Le polynôme admet donc deux racines réelles distinctes \(\lambda\) et \(\mu\), et l'on a

        因此该多项式有两个互异实根 \(\lambda\) 与 \(\mu\)，且
        {: .zh }

        \[
        \boxed{\lambda+\mu=\tau,\qquad \lambda\mu=\delta,\qquad \lambda\neq\mu.}
        \]

3. Par la suite, on considère \(A=M-\lambda I_2\) et \(B=M-\mu I_2\). Montrer que \(AB=O_2\). Les matrices \(A\) ou \(B\) sont-elles inversibles ?
    {: .fr-exo }

    以下设 \(A=M-\lambda I_2\)、\(B=M-\mu I_2\)。证明 \(AB=O_2\)。矩阵 \(A\) 或 \(B\) 可逆吗？
    {: .zh }

    !!! sol ""

        <strong>Solution.</strong> On a

        <strong>解答。</strong>有
        {: .zh }

        \[
        AB=(M-\lambda I_2)(M-\mu I_2)=M^2-(\lambda+\mu)M+\lambda\mu I_2
        =M^2-\tau M+\delta I_2=P(M)=O_2.
        \]

        Donc

        因此
        {: .zh }

        \[
        \boxed{AB=O_2.}
        \]

        Montrons que \(A\) n'est pas inversible. Supposons \(A\) inversible. Alors, en multipliant \(AB=O_2\) à gauche par \(A^{-1}\), on obtient \(B=O_2\). Donc

        证明 \(A\) 不可逆。设 \(A\) 可逆，则在 \(AB=O_2\) 左边乘以 \(A^{-1}\)，得 \(B=O_2\)。于是
        {: .zh }

        \[
        M-\mu I_2=O_2,
        \]

        c'est-à-dire \(M=\mu I_2\). Mais alors

        即 \(M=\mu I_2\)。但此时
        {: .zh }

        \[
        \delta=\mu^2\geqslant0,
        \]

        ce qui contredit \(\delta<0\). Donc \(A\) n'est pas inversible.

        这与 \(\delta<0\) 矛盾。故 \(A\) 不可逆。
        {: .zh }

        De même, si \(B\) était inversible, alors \(A=O_2\), donc \(M=\lambda I_2\), et

        同样，若 \(B\) 可逆，则 \(A=O_2\)，故 \(M=\lambda I_2\)，且
        {: .zh }

        \[
        \delta=\lambda^2\geqslant0,
        \]

        ce qui est encore impossible. Donc \(B\) n'est pas inversible.

        这仍不可能。故 \(B\) 不可逆。
        {: .zh }

        \[
        \boxed{A\ \text{et}\ B\ \text{ne sont pas inversibles.}}
        \]

4. Montrer que \(\forall n\in\mathbb{N}^*\), \(A^n=(\mu-\lambda)^{n-1}A\). Déterminer une expression similaire pour \(B^n\), \(\forall n\in\mathbb{N}^*\).
    {: .fr-exo }

    证明 \(\forall n\in\mathbb{N}^*\)，\(A^n=(\mu-\lambda)^{n-1}A\)。求 \(B^n\)（\(\forall n\in\mathbb{N}^*\)）的类似表达式。
    {: .zh }

    !!! sol ""

        <strong>Solution.</strong> De \(AB=O_2\), on déduit

        <strong>解答。</strong>由 \(AB=O_2\)，推出
        {: .zh }

        \[
        A(M-\mu I_2)=O_2,
        \]

        donc

        故
        {: .zh }

        \[
        AM=\mu A.
        \]

        Ainsi,

        于是
        {: .zh }

        \[
        A^2=A(M-\lambda I_2)=AM-\lambda A=(\mu-\lambda)A.
        \]

        Par récurrence, pour tout \(n\geqslant1\),

        由递推，对一切 \(n\geqslant1\)，
        {: .zh }

        \[
        \boxed{A^n=(\mu-\lambda)^{n-1}A.}
        \]

        De même, en échangeant \(\lambda\) et \(\mu\),

        同样，交换 \(\lambda\) 与 \(\mu\)，
        {: .zh }

        \[
        \boxed{B^n=(\lambda-\mu)^{n-1}B\qquad(n\geqslant1).}
        \]

5. Trouver \(\alpha,\beta\in\mathbb{R}\) tels que \(M=\alpha A+\beta B\). On exprimera \(\alpha\) et \(\beta\) en fonction de \(\lambda\) et \(\mu\).
    {: .fr-exo }

    求 \(\alpha,\beta\in\mathbb{R}\) 使 \(M=\alpha A+\beta B\)。用 \(\lambda\) 与 \(\mu\) 表示 \(\alpha\)、\(\beta\)。
    {: .zh }

    !!! sol ""

        <strong>Solution.</strong> On cherche \(\alpha,\beta\) tels que

        <strong>解答。</strong>寻求 \(\alpha,\beta\) 使
        {: .zh }

        \[
        M=\alpha(M-\lambda I_2)+\beta(M-\mu I_2).
        \]

        En identifiant,

        比较系数得
        {: .zh }

        \[
        \alpha+\beta=1,\qquad \alpha\lambda+\beta\mu=0.
        \]

        On obtient

        解得
        {: .zh }

        \[
        \boxed{\alpha=\frac{\mu}{\mu-\lambda},\qquad
        \beta=\frac{\lambda}{\lambda-\mu}.}
        \]

6. En utilisant le binôme de Newton, montrer que \(\forall n\in\mathbb{N}^*\), \(M^n=(\alpha A)^n+(\beta B)^n\).
    {: .fr-exo }

    利用牛顿二项式公式证明 \(\forall n\in\mathbb{N}^*\)，\(M^n=(\alpha A)^n+(\beta B)^n\)。
    {: .zh }

    !!! sol ""

        <strong>Solution.</strong> Comme \(A\) et \(B\) commutent et que \(AB=O_2\), la formule du binôme donne

        <strong>解答。</strong>由于 \(A\) 与 \(B\) 可交换且 \(AB=O_2\)，二项式公式给出
        {: .zh }

        \[
        M^n=(\alpha A+\beta B)^n=\sum_{k=0}^{n}\binom{n}{k}(\alpha A)^k(\beta B)^{n-k}.
        \]

        Tous les termes avec \(1\leqslant k\leqslant n-1\) contiennent un facteur \(AB\) et sont donc nuls. Il reste

        一切满足 \(1\leqslant k\leqslant n-1\) 的项都含有因子 \(AB\)，故为零。剩下
        {: .zh }

        \[
        \boxed{M^n=(\alpha A)^n+(\beta B)^n=\alpha^nA^n+\beta^nB^n.}
        \]

7. En déduire que, pour tout \(n\geqslant1\), \(M^n\) est de la forme \(x_nM+y_nI_2\) où les réels \(x_n,y_n\) s'expriment en fonction de \(\lambda\), \(\mu\) et \(n\).
    {: .fr-exo }

    由此推出：对一切 \(n\geqslant1\)，\(M^n\) 形如 \(x_nM+y_nI_2\)，其中实数 \(x_n,y_n\) 用 \(\lambda\)、\(\mu\) 与 \(n\) 表示。
    {: .zh }

    !!! sol ""

        <strong>Solution.</strong> D'après les questions précédentes,

        <strong>解答。</strong>由前几问，
        {: .zh }

        \[
        M^n=\alpha^n(\mu-\lambda)^{n-1}A+\beta^n(\lambda-\mu)^{n-1}B.
        \]

        Or

        而
        {: .zh }

        \[
        A=M-\lambda I_2,\qquad B=M-\mu I_2.
        \]

        Donc

        因此
        {: .zh }

        \[
        M^n=x_nM+y_nI_2,
        \]

        avec

        其中
        {: .zh }

        \[
        x_n=\alpha^n(\mu-\lambda)^{n-1}+\beta^n(\lambda-\mu)^{n-1},
        \]

        et

        且
        {: .zh }

        \[
        y_n=-\lambda\alpha^n(\mu-\lambda)^{n-1}-\mu\beta^n(\lambda-\mu)^{n-1}.
        \]

        Avec \(\alpha=\dfrac{\mu}{\mu-\lambda}\) et \(\beta=\dfrac{\lambda}{\lambda-\mu}\), on obtient

        代入 \(\alpha=\dfrac{\mu}{\mu-\lambda}\) 与 \(\beta=\dfrac{\lambda}{\lambda-\mu}\)，得
        {: .zh }

        \[
        \boxed{x_n=\frac{\lambda^n-\mu^n}{\lambda-\mu},\qquad
        y_n=\frac{\lambda\mu^n-\mu\lambda^n}{\lambda-\mu}.}
        \]

        Ainsi,

        于是
        {: .zh }

        \[
        \boxed{M^n=\frac{\lambda^n-\mu^n}{\lambda-\mu}\,M
        +\frac{\lambda\mu^n-\mu\lambda^n}{\lambda-\mu}\,I_2\qquad(n\geqslant1).}
        \]

### Exercice 2 <span class="heading-zh">练习 2</span>

<p class="exo-type">Équation sur les matrices　矩阵方程</p>

On veut résoudre l'équation matricielle
{: .fr-exo }

求解矩阵方程
{: .zh }

\[
(E_n)\quad X^{n+1}+X^n=U
\]

où on fixe l'entier \(n\geqslant2\), la matrice \(U=\begin{pmatrix}1&1\\1&1\end{pmatrix}\) et où on cherche à déterminer une matrice \(X\).
{: .fr-exo }

其中整数 \(n\geqslant2\) 固定，矩阵 \(U=\begin{pmatrix}1&1\\1&1\end{pmatrix}\)，要求确定矩阵 \(X\)。
{: .zh }

1. Justifier que \(X\in\mathcal{M}_2(\mathbb{R})\).
    {: .fr-exo }

    说明 \(X\in\mathcal{M}_2(\mathbb{R})\)。
    {: .zh }

    !!! sol ""

        <strong>Solution.</strong> La matrice \(X\) doit être carrée pour que \(X^n\) et \(X^{n+1}\) soient définies. Si \(X\in\mathcal{M}_p(\mathbb{R})\), alors \(X^{n+1}+X^n\) est une matrice \(p\times p\). Or cette matrice est égale à \(U\in\mathcal{M}_2(\mathbb{R})\). Donc \(p=2\), c'est-à-dire

        <strong>解答。</strong>要使 \(X^n\) 与 \(X^{n+1}\) 有定义，\(X\) 必须是方阵。若 \(X\in\mathcal{M}_p(\mathbb{R})\)，则 \(X^{n+1}+X^n\) 是 \(p\times p\) 矩阵。而该矩阵等于 \(U\in\mathcal{M}_2(\mathbb{R})\)。故 \(p=2\)，即
        {: .zh }

        \[
        \boxed{X\in\mathcal{M}_2(\mathbb{R}).}
        \]

2. Soient \(P=\begin{pmatrix}1&1\\1&-1\end{pmatrix}\) et \(D=\begin{pmatrix}2&0\\0&0\end{pmatrix}\). On note \(\mathcal{S}'_n\) l'ensemble des solutions de
    {: .fr-exo }

    设 \(P=\begin{pmatrix}1&1\\1&-1\end{pmatrix}\)、\(D=\begin{pmatrix}2&0\\0&0\end{pmatrix}\)。记 \(\mathcal{S}'_n\) 为下列方程的解集：
    {: .zh }

    \[
    (E'_n)\quad Y^{n+1}+Y^n=D
    \]

    1. Calculer \(P^2\). En déduire que \(P\) est inversible et donner son inverse.
        {: .fr-exo }

        计算 \(P^2\)。由此推出 \(P\) 可逆并求出其逆。
        {: .zh }

        !!! sol ""

            <strong>Solution.</strong> On calcule

            <strong>解答。</strong>计算得
            {: .zh }

            \[
            P^2=\begin{pmatrix}1&1\\1&-1\end{pmatrix}
            \begin{pmatrix}1&1\\1&-1\end{pmatrix}
            =\begin{pmatrix}2&0\\0&2\end{pmatrix}=2I_2.
            \]

            Donc

            因此
            {: .zh }

            \[
            \boxed{P^{-1}=\frac12P.}
            \]

            En particulier, \(P\) est inversible.

            特别地，\(P\) 可逆。
            {: .zh }

    2. Calculer \(P^{-1}UP\).
        {: .fr-exo }

        计算 \(P^{-1}UP\)。
        {: .zh }

        !!! sol ""

            <strong>Solution.</strong> On a

            <strong>解答。</strong>有
            {: .zh }

            \[
            P^{-1}UP=\frac12PUP.
            \]

            Or

            而
            {: .zh }

            \[
            UP=\begin{pmatrix}1&1\\1&1\end{pmatrix}
            \begin{pmatrix}1&1\\1&-1\end{pmatrix}
            =\begin{pmatrix}2&0\\2&0\end{pmatrix},
            \]

            donc

            故
            {: .zh }

            \[
            PUP=\begin{pmatrix}1&1\\1&-1\end{pmatrix}
            \begin{pmatrix}2&0\\2&0\end{pmatrix}
            =\begin{pmatrix}4&0\\0&0\end{pmatrix}.
            \]

            Ainsi,

            于是
            {: .zh }

            \[
            \boxed{P^{-1}UP=\begin{pmatrix}2&0\\0&0\end{pmatrix}=D.}
            \]

    3. Montrer que toutes les solutions de \((E_n)\) sont de la forme \(X=PYP^{-1}\) où \(Y\in\mathcal{S}'_n\).
        {: .fr-exo }

        证明 \((E_n)\) 的所有解都可写成 \(X=PYP^{-1}\)，其中 \(Y\in\mathcal{S}'_n\)。
        {: .zh }

        !!! sol ""

            <strong>Solution.</strong> Soit \(Y\in\mathcal{S}'_n\) et posons \(X=PYP^{-1}\). Alors

            <strong>解答。</strong>设 \(Y\in\mathcal{S}'_n\)，令 \(X=PYP^{-1}\)。则
            {: .zh }

            \[
            X^{n+1}+X^n=P(Y^{n+1}+Y^n)P^{-1}=PDP^{-1}=U,
            \]

            car \(D=P^{-1}UP\). Donc \(X\) est solution de \((E_n)\).

            因为 \(D=P^{-1}UP\)。故 \(X\) 是 \((E_n)\) 的解。
            {: .zh }

            Réciproquement, si \(X\) est solution de \((E_n)\), posons \(Y=P^{-1}XP\). Alors

            反之，若 \(X\) 是 \((E_n)\) 的解，令 \(Y=P^{-1}XP\)。则
            {: .zh }

            \[
            Y^{n+1}+Y^n=P^{-1}(X^{n+1}+X^n)P=P^{-1}UP=D.
            \]

            Donc \(Y\in\mathcal{S}'_n\) et \(X=PYP^{-1}\). Ainsi,

            故 \(Y\in\mathcal{S}'_n\) 且 \(X=PYP^{-1}\)。因此
            {: .zh }

            \[
            \boxed{\text{les solutions de }(E_n)\text{ sont exactement les }X=PYP^{-1},\ Y\in\mathcal{S}'_n.}
            \]

3. On fixe \(Y\in\mathcal{S}'_n\), et on pose \(\begin{pmatrix}a&b\\c&d\end{pmatrix}=Y\).
    {: .fr-exo }

    固定 \(Y\in\mathcal{S}'_n\)，并记 \(\begin{pmatrix}a&b\\c&d\end{pmatrix}=Y\)。
    {: .zh }

    1. Justifier que \(Y\) et \(D\) commutent.
        {: .fr-exo }

        说明 \(Y\) 与 \(D\) 可交换。
        {: .zh }

        !!! sol ""

            <strong>Solution.</strong> On a

            <strong>解答。</strong>有
            {: .zh }

            \[
            D=Y^{n+1}+Y^n.
            \]

            Donc \(D\) est un polynôme en \(Y\), et par conséquent \(D\) commute avec \(Y\) :

            故 \(D\) 是 \(Y\) 的多项式，因此 \(D\) 与 \(Y\) 可交换：
            {: .zh }

            \[
            \boxed{YD=DY.}
            \]

    2. En déduire que \(b=c=0\).
        {: .fr-exo }

        由此推出 \(b=c=0\)。
        {: .zh }

        !!! sol ""

            <strong>Solution.</strong> On écrit

            <strong>解答。</strong>写出
            {: .zh }

            \[
            Y=\begin{pmatrix}a&b\\c&d\end{pmatrix},\qquad D=\begin{pmatrix}2&0\\0&0\end{pmatrix}.
            \]

            Alors

            则
            {: .zh }

            \[
            YD=\begin{pmatrix}2a&0\\2c&0\end{pmatrix},\qquad
            DY=\begin{pmatrix}2a&2b\\0&0\end{pmatrix}.
            \]

            L'égalité \(YD=DY\) donne

            等式 \(YD=DY\) 给出
            {: .zh }

            \[
            2b=0,\qquad 2c=0,
            \]

            donc

            故
            {: .zh }

            \[
            \boxed{b=c=0.}
            \]

            Ainsi \(Y\) est diagonale.

            因此 \(Y\) 为对角矩阵。
            {: .zh }

    3. Montrer que \(a\) est solution de \((E''_n)\quad x^{n+1}+x^n=2\).
        {: .fr-exo }

        证明 \(a\) 是方程 \((E''_n)\quad x^{n+1}+x^n=2\) 的解。
        {: .zh }

        !!! sol ""

            <strong>Solution.</strong> Comme \(Y=\begin{pmatrix}a&0\\0&d\end{pmatrix}\), on a

            <strong>解答。</strong>由于 \(Y=\begin{pmatrix}a&0\\0&d\end{pmatrix}\)，有
            {: .zh }

            \[
            Y^{n+1}+Y^n=\begin{pmatrix}a^{n+1}+a^n&0\\0&d^{n+1}+d^n\end{pmatrix}.
            \]

            Or cette matrice est égale à \(D=\begin{pmatrix}2&0\\0&0\end{pmatrix}\). Donc

            而该矩阵等于 \(D=\begin{pmatrix}2&0\\0&0\end{pmatrix}\)。故
            {: .zh }

            \[
            a^{n+1}+a^n=2.
            \]

            Ainsi,

            于是
            {: .zh }

            \[
            \boxed{a\ \text{est solution de }(E''_n):\ x^{n+1}+x^n=2.}
            \]

    4. Quelles sont les valeurs possibles pour \(d\) ?
        {: .fr-exo }

        \(d\) 可能取哪些值？
        {: .zh }

        !!! sol ""

            <strong>Solution.</strong> On a également

            <strong>解答。</strong>同样有
            {: .zh }

            \[
            d^{n+1}+d^n=0,
            \]

            c'est-à-dire

            即
            {: .zh }

            \[
            d^n(d+1)=0.
            \]

            Comme \(n\geqslant1\), on en déduit

            由于 \(n\geqslant1\)，推出
            {: .zh }

            \[
            \boxed{d=0\quad\text{ou}\quad d=-1.}
            \]

4. On considère la fonction \(f_n:x\mapsto x^{n+1}+x^n\).
    {: .fr-exo }

    考虑函数 \(f_n:x\mapsto x^{n+1}+x^n\)。
    {: .zh }

    1. Étudier la fonction \(f_n\) selon la parité de \(n\).
        {: .fr-exo }

        按 \(n\) 的奇偶性研究函数 \(f_n\)。
        {: .zh }

        !!! sol ""

            <strong>Solution.</strong> On a

            <strong>解答。</strong>有
            {: .zh }

            \[
            f_n(x)=x^n(x+1),\qquad f_n'(x)=x^{n-1}\bigl((n+1)x+n\bigr).
            \]

            La dérivée s'annule en \(x=0\) et en \(x=-\dfrac{n}{n+1}\).

            导数在 \(x=0\) 与 \(x=-\dfrac{n}{n+1}\) 处为零。
            {: .zh }

            Si \(n\) est pair, on obtient le tableau de variation suivant :

            若 \(n\) 为偶数，得如下变化表：
            {: .zh }

            \[
            \begin{array}{c|ccccccc}
            x & -\infty & & -\frac{n}{n+1} & & 0 & & +\infty\\ \hline
            f_n'(x) & & + & 0 & - & 0 & + & \\ \hline
            f_n(x) & -\infty & \nearrow & \frac{n^n}{(n+1)^{n+1}} & \searrow & 0 & \nearrow & +\infty
            \end{array}
            \]

            Si \(n\) est impair, on obtient le tableau de variation suivant :

            若 \(n\) 为奇数，得如下变化表：
            {: .zh }

            \[
            \begin{array}{c|ccccccc}
            x & -\infty & & -\frac{n}{n+1} & & 0 & & +\infty\\ \hline
            f_n'(x) & & - & 0 & + & 0 & + & \\ \hline
            f_n(x) & +\infty & \searrow & -\frac{n^n}{(n+1)^{n+1}} & \nearrow & 0 & \nearrow & +\infty
            \end{array}
            \]

    2. Déterminer le nombre de solutions de \((E''_n)\).
        {: .fr-exo }

        确定 \((E''_n)\) 的解的个数。
        {: .zh }

        !!! sol ""

            <strong>Solution.</strong> D'après les tableaux de variation :

            <strong>解答。</strong>由变化表：
            {: .zh }

            - si \(n\) est pair, le maximum sur \(]-\infty,0]\) vaut \(\dfrac{n^n}{(n+1)^{n+1}}<2\). Donc \(f_n(x)=2\) n'a pas de solution négative. Sur \([0,+\infty[\), \(f_n\) est strictement croissante de \(0\) à \(+\infty\), donc l'équation \(f_n(x)=2\) admet une unique solution positive.

              若 \(n\) 为偶数，在 \(]-\infty,0]\) 上的最大值为 \(\dfrac{n^n}{(n+1)^{n+1}}<2\)。因此 \(f_n(x)=2\) 没有负解。在 \([0,+\infty[\) 上，\(f_n\) 从 \(0\) 严格递增到 \(+\infty\)，故方程 \(f_n(x)=2\) 有唯一正解。
              {: .zh }

            - si \(n\) est impair, \(f_n\) est strictement décroissante de \(+\infty\) à une valeur négative sur \(]-\infty,-\frac{n}{n+1}]\), donc l'équation \(f_n(x)=2\) admet une unique solution négative. Sur \([0,+\infty[\), \(f_n\) est strictement croissante de \(0\) à \(+\infty\), donc l'équation admet une unique solution positive.

              若 \(n\) 为奇数，\(f_n\) 在 \(]-\infty,-\frac{n}{n+1}]\) 上从 \(+\infty\) 严格递减到负值，故方程 \(f_n(x)=2\) 有唯一负解。在 \([0,+\infty[\) 上，\(f_n\) 从 \(0\) 严格递增到 \(+\infty\)，故方程有唯一正解。
              {: .zh }

            \[
            \boxed{
              \begin{cases}
              n\ \text{pair} : & (E''_n)\ \text{a une seule solution réelle};\\
              n\ \text{impair} : & (E''_n)\ \text{a deux solutions réelles}.
              \end{cases}}
            \]

5. Dans le cas \(n=3\), on note \(\alpha\) la solution négative de \((E''_3)\). Déterminer les solutions de \((E'_3)\) puis celles de \((E_3)\) en exprimant leurs coefficients à l'aide de \(\alpha\).
    {: .fr-exo }

    当 \(n=3\) 时，记 \(\alpha\) 为 \((E''_3)\) 的负解。求 \((E'_3)\) 的解，再求 \((E_3)\) 的解，并用 \(\alpha\) 表示其系数。
    {: .zh }

    !!! sol ""

        <strong>Solution.</strong> Pour \(n=3\), l'équation \((E''_3)\) est

        <strong>解答。</strong>当 \(n=3\) 时，方程 \((E''_3)\) 为
        {: .zh }

        \[
        x^4+x^3=2.
        \]

        La solution positive est \(1\), et la solution négative est notée \(\alpha\). Donc

        正解为 \(1\)，负解记为 \(\alpha\)。因此
        {: .zh }

        \[
        \alpha^4+\alpha^3=2,\qquad \alpha<-1.
        \]

        D'après les questions précédentes, \(Y\in\mathcal{S}'_3\) est diagonale :

        由前几问，\(Y\in\mathcal{S}'_3\) 为对角矩阵：
        {: .zh }

        \[
        Y=\begin{pmatrix}a&0\\0&d\end{pmatrix},
        \]

        avec

        其中
        {: .zh }

        \[
        a\in\{1,\alpha\},\qquad d\in\{0,-1\}.
        \]

        Donc

        因此
        {: .zh }

        \[
        \boxed{\mathcal{S}'_3=
        \left\{
        \begin{pmatrix}1&0\\0&0\end{pmatrix},
        \begin{pmatrix}1&0\\0&-1\end{pmatrix},
        \begin{pmatrix}\alpha&0\\0&0\end{pmatrix},
        \begin{pmatrix}\alpha&0\\0&-1\end{pmatrix}
        \right\}.}
        \]

        Les solutions de \((E_3)\) sont \(X=PYP^{-1}\), avec \(P^{-1}=\frac12P\). Pour

        \((E_3)\) 的解为 \(X=PYP^{-1}\)，其中 \(P^{-1}=\frac12P\)。对
        {: .zh }

        \[
        Y=\begin{pmatrix}a&0\\0&d\end{pmatrix},
        \]

        on obtient

        得到
        {: .zh }

        \[
        X=\frac12\begin{pmatrix}a+d&a-d\\a-d&a+d\end{pmatrix}.
        \]

        Ainsi,

        于是
        {: .zh }

        \[
        \boxed{\mathcal{S}_3=
        \left\{
        \frac12\begin{pmatrix}1&1\\1&1\end{pmatrix},
        \begin{pmatrix}0&1\\1&0\end{pmatrix},
        \frac{\alpha}{2}\begin{pmatrix}1&1\\1&1\end{pmatrix},
        \frac12\begin{pmatrix}\alpha-1&\alpha+1\\ \alpha+1&\alpha-1\end{pmatrix}
        \right\}.}
        \]

### Exercice 3 <span class="heading-zh">练习 3</span>

<p class="exo-type">Matrices triangulaires supérieures　上三角矩阵</p>

On considère la matrice \(U=\begin{pmatrix}1&u_1&u_2\\0&1&u_3\\0&0&1\end{pmatrix}\in\mathcal{M}_3(\mathbb{R})\).
{: .fr-exo }

考虑矩阵 \(U=\begin{pmatrix}1&u_1&u_2\\0&1&u_3\\0&0&1\end{pmatrix}\in\mathcal{M}_3(\mathbb{R})\)。
{: .zh }

Calculer l'inverse de \(U\) sachant qu'il est du type \(U'=\begin{pmatrix}1&u'_1&u'_2\\0&1&u'_3\\0&0&1\end{pmatrix}\in\mathcal{M}_3(\mathbb{R})\).
{: .fr-exo }

已知 \(U\) 的逆形如 \(U'=\begin{pmatrix}1&u'_1&u'_2\\0&1&u'_3\\0&0&1\end{pmatrix}\in\mathcal{M}_3(\mathbb{R})\)，求 \(U^{-1}\)。
{: .zh }

!!! sol ""

    <strong>Solution.</strong> On cherche \(U'\) de la forme

    <strong>解答。</strong>寻求形如
    {: .zh }

    \[
    U'=\begin{pmatrix}1&u'_1&u'_2\\0&1&u'_3\\0&0&1\end{pmatrix}
    \]

    telle que \(UU'=I_3\). En effectuant le produit, on obtient

    的 \(U'\)，使 \(UU'=I_3\)。作乘积得
    {: .zh }

    \[
    \begin{cases}
    u'_1+u_1=0,\\
    u'_2+u_1u'_3+u_2=0,\\
    u'_3+u_3=0.
    \end{cases}
    \]

    Donc

    因此
    {: .zh }

    \[
    u'_1=-u_1,\qquad u'_3=-u_3,\qquad u'_2=u_1u_3-u_2.
    \]

    Ainsi,

    于是
    {: .zh }

    \[
    \boxed{U^{-1}=
    \begin{pmatrix}
    1&-u_1&u_1u_3-u_2\\
    0&1&-u_3\\
    0&0&1
    \end{pmatrix}.}
    \]

!!! warning "Vocabulaire clé<br><span class='zh-title'>重点词汇</span>"

    - <strong>polynôme caractéristique</strong>：特征多项式
    - <strong>discriminant</strong>：判别式
    - <strong>racines distinctes</strong>：互异根
    - <strong>matrice scalaire</strong>：数量矩阵
    - <strong>polynôme annulateur</strong>：零化多项式
    - <strong>commuter</strong>：交换
    - <strong>formule du binôme de Newton</strong>：牛顿二项式公式
    - <strong>équation matricielle</strong>：矩阵方程
    - <strong>par identification</strong>：比较系数
    - <strong>ensemble des solutions</strong>：解集
    - <strong>matrice diagonale</strong>：对角矩阵
    - <strong>matrice triangulaire supérieure</strong>：上三角矩阵
    - <strong>parité</strong>：奇偶性
    - <strong>croître / décroître</strong>：递增 / 递减
    - <strong>par l'absurde</strong>：反证法

## Exercices supplémentaires <span class="heading-zh">补充习题</span>

### Exercice 4 <span class="heading-zh">练习 4</span>

<p class="exo-type">Suites et matrices　数列与矩阵</p>

Soient \(\mu\geqslant0\), et \((a_n),(b_n),(c_n)\) trois suites définies par \((a_0,b_0,c_0)\in\mathbb{R}^3\) et \(\forall n\in\mathbb{N}\)
{: .fr-exo }

设 \(\mu\geqslant0\)，三个数列 \((a_n),(b_n),(c_n)\) 由 \((a_0,b_0,c_0)\in\mathbb{R}^3\) 及 \(\forall n\in\mathbb{N}\) 定义：
{: .zh }

\[
a_{n+1}=\frac{\mu a_n+b_n+c_n}{\mu+2},\qquad
b_{n+1}=\frac{a_n+\mu b_n+c_n}{\mu+2},\qquad
c_{n+1}=\frac{a_n+b_n+\mu c_n}{\mu+2}.
\]

On pose \(\forall n\in\mathbb{N}\), \(X_n=\begin{pmatrix}a_n\\b_n\\c_n\end{pmatrix}\in\mathcal{M}_{3,1}(\mathbb{R})\).
{: .fr-exo }

令 \(\forall n\in\mathbb{N}\)，\(X_n=\begin{pmatrix}a_n\\b_n\\c_n\end{pmatrix}\in\mathcal{M}_{3,1}(\mathbb{R})\)。
{: .zh }

1. Déterminer la matrice \(M\in\mathcal{M}_3(\mathbb{R})\) telle que \(\forall n\in\mathbb{N}\), \(X_{n+1}=MX_n\).
    {: .fr-exo }

    求矩阵 \(M\in\mathcal{M}_3(\mathbb{R})\)，使 \(\forall n\in\mathbb{N}\)，\(X_{n+1}=MX_n\)。
    {: .zh }

    !!! sol ""

        <strong>Solution.</strong> On lit directement

        <strong>解答。</strong>直接读出
        {: .zh }

        \[
        \boxed{M=\frac{1}{\mu+2}
        \begin{pmatrix}
        \mu&1&1\\
        1&\mu&1\\
        1&1&\mu
        \end{pmatrix}.}
        \]

2. Montrer que \(\forall n\in\mathbb{N}\), \(X_n=M^nX_0\).
    {: .fr-exo }

    证明 \(\forall n\in\mathbb{N}\)，\(X_n=M^nX_0\)。
    {: .zh }

    !!! sol ""

        <strong>Solution.</strong> On a \(X_1=MX_0\). Si \(X_n=M^nX_0\), alors

        <strong>解答。</strong>\(X_1=MX_0\)。若 \(X_n=M^nX_0\)，则
        {: .zh }

        \[
        X_{n+1}=MX_n=MM^nX_0=M^{n+1}X_0.
        \]

        Par récurrence, pour tout \(n\in\mathbb{N}\),

        由递推，对一切 \(n\in\mathbb{N}\)，
        {: .zh }

        \[
        \boxed{X_n=M^nX_0.}
        \]

3. Calculer \(M^n\) en fonction de \(n\in\mathbb{N}\).
    {: .fr-exo }

    计算 \(M^n\)（用 \(n\in\mathbb{N}\) 表示）。
    {: .zh }

    !!! sol ""

        <strong>Solution.</strong> Posons

        <strong>解答。</strong>令
        {: .zh }

        \[
        J=\begin{pmatrix}1&1&1\\1&1&1\\1&1&1\end{pmatrix}.
        \]

        Alors

        则
        {: .zh }

        \[
        M=\alpha I_3+\beta J,\qquad
        \alpha=\frac{\mu-1}{\mu+2},\qquad \beta=\frac{1}{\mu+2}.
        \]

        On a \(J^2=3J\), donc pour \(p\geqslant1\), \(J^p=3^{p-1}J\). Comme \(I_3\) et \(J\) commutent,

        有 \(J^2=3J\)，故对 \(p\geqslant1\)，\(J^p=3^{p-1}J\)。由于 \(I_3\) 与 \(J\) 可交换，
        {: .zh }

        \[
        M^n=\alpha^nI_3+\beta\left(\sum_{k=1}^{n}\binom{n}{k}\alpha^{n-k}(3\beta)^{k-1}\right)J.
        \]

        Or \(\alpha+3\beta=1\), donc

        而 \(\alpha+3\beta=1\)，故
        {: .zh }

        \[
        M^n=\alpha^nI_3+\frac{1-\alpha^n}{3}J.
        \]

        Ainsi,

        于是
        {: .zh }

        \[
        \boxed{M^n=\left(\frac{\mu-1}{\mu+2}\right)^n I_3
        +\frac{1-\left(\frac{\mu-1}{\mu+2}\right)^n}{3}
        \begin{pmatrix}1&1&1\\1&1&1\\1&1&1\end{pmatrix}.}
        \]

4. Calculer \(a_n\) en fonction de \(n\in\mathbb{N}\).
    {: .fr-exo }

    计算 \(a_n\)（用 \(n\in\mathbb{N}\) 表示）。
    {: .zh }

    !!! sol ""

        <strong>Solution.</strong> Comme \(X_n=M^nX_0\), la première composante vaut

        <strong>解答。</strong>由于 \(X_n=M^nX_0\)，第一个分量等于
        {: .zh }

        \[
        a_n=\left(\alpha^n+\frac{1-\alpha^n}{3}\right)a_0
        +\frac{1-\alpha^n}{3}b_0+\frac{1-\alpha^n}{3}c_0,
        \]

        avec

        其中
        {: .zh }

        \[
        \alpha=\frac{\mu-1}{\mu+2}.
        \]

        Donc

        因此
        {: .zh }

        \[
        \boxed{a_n=\frac{1+2\alpha^n}{3}a_0+\frac{1-\alpha^n}{3}(b_0+c_0),
        \qquad \alpha=\frac{\mu-1}{\mu+2}.}
        \]

        On peut aussi écrire

        也可写成
        {: .zh }

        \[
        \boxed{a_n=\frac{a_0+b_0+c_0+\alpha^n(2a_0-b_0-c_0)}{3}.}
        \]

!!! warning "Vocabulaire clé<br><span class='zh-title'>重点词汇</span>"

    - <strong>suite récurrente</strong>：递推数列
    - <strong>matrice colonne</strong>：列矩阵
    - <strong>matrice dont tous les coefficients valent 1</strong>：全 1 矩阵
    - <strong>récurrence sur \(n\)</strong>：对 \(n\) 的归纳
    - <strong>en fonction de \(n\)</strong>：用 \(n\) 表示
    - <strong>terme général</strong>：通项
    - <strong>formule du binôme de Newton</strong>：牛顿二项式公式
    - <strong>coefficient</strong>：系数
    - <strong>vérification</strong>：验证
