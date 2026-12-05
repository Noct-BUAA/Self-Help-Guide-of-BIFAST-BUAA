---
title: TD6 部分分式分解解答
comments: true
---

# 第 6 次习题课　部分分式分解

<div class="lecture-hero">
<p class="lecture-hero__fr">TD n°6 — Décomposition en éléments simples</p>
<p class="lecture-badge">CORRIGÉ · 参考解答</p>
<p class="lecture-hero__meta">中法对照讲义 · 由 LaTeX 源文件渲染</p>
</div>

!!! info "阅读说明"

    每段先列法语原文；其下缩进、带深蓝竖条的小字号段落为中文翻译。<strong>加粗</strong>为关键词，括号内为中文释义。

## Exercices à préparer <span class="heading-zh">预备习题</span>

### Exercice 1 <span class="heading-zh">练习 1</span>

<p class="exo-type">Fractions rationnelles　有理分式</p>

Décomposer les fractions rationnelles suivantes en éléments simples sur \(\mathbb{R}\).
{: .fr-exo }

将下列有理分式在 \(\mathbb{R}\) 上分解为部分分式。
{: .zh }

1. \(x\mapsto \dfrac{1}{x^3-x}\)
    {: .fr-exo }

    !!! sol ""

        <strong>Solution.</strong> On factorise

        <strong>解答。</strong>因式分解：
        {: .zh }

        \[
        x^3-x=x(x-1)(x+1).
        \]

        On cherche

        设
        {: .zh }

        \[
        \frac{1}{x(x-1)(x+1)}=\frac{A}{x}+\frac{B}{x-1}+\frac{C}{x+1}.
        \]

        En évaluant aux pôles (un pôle est une racine du dénominateur),

        在极点处求值（极点即分母的根）：
        {: .zh }

        \[
        A=\frac{1}{(0-1)(0+1)}=-1,\qquad
        B=\frac{1}{1(1+1)}=\frac12,\qquad
        C=\frac{1}{(-1)(-2)}=\frac12.
        \]

        Donc

        因此
        {: .zh }

        \[
        \boxed{\frac{1}{x^3-x}=-\frac{1}{x}+\frac{1}{2(x-1)}+\frac{1}{2(x+1)}}.
        \]

2. \(x\mapsto \dfrac{x^3}{(x-1)(x-2)(x-3)}\)
    {: .fr-exo }

    !!! sol ""

        <strong>Solution.</strong> On a

        <strong>解答。</strong>有
        {: .zh }

        \[
        \frac{x^3}{(x-1)(x-2)(x-3)}
        =1+\frac{A}{x-1}+\frac{B}{x-2}+\frac{C}{x-3}.
        \]

        Aux pôles,

        在极点处，
        {: .zh }

        \[
        A=\frac{1}{(-1)(-2)}=\frac12,\qquad
        B=\frac{8}{(1)(-1)}=-8,\qquad
        C=\frac{27}{(2)(1)}=\frac{27}{2}.
        \]

        Ainsi,

        于是
        {: .zh }

        \[
        \boxed{\frac{x^3}{(x-1)(x-2)(x-3)}
        =1+\frac{1}{2(x-1)}-\frac{8}{x-2}+\frac{27}{2(x-3)}}.
        \]

3. \(x\mapsto \dfrac{x^3+1}{(x-1)^3}\)
    {: .fr-exo }

    !!! sol ""

        <strong>Solution.</strong> On pose \(t=x-1\), donc \(x=t+1\). Alors

        <strong>解答。</strong>令 \(t=x-1\)，即 \(x=t+1\)。则
        {: .zh }

        \[
        \frac{x^3+1}{(x-1)^3}=\frac{(t+1)^3+1}{t^3}
        =\frac{t^3+3t^2+3t+2}{t^3}
        =1+\frac{3}{t}+\frac{3}{t^2}+\frac{2}{t^3}.
        \]

        Donc, en revenant à \(x\) :

        因此，回到 \(x\)：
        {: .zh }

        \[
        \boxed{\frac{x^3+1}{(x-1)^3}=1+\frac{3}{x-1}+\frac{3}{(x-1)^2}+\frac{2}{(x-1)^3}}.
        \]

4. \(x\mapsto \dfrac{x}{x^4-1}\)
    {: .fr-exo }

    !!! sol ""

        <strong>Solution.</strong> On factorise

        <strong>解答。</strong>因式分解：
        {: .zh }

        \[
        x^4-1=(x-1)(x+1)(x^2+1).
        \]

        On cherche des réels \(A,B,C,D\) tels que pour tout \(x\neq\pm1\),

        求实数 \(A,B,C,D\)，使对一切 \(x\neq\pm1\) 有
        {: .zh }

        \[
        F:x\mapsto\frac{x}{x^4-1}=\frac{A}{x-1}+\frac{B}{x+1}+\frac{Cx+D}{x^2+1}.
        \]

        Par la symétrie \(F(-x)=-F(x)\) et l'unicité de la décomposition en éléments simples, on obtient \(A=B\) et \(D=0\).

        由对称性 \(F(-x)=-F(x)\) 及部分分式分解的唯一性，得 \(A=B\) 且 \(D=0\)。
        {: .zh }

        Au pôle réel \(1\),

        在实极点 \(1\) 处，
        {: .zh }

        \[
        A=\frac{1}{(1+1)(1^2+1)}=\frac14.
        \]

        Enfin, en faisant tendre \(x\) vers \(+\infty\), on obtient \(A+B+C=0\), d'où \(C=-\frac12\). Ainsi,

        最后，令 \(x\to+\infty\)，得 \(A+B+C=0\)，故 \(C=-\frac12\)。因此
        {: .zh }

        \[
        \boxed{\frac{x}{x^4-1}=\frac{1}{4(x-1)}+\frac{1}{4(x+1)}-\frac{x}{2(x^2+1)}}.
        \]

5. \(x\mapsto \dfrac{x^3}{(x^2+x+1)^2}\)
    {: .fr-exo }

    !!! sol ""

        <strong>Solution.</strong> On fait la division euclidienne de \(x^3\) par les puissances croissantes de \((x^2+x+1)\), alors

        <strong>解答。</strong>将 \(x^3\) 按 \((x^2+x+1)\) 的升幂作欧几里得除法，得
        {: .zh }

        \[
        x^3=(x^2+x+1)(x-1)+1.
        \]

        Donc

        因此
        {: .zh }

        \[
        \boxed{\frac{x^3}{(x^2+x+1)^2}=\frac{x-1}{x^2+x+1}+\frac{1}{(x^2+x+1)^2}}.
        \]

### Exercice 2 <span class="heading-zh">练习 2</span>

<p class="exo-type">Somme à décomposer　待分解的求和</p>

1. Décomposer la fraction rationnelle \(x\mapsto F(x)=\dfrac{1}{x(x+1)(x+2)}\) sur \(\mathbb{R}\).
    {: .fr-exo }

    将有理分式 \(x\mapsto F(x)=\dfrac{1}{x(x+1)(x+2)}\) 在 \(\mathbb{R}\) 上分解为部分分式。
    {: .zh }

    !!! sol ""

        <strong>Solution.</strong> On cherche

        <strong>解答。</strong>设
        {: .zh }

        \[
        \frac{1}{x(x+1)(x+2)}=\frac{A}{x}+\frac{B}{x+1}+\frac{C}{x+2}.
        \]

        Aux pôles,

        在极点处，
        {: .zh }

        \[
        A=\frac{1}{(0+1)(0+2)}=\frac12,\qquad
        B=\frac{1}{(-1)(1)}=-1,\qquad
        C=\frac{1}{(-2)(-1)}=\frac12.
        \]

        Donc

        因此
        {: .zh }

        \[
        \boxed{F(x)=\frac{1}{2x}-\frac{1}{x+1}+\frac{1}{2(x+2)}}.
        \]

2. Soit \(n\in\mathbb{N}^{*}\). Simplifier l'expression \(S_n=\displaystyle\sum_{k=1}^{n}\frac{1}{k(k+1)(k+2)}\).
    {: .fr-exo }

    设 \(n\in\mathbb{N}^{*}\)。化简表达式 \(S_n=\displaystyle\sum_{k=1}^{n}\frac{1}{k(k+1)(k+2)}\)。
    {: .zh }

    !!! sol ""

        <strong>Solution.</strong> D'après la question précédente,

        <strong>解答。</strong>由上一问，
        {: .zh }

        \[
        \frac{1}{k(k+1)(k+2)}=\frac{1}{2k}-\frac{1}{k+1}+\frac{1}{2(k+2)}.
        \]

        Alors, pour \(n\geqslant2\), en sommant pour \(k=1,\dots,n\),

        于是，对 \(n\geqslant2\)，将 \(k=1,\dots,n\) 求和：
        {: .zh }

        \[
        \begin{aligned}
        S_n&=\frac12\sum_{k=1}^{n}\frac1k-\sum_{k=1}^{n}\frac{1}{k+1}
        +\frac12\sum_{k=1}^{n}\frac{1}{k+2}\\
        &=\frac12\sum_{k=1}^{n}\frac1k-\sum_{k=2}^{n+1}\frac1k
        +\frac12\sum_{k=3}^{n+2}\frac1k\\
        &=\frac12+\frac14-\frac12-\frac{1}{n+1}
        +\frac12\left(\frac{1}{n+1}+\frac{1}{n+2}\right)\\
        &=\frac14-\frac{1}{2(n+1)(n+2)}.
        \end{aligned}
        \]

        Ainsi,

        因此
        {: .zh }

        \[
        \boxed{S_n=\frac14-\frac{1}{2(n+1)(n+2)}}.
        \]

3. En déduire \(\displaystyle\lim_{n\to+\infty}S_n\).
    {: .fr-exo }

    由此推出 \(\displaystyle\lim_{n\to+\infty}S_n\)。
    {: .zh }

    !!! sol ""

        <strong>Solution.</strong> Comme

        <strong>解答。</strong>由于
        {: .zh }

        \[
        \frac{1}{2(n+1)(n+2)}\longrightarrow 0,
        \]

        on obtient

        得到
        {: .zh }

        \[
        \boxed{\lim_{n\to+\infty}S_n=\frac14.}
        \]

### Exercice 3 <span class="heading-zh">练习 3</span>

<p class="exo-type">Somme télescopique　裂项求和</p>

1. Décomposer la fraction rationnelle \(x\mapsto F(x)=\dfrac{x^2+x-1}{x^4+x^2+1}\) sur \(\mathbb{R}\).
    {: .fr-exo }

    将有理分式 \(x\mapsto F(x)=\dfrac{x^2+x-1}{x^4+x^2+1}\) 在 \(\mathbb{R}\) 上分解为部分分式。
    {: .zh }

    !!! sol ""

        <strong>Solution.</strong> On factorise

        <strong>解答。</strong>因式分解：
        {: .zh }

        \[
        x^4+x^2+1=(x^2+1)^2-x^2=(x^2-x+1)(x^2+x+1).
        \]

        On cherche

        设
        {: .zh }

        \[
        F(x)=\frac{Ax+B}{x^2-x+1}+\frac{Cx+D}{x^2+x+1}.
        \]

        En faisant \(x\to+\infty\), on obtient \(A+C=0\). En faisant \(x=0\), on obtient \(B+D=-1\). Enfin, en \(x=i\), on obtient

        令 \(x\to+\infty\) 得 \(A+C=0\)；令 \(x=0\) 得 \(B+D=-1\)；最后令 \(x=i\)，得
        {: .zh }

        \[
        i-2=\frac{Ai+B}{-i}+\frac{Ci+D}{i}.
        \]

        D'où \(B-D+i(A-C)=1+2i\) et les deux équations \(B-D=1\) et \(A-C=2\). On résout et on trouve

        由此 \(B-D+i(A-C)=1+2i\)，即 \(B-D=1\) 与 \(A-C=2\)。解之得
        {: .zh }

        \[
        A=1,\qquad B=0,\qquad C=-1,\qquad D=-1.
        \]

        Donc

        因此
        {: .zh }

        \[
        \boxed{F(x)=\frac{x}{x^2-x+1}-\frac{x+1}{x^2+x+1}}.
        \]

2. Soit \(n\in\mathbb{N}^{*}\). On pose \(S_n=\displaystyle\sum_{k=1}^{n}F(k)\). Calculer \(S_n\) en fonction de \(n\) puis trouver sa limite en \(n\to+\infty\).
    {: .fr-exo }

    设 \(n\in\mathbb{N}^{*}\)。令 \(S_n=\displaystyle\sum_{k=1}^{n}F(k)\)。 计算 \(S_n\)（用 \(n\) 表示），再求其在 \(n\to+\infty\) 时的极限。
    {: .zh }

    !!! sol ""

        <strong>Solution.</strong> On remarque que pour \(k\in\mathbb{N}\),

        <strong>解答。</strong>注意对 \(k\in\mathbb{N}\)，
        {: .zh }

        \[
        (k+1)^2-(k+1)+1=k^2+k+1.
        \]

        Ainsi,

        因此
        {: .zh }

        \[
        F(k)=\frac{k}{k^2-k+1}-\frac{k+1}{(k+1)^2-(k+1)+1}.
        \]

        En posant

        令
        {: .zh }

        \[
        g:k\mapsto\frac{k}{k^2-k+1},
        \]

        on a

        有
        {: .zh }

        \[
        F(k)=g(k)-g(k+1).
        \]

        La somme est donc télescopique :

        该和因此可裂项相消：
        {: .zh }

        \[
        S_n=\sum_{k=1}^{n}\bigl(g(k)-g(k+1)\bigr)=g(1)-g(n+1).
        \]

        Or \(g(1)=1\) et

        而 \(g(1)=1\)，且
        {: .zh }

        \[
        g(n+1)=\frac{n+1}{(n+1)^2-(n+1)+1}=\frac{n+1}{n^2+n+1}.
        \]

        Donc

        因此
        {: .zh }

        \[
        \boxed{S_n=1-\frac{n+1}{n^2+n+1}}.
        \]

        Enfin, quand \(n\to+\infty\),

        最后，当 \(n\to+\infty\) 时，
        {: .zh }

        \[
        \frac{n+1}{n^2+n+1}\longrightarrow 0,
        \]

        donc

        故
        {: .zh }

        \[
        \boxed{\lim_{n\to+\infty}S_n=1.}
        \]

### Exercice 4 <span class="heading-zh">练习 4</span>

<p class="exo-type">Primitives　原函数</p>

Pour chacune des fonctions suivantes, calculer une primitive sur un des intervalles de l'ensemble de définition.
{: .fr-exo }

对下列每个函数，在其定义域的某个区间上计算一个原函数。
{: .zh }

1. \(x\mapsto \dfrac{1}{x^2(x^2+1)}\)
    {: .fr-exo }

    !!! sol ""

        <strong>Solution.</strong> On a

        <strong>解答。</strong>有
        {: .zh }

        \[
        \frac{1}{x^2(x^2+1)}=\frac{1}{x^2}-\frac{1}{x^2+1}.
        \]

        Donc une primitive sur un intervalle ne contenant pas \(0\) est

        因此，在不含 \(0\) 的区间上的一个原函数为
        {: .zh }

        \[
        \boxed{F(x)=-\frac1x-\arctan x.}
        \]

2. \(x\mapsto \dfrac{x^2}{x^3-1}\)
    {: .fr-exo }

    !!! sol ""

        <strong>Solution.</strong> On remarque que

        <strong>解答。</strong>注意
        {: .zh }

        \[
        \frac{x^2}{x^3-1}=\frac13\cdot\frac{3x^2}{x^3-1}.
        \]

        Donc une primitive sur un intervalle ne contenant pas \(1\) est

        因此，在不含 \(1\) 的区间上的一个原函数为
        {: .zh }

        \[
        \boxed{F(x)=\frac13\ln|x^3-1|.}
        \]

3. \(x\mapsto \dfrac{1}{x^4-x^2-2}\)
    {: .fr-exo }

    !!! sol ""

        <strong>Solution.</strong> On factorise

        <strong>解答。</strong>因式分解：
        {: .zh }

        \[
        x^4-x^2-2=(x^2-2)(x^2+1).
        \]

        On décompose

        分解：
        {: .zh }

        \[
        \frac{1}{(x^2-2)(x^2+1)}=\frac13\left(\frac{1}{x^2-2}-\frac{1}{x^2+1}\right),
        \]

        et

        且
        {: .zh }

        \[
        \frac{1}{x^2-2}=\frac{1}{(x-\sqrt2)(x+\sqrt2)}
        =\frac{1/(2\sqrt2)}{x-\sqrt2}-\frac{1/(2\sqrt2)}{x+\sqrt2}.
        \]

        Donc

        因此
        {: .zh }

        \[
        \int\frac{dx}{x^2-2}=\frac{1}{2\sqrt2}\ln\left|\frac{x-\sqrt2}{x+\sqrt2}\right|.
        \]

        De plus

        又
        {: .zh }

        \[
        \int\frac{dx}{x^2+1}=\arctan x.
        \]

        Donc une primitive sur un intervalle ne contenant pas \(\pm\sqrt2\) est

        因此，在不含 \(\pm\sqrt2\) 的区间上的一个原函数为
        {: .zh }

        \[
        \boxed{F(x)=\frac{1}{6\sqrt2}\ln\left|\frac{x-\sqrt2}{x+\sqrt2}\right|-\frac13\arctan x.}
        \]

!!! warning "Vocabulaire clé<br><span class='zh-title'>重点词汇</span>"

    - <strong>décomposition en éléments simples</strong>：部分分式分解
    - <strong>fraction rationnelle</strong>：有理分式
    - <strong>pôle simple / pôle double / pôle multiple</strong>：单极点 / 二重极点 / 重极点
    - <strong>numérateur / dénominateur</strong>：分子 / 分母
    - <strong>division euclidienne</strong>：欧几里得除法
    - <strong>identification des coefficients</strong>：系数比较
    - <strong>somme télescopique</strong>：裂项求和
    - <strong>primitive</strong>：原函数
    - <strong>ensemble de définition</strong>：定义域
    - <strong>en fonction de \(n\)</strong>：用 \(n\) 表示
    - <strong>en déduire</strong>：由此推出

## Exercices supplémentaires <span class="heading-zh">补充习题</span>

### Exercice 5 <span class="heading-zh">练习 5</span>

<p class="exo-type">Dérivée de polynôme　多项式的导数</p>

Soit \(P\) un polynôme de \(\mathbb{R}[X]\), de degré \(n\geqslant1\), possédant \(n\) racines réelles distinctes et non nulles \((x_k)_{1\leqslant k\leqslant n}\).
{: .fr-exo }

设 \(P\) 是 \(\mathbb{R}[X]\) 中的多项式，次数 \(n\geqslant1\)，具有 \(n\) 个互异且非零的实根 \((x_k)_{1\leqslant k\leqslant n}\)。
{: .zh }

1. Décomposer en éléments simples la fraction rationnelle \(x\mapsto\dfrac{1}{xP(x)}\).
    {: .fr-exo }

    将有理分式 \(x\mapsto\dfrac{1}{xP(x)}\) 分解为部分分式。
    {: .zh }

    !!! sol ""

        <strong>Solution.</strong> Le polynôme \(P\) est de degré \(n\), donc il existe \(\lambda\neq0\) tel que

        <strong>解答。</strong>\(P\) 是 \(n\) 次多项式，故存在 \(\lambda\neq0\) 使
        {: .zh }

        \[
        P=\lambda\prod_{k=1}^{n}(X-x_k).
        \]

        Les pôles sont \(0\) et les \(x_k\), tous simples. On écrit

        极点为 \(0\) 与各 \(x_k\)，全为单极点。设
        {: .zh }

        \[
        \frac{1}{xP(x)}=\frac{1}{\lambda x\prod_{k=1}^{n}(x-x_k)}
        =\frac{A_0}{x}+\sum_{k=1}^{n}\frac{A_k}{x-x_k}.
        \]

        Au pôle \(0\),

        在极点 \(0\) 处，
        {: .zh }

        \[
        A_0=\frac{1}{P(0)}.
        \]

        Au pôle \(x_k\),

        在极点 \(x_k\) 处，
        {: .zh }

        \[
        A_k=\frac{1}{\lambda x_k\prod_{j=1,\,j\neq k}^{n}(x_k-x_j)}.
        \]

        Donc

        因此
        {: .zh }

        \[
        \boxed{\frac{1}{xP(x)}=\frac{1}{P(0)}\cdot\frac1x
        +\sum_{k=1}^{n}\frac{1}{\lambda x_k\prod_{j=1,\,j\neq k}^{n}(x_k-x_j)}\cdot\frac{1}{x-x_k}}.
        \]

2. En déduire la somme \(\displaystyle\sum_{k=1}^{n}\frac{1}{x_kP'(x_k)}\).
    {: .fr-exo }

    由此推出和式 \(\displaystyle\sum_{k=1}^{n}\frac{1}{x_kP'(x_k)}\)。
    {: .zh }

    !!! sol ""

        <strong>Solution.</strong> On a

        <strong>解答。</strong>有
        {: .zh }

        \[
        P'(X)=\lambda\sum_{k=1}^{n}\prod_{j=1,\,j\neq k}^{n}(X-x_j)
        \]

        donc pour \(1\leqslant k\leqslant n\),

        故对 \(1\leqslant k\leqslant n\)，
        {: .zh }

        \[
        P'(x_k)=\lambda\prod_{j=1,\,j\neq k}^{n}(x_k-x_j)
        \]

        et on a

        于是
        {: .zh }

        \[
        \frac{1}{xP(x)}=\frac{1}{P(0)}\cdot\frac1x
        +\sum_{k=1}^{n}\frac{1}{x_kP'(x_k)}\cdot\frac{1}{x-x_k}.
        \]

        En multipliant la décomposition par \(x\) et en faisant tendre \(x\) vers \(+\infty\), on obtient

        将分解式乘以 \(x\) 并令 \(x\to+\infty\)，得
        {: .zh }

        \[
        0=\frac{1}{P(0)}+\sum_{k=1}^{n}\frac{1}{x_kP'(x_k)}.
        \]

        Donc

        因此
        {: .zh }

        \[
        \boxed{\sum_{k=1}^{n}\frac{1}{x_kP'(x_k)}=-\frac{1}{P(0)}}.
        \]

### Exercice 6 <span class="heading-zh">练习 6</span>

<p class="exo-type">Pôle simple　单极点</p>

1. Soit \(x\mapsto F(x)=\dfrac{N(x)}{D(x)}\) une fraction rationnelle avec \(N\) et \(D\) deux polynômes de \(\mathbb{C}[X]\) sans racine commune. Soit \(\alpha\) une racine simple de \(D\).
    {: .fr-exo }

    设有理分式 \(x\mapsto F(x)=\dfrac{N(x)}{D(x)}\)，其中 \(N\) 与 \(D\) 是 \(\mathbb{C}[X]\) 中无公根的两个多项式。设 \(\alpha\) 是 \(D\) 的单根。
    {: .zh }

    1. On pose \(D=(X-\alpha)D_1\) avec \(D_1\in\mathbb{C}[X]\). Calculer le coefficient \(a_\alpha\in\mathbb{C}\) de l'élément simple \(x\mapsto\dfrac{1}{x-\alpha}\) dans la décomposition de \(x\mapsto F(x)\) en éléments simples.
        {: .fr-exo }

        令 \(D=(X-\alpha)D_1\)，其中 \(D_1\in\mathbb{C}[X]\)。计算 \(x\mapsto F(x)\) 的部分分式分解中，分式 \(x\mapsto\dfrac{1}{x-\alpha}\) 的系数 \(a_\alpha\in\mathbb{C}\)。
        {: .zh }

        !!! sol ""

            <strong>Solution.</strong> Au voisinage de \(\alpha\),

            <strong>解答。</strong>在 \(\alpha\) 附近，
            {: .zh }

            \[
            F(x)=\frac{a_\alpha}{x-\alpha}+R(x)
            \]

            avec \(R\) une fraction rationnelle dont \(\alpha\) n'est pas un pôle.

            其中 \(R\) 是以 \(\alpha\) 为非极点的有理分式。
            {: .zh }

            En multipliant par \(x-\alpha\) on obtient

            两边乘以 \(x-\alpha\)，得
            {: .zh }

            \[
            a_\alpha+(x-\alpha)R(x)=(x-\alpha)F(x)
            =\frac{(x-\alpha)N(x)}{(x-\alpha)D_1(x)}=\frac{N(x)}{D_1(x)}.
            \]

            D'où, en évaluant en \(\alpha\),

            在 \(\alpha\) 处求值，得
            {: .zh }

            \[
            \boxed{a_\alpha=\frac{N(\alpha)}{D_1(\alpha)}}.
            \]

    2. Montrer que \(D'(\alpha)=D_1(\alpha)\).
        {: .fr-exo }

        证明 \(D'(\alpha)=D_1(\alpha)\)。
        {: .zh }

        !!! sol ""

            <strong>Solution.</strong> On dérive \(D=(X-\alpha)D_1\) :

            <strong>解答。</strong>对 \(D=(X-\alpha)D_1\) 求导：
            {: .zh }

            \[
            D'=D_1+(X-\alpha)D_1',
            \]

            d'où, en évaluant en \(\alpha\),

            因此在 \(\alpha\) 处取值，
            {: .zh }

            \[
            \boxed{D'(\alpha)=D_1(\alpha)}.
            \]

    3. En déduire une expression de \(a_\alpha\) en fonction de \(N(\alpha)\) et \(D'(\alpha)\).
        {: .fr-exo }

        由此给出 \(a_\alpha\) 用 \(N(\alpha)\) 与 \(D'(\alpha)\) 表示的表达式。
        {: .zh }

        !!! sol ""

            <strong>Solution.</strong> En reportant le résultat de (b) dans celui de (a) :

            <strong>解答。</strong>将 (b) 的结果代入 (a)：
            {: .zh }

            \[
            \boxed{a_\alpha=\frac{N(\alpha)}{D'(\alpha)}}.
            \]

2. Décomposer en éléments simples sur \(\mathbb{C}\) la fraction rationnelle \(x\mapsto F(x)=\dfrac{x^4}{x^5+1}\).
    {: .fr-exo }

    将有理分式 \(x\mapsto F(x)=\dfrac{x^4}{x^5+1}\) 在 \(\mathbb{C}\) 上分解为部分分式。
    {: .zh }

    !!! sol ""

        <strong>Solution.</strong> Les pôles sont les racines cinquièmes de \(-1\) :

        <strong>解答。</strong>极点为 \(-1\) 的五次方根：
        {: .zh }

        \[
        \alpha_k=e^{i(\pi+2k\pi)/5},\qquad\text{où } k=0,1,2,3,4.
        \]

        Elles sont toutes simples. Pour chaque \(k\),

        它们都是单极点。对每个 \(k\)，
        {: .zh }

        \[
        a_{\alpha_k}=\frac{N(\alpha_k)}{D'(\alpha_k)}
        =\frac{\alpha_k^4}{5\alpha_k^4}=\frac15.
        \]

        Donc

        因此
        {: .zh }

        \[
        \boxed{\frac{x^4}{x^5+1}=\frac15\sum_{k=0}^{4}\frac{1}{x-\alpha_k},
        \qquad \alpha_k=e^{i(\pi+2k\pi)/5}}.
        \]

### Exercice 7 <span class="heading-zh">练习 7</span>

<p class="exo-type">Fractions rationnelles　有理分式</p>

Décomposer en éléments simples sur \(\mathbb{R}\) les fractions rationnelles suivantes :
{: .fr-exo }

将下列有理分式在 \(\mathbb{R}\) 上分解为部分分式：
{: .zh }

1. \(x\mapsto F(x)=\dfrac{x+1}{x^3+2x^2}\)
    {: .fr-exo }

    !!! sol ""

        <strong>Solution.</strong> On factorise

        <strong>解答。</strong>因式分解：
        {: .zh }

        \[
        x^3+2x^2=x^2(x+2).
        \]

        On cherche

        设
        {: .zh }

        \[
        \frac{x+1}{x^2(x+2)}=\frac{A}{x}+\frac{B}{x^2}+\frac{C}{x+2}.
        \]

        Aux pôles, \(B=\frac12\) et \(C=-\frac14\).

        在极点处，\(B=\frac12\)，\(C=-\frac14\)。
        {: .zh }

        En faisant \(x\to+\infty\), on obtient \(A+C=0\) donc \(A=\frac14\).

        令 \(x\to+\infty\) 得 \(A+C=0\)，故 \(A=\frac14\)。
        {: .zh }

        Finalement

        最终
        {: .zh }

        \[
        \boxed{\frac{x+1}{x^3+2x^2}=\frac{1}{4x}+\frac{1}{2x^2}-\frac{1}{4(x+2)}}.
        \]

2. \(x\mapsto F(x)=\dfrac{x-1}{x^3(x+1)}\)
    {: .fr-exo }

    !!! sol ""

        <strong>Solution.</strong> On cherche

        <strong>解答。</strong>设
        {: .zh }

        \[
        \frac{x-1}{x^3(x+1)}=\frac{A}{x}+\frac{B}{x^2}+\frac{C}{x^3}+\frac{D}{x+1}.
        \]

        Aux pôles \(0\) et \(-1\) puis en faisant \(x\to+\infty\), on obtient

        在极点 \(0\) 与 \(-1\) 处，再令 \(x\to+\infty\)，得
        {: .zh }

        \[
        C=-1,\qquad D=2,\qquad A=-2.
        \]

        En prenant \(x=1\), on obtient \(A+B+C+\frac{D}{2}=0\) et donc \(B=2\).

        取 \(x=1\)，得 \(A+B+C+\frac{D}{2}=0\)，故 \(B=2\)。
        {: .zh }

        Finalement

        最终
        {: .zh }

        \[
        \boxed{\frac{x-1}{x^3(x+1)}=-\frac{2}{x}+\frac{2}{x^2}-\frac{1}{x^3}+\frac{2}{x+1}}.
        \]

3. \(x\mapsto F(x)=\dfrac{x^2}{(x^4+x^2+1)^2}\)
    {: .fr-exo }

    !!! sol ""

        <strong>Solution.</strong> On a la factorisation

        <strong>解答。</strong>有因式分解
        {: .zh }

        \[
        x^4+x^2+1=(x^2+1)^2-x^2=(x^2+x+1)(x^2-x+1).
        \]

        On écrit, en utilisant la parité de \(F\), et par unicité de la décomposition en éléments simples,

        利用 \(F\) 的偶性及部分分式分解的唯一性，设
        {: .zh }

        \[
        \frac{x^2}{(x^2+x+1)^2(x^2-x+1)^2}
        =\frac{Ax+B}{x^2-x+1}+\frac{Cx+D}{(x^2-x+1)^2}
        +\frac{-Ax+B}{x^2+x+1}+\frac{-Cx+D}{(x^2+x+1)^2}.
        \]

        En multipliant par \((x^2+x+1)^2\), en évaluant au pôle \(j=e^{2i\pi/3}\) où \(j^2+j+1=0\), on a

        乘以 \((x^2+x+1)^2\)，在极点 \(j=e^{2i\pi/3}\)（满足 \(j^2+j+1=0\)）处求值，得
        {: .zh }

        \[
        -Cj+D=\frac14,\qquad\text{donc } C=0 \text{ et } D=\frac14.
        \]

        En \(x=0\), on obtient \(B=-\frac14\).

        令 \(x=0\)，得 \(B=-\frac14\)。
        {: .zh }

        Par ailleurs quand on fait \(x\to+\infty\) le terme dominant est

        此外，当 \(x\to+\infty\) 时主项为
        {: .zh }

        \[
        (Ax+B)(x^2+x+1)+(-Ax+B)(x^2-x+1)=(A+B+A+B)x^2+o(x^2)
        \]

        on obtient donc \(A+B=0\) et donc \(A=\frac14\). Finalement

        故 \(A+B=0\)，从而 \(A=\frac14\)。最终
        {: .zh }

        \[
        \boxed{
        \begin{aligned}
        F(x)&=\frac{x-1}{4(x^2-x+1)}+\frac{1}{4(x^2-x+1)^2}\\[2pt]
        &\qquad-\frac{x+1}{4(x^2+x+1)}+\frac{1}{4(x^2+x+1)^2}.
        \end{aligned}}
        \]

4. \(x\mapsto F(x)=\dfrac{1}{x(x^2+1)^2}\)
    {: .fr-exo }

    !!! sol ""

        <strong>Solution.</strong> En tenant compte de l'imparité de \(F\), et par unicité de la décomposition en éléments simples, on cherche

        <strong>解答。</strong>利用 \(F\) 的奇性及部分分式分解的唯一性，设
        {: .zh }

        \[
        \frac{1}{x(x^2+1)^2}=\frac{A}{x}+\frac{Bx}{x^2+1}+\frac{Cx}{(x^2+1)^2}.
        \]

        Aux pôles \(0\) et \(i\) puis en faisant \(x\to+\infty\) on obtient

        在极点 \(0\) 与 \(i\) 处，再令 \(x\to+\infty\)，得
        {: .zh }

        \[
        A=1,\qquad B=-1,\qquad C=-1.
        \]

        Donc

        因此
        {: .zh }

        \[
        \boxed{\frac{1}{x(x^2+1)^2}=\frac{1}{x}-\frac{x}{x^2+1}-\frac{x}{(x^2+1)^2}}.
        \]

5. \(x\mapsto F(x)=\dfrac{1}{x^{2n}-1}\), \(n\in\mathbb{N}^{*}\)
    {: .fr-exo }

    !!! sol ""

        <strong>Solution.</strong> Les pôles sont les racines \(2n\)-ièmes de l'unité :

        <strong>解答。</strong>极点为 \(2n\) 次单位根：
        {: .zh }

        \[
        \alpha_k=e^{ik\pi/n},\qquad k=0,1,\dots,2n-1.
        \]

        Elles sont simples, donc sur \(\mathbb{C}\),

        它们都是单极点，故在 \(\mathbb{C}\) 上
        {: .zh }

        \[
        \frac{1}{x^{2n}-1}=\sum_{k=0}^{2n-1}\frac{a_k}{x-\alpha_k}.
        \]

        Pour chaque \(k\), si \(F(x)=\dfrac{N(x)}{D(x)}\),

        对每个 \(k\)，若 \(F(x)=\dfrac{N(x)}{D(x)}\)，则
        {: .zh }

        \[
        a_k=\frac{N(\alpha_k)}{D'(\alpha_k)}
        =\frac{1}{2n\alpha_k^{2n-1}}=\frac{\alpha_k}{2n}.
        \]

        Donc, sur \(\mathbb{C}\),

        因此在 \(\mathbb{C}\) 上
        {: .zh }

        \[
        \frac{1}{x^{2n}-1}=\frac{1}{2n}\sum_{k=0}^{2n-1}\frac{\alpha_k}{x-\alpha_k}.
        \]

        En regroupant les racines conjuguées \(\alpha\) et \(\bar\alpha\),

        合并共轭根 \(\alpha\) 与 \(\bar\alpha\)：
        {: .zh }

        \[
        \frac{\alpha}{x-\alpha}+\frac{\bar\alpha}{x-\bar\alpha}
        =\frac{(\alpha+\bar\alpha)x-2}{x^2-(\alpha+\bar\alpha)x+1}
        =2\,\frac{\operatorname{Re}(\alpha)x-1}{x^2-2\operatorname{Re}(\alpha)x+1}.
        \]

        on obtient sur \(\mathbb{R}\)

        得到 \(\mathbb{R}\) 上的分解
        {: .zh }

        \[
        \boxed{
        \frac{1}{x^{2n}-1}
        =\frac{1}{2n(x-1)}-\frac{1}{2n(x+1)}
        +\frac{1}{n}\sum_{k=1}^{n-1}
        \frac{\cos\!\left(\frac{k\pi}{n}\right)x-1}
        {x^2-2\cos\!\left(\frac{k\pi}{n}\right)x+1}}.
        \]

!!! warning "Vocabulaire clé<br><span class='zh-title'>重点词汇</span>"

    - <strong>racine simple / racine multiple</strong>：单根 / 重根
    - <strong>sans racine commune</strong>：无公根
    - <strong>polynômes premiers entre eux</strong>：互素多项式
    - <strong>pôle simple</strong>：单极点
    - <strong>coefficient</strong>：系数
    - <strong>racine \(n\)-ième de l'unité</strong>：\(n\) 次单位根
    - <strong>module</strong>：模
    - <strong>conjugué</strong>：共轭
    - <strong>en passant à la limite</strong>：取极限
    - <strong>on obtient</strong>：我们得到
    - <strong>vérifier</strong>：验证
    - <strong>ce qui donne</strong>：这给出
