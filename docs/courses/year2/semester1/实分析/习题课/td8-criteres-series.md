---
title: TD8 级数判别法解答
comments: true
---

# 第 8 次习题课　级数判别法

<div class="lecture-hero">
<p class="lecture-hero__fr">TD n°8 — Critères sur les séries</p>
<p class="lecture-badge">ÉNONCÉ &amp; CORRIGÉ · 题目与参考解答</p>
<p class="lecture-hero__meta">中法对照讲义 · 由 LaTeX 源文件渲染</p>
</div>

!!! info "阅读说明"

    每段先列法语原文；其下缩进、带深蓝竖条的小字号段落为中文翻译。<strong>加粗</strong>为关键词，括号内为中文释义。

## Exercices à préparer <span class="heading-zh">课前准备练习</span>

### Exercice 1 <span class="heading-zh">练习 1</span>

<p class="exo-type">Convergence absolue　绝对收敛</p>

Montrer que la série \(\displaystyle\sum\frac{e^{in}}{n^2}\) est convergente.
{: .fr-exo }

证明级数 \(\displaystyle\sum\frac{e^{in}}{n^2}\) 收敛。
{: .zh }

!!! sol ""

    <strong>Solution.</strong> Pour tout \(n\geqslant1\),
    {: .fr-exo }

    <strong>解.</strong> 对任意 \(n\geqslant1\)，
    {: .zh }

    \[
    \left|\frac{e^{in}}{n^2}\right|=\frac{1}{n^2}.
    \]

    Or la série de Riemann \(\sum1/n^2\) converge. Donc la série \(\sum e^{in}/n^2\) est absolument convergente, donc convergente.
    {: .fr-exo }

    而黎曼级数 \(\sum1/n^2\) 收敛。因此级数 \(\sum e^{in}/n^2\) 绝对收敛，从而收敛。
    {: .zh }

    \[
    \boxed{\sum_{n\geqslant1}\frac{e^{in}}{n^2}\ \text{converge}}.
    \]

### Exercice 2 <span class="heading-zh">练习 2</span>

<p class="exo-type">Critère de d'Alembert　达朗贝尔判别法</p>

Déterminer la nature des séries suivantes :
{: .fr-exo }

判断下列级数的性质：
{: .zh }

\[
\text{(a)}\ \sum\frac{n}{2^n},\qquad
\text{(b)}\ \sum\frac{n!}{2^n},\qquad
\text{(c)}\ \sum\frac{n!}{n^n}.
\]

!!! sol ""

    <strong>Solution.</strong>
    {: .fr-exo }

    <strong>解.</strong>
    {: .zh }

    <strong>(a)</strong> Posons \(u_n=n/2^n>0\). Alors
    {: .fr-exo }

    <strong>(a)</strong> 令 \(u_n=n/2^n>0\)。则
    {: .zh }

    \[
    \frac{u_{n+1}}{u_n}=\frac{n+1}{2^{n+1}}\frac{2^n}{n}
    =\frac{n+1}{2n}\longrightarrow\frac{1}{2}<1.
    \]

    Par le critère de d'Alembert, la série \(\sum n/2^n\) converge.
    {: .fr-exo }

    由达朗贝尔判别法，级数 \(\sum n/2^n\) 收敛。
    {: .zh }

    <strong>(b)</strong> Posons \(u_n=n!/2^n>0\). Alors
    {: .fr-exo }

    <strong>(b)</strong> 令 \(u_n=n!/2^n>0\)。则
    {: .zh }

    \[
    \frac{u_{n+1}}{u_n}=\frac{(n+1)!}{2^{n+1}}\frac{2^n}{n!}
    =\frac{n+1}{2}\longrightarrow+\infty.
    \]

    La série \(\sum n!/2^n\) diverge.
    {: .fr-exo }

    级数 \(\sum n!/2^n\) 发散。
    {: .zh }

    <strong>(c\)</strong> Posons \(u_n=n!/n^n>0\). Alors
    {: .fr-exo }

    <strong>(c\)</strong> 令 \(u_n=n!/n^n>0\)。则
    {: .zh }

    \[
    \frac{u_{n+1}}{u_n}=\frac{(n+1)!}{(n+1)^{n+1}}\frac{n^n}{n!}
    =\left(\frac{n}{n+1}\right)^n
    =\frac{1}{\left(1+\frac{1}{n}\right)^n}\longrightarrow\frac{1}{e}<1.
    \]

    Par le critère de d'Alembert, la série \(\sum n!/n^n\) converge.
    {: .fr-exo }

    由达朗贝尔判别法，级数 \(\sum n!/n^n\) 收敛。
    {: .zh }

    \[
    \boxed{\sum\frac{n}{2^n}\ \text{converge},\qquad
    \sum\frac{n!}{2^n}\ \text{diverge},\qquad
    \sum\frac{n!}{n^n}\ \text{converge}}.
    \]

### Exercice 3 <span class="heading-zh">练习 3</span>

<p class="exo-type">Séries géométriques　几何级数</p>

Étudier la convergence et calculer la somme de \(\displaystyle\sum_{n\geqslant0}\bigl(3+(-1)^n\bigr)^{-n}\).
{: .fr-exo }

研究级数 \(\displaystyle\sum_{n\geqslant0}\bigl(3+(-1)^n\bigr)^{-n}\) 的收敛性并求和。
{: .zh }

!!! sol ""

    <strong>Solution.</strong> Pour \(n\) pair, \(3+(-1)^n=4\), et pour \(n\) impair, \(3+(-1)^n=2\). La série est à termes positifs. On sépare les termes pairs et impairs :
    {: .fr-exo }

    <strong>解.</strong> 当 \(n\) 为偶数时 \(3+(-1)^n=4\)；当 \(n\) 为奇数时 \(3+(-1)^n=2\)。 级数为正项级数。把偶数项与奇数项分开：
    {: .zh }

    \[
    \sum_{n\geqslant0}\bigl(3+(-1)^n\bigr)^{-n}
    =\sum_{k\geqslant0}4^{-2k}+\sum_{k\geqslant0}2^{-(2k+1)}.
    \]

    Or
    {: .fr-exo }

    而
    {: .zh }

    \[
    \sum_{k\geqslant0}4^{-2k}=\sum_{k\geqslant0}\left(\frac{1}{16}\right)^k
    =\frac{1}{1-\frac{1}{16}}=\frac{16}{15},
    \]

    et
    {: .fr-exo }

    且
    {: .zh }

    \[
    \sum_{k\geqslant0}2^{-(2k+1)}=\frac{1}{2}\sum_{k\geqslant0}\left(\frac{1}{4}\right)^k
    =\frac{1}{2}\frac{1}{1-\frac{1}{4}}=\frac{2}{3}.
    \]

    Donc
    {: .fr-exo }

    因此
    {: .zh }

    \[
    \boxed{\sum_{n\geqslant0}\bigl(3+(-1)^n\bigr)^{-n}
    =\frac{16}{15}+\frac{2}{3}=\frac{26}{15}}.
    \]

    La série converge (absolument, car à termes positifs).
    {: .fr-exo }

    级数收敛（由于是正项级数，其实绝对收敛）。
    {: .zh }

### Exercice 4 <span class="heading-zh">练习 4</span>

<p class="exo-type">Série alternée et série télescopique　交错级数与裂项级数</p>

On considère la suite \((\alpha_n)\) telle que \(\forall n\in\mathbb{N}^*\), \(\alpha_n=\dfrac{(-1)^n}{\sqrt n}\).
{: .fr-exo }

考虑满足 \(\forall n\in\mathbb{N}^*\)，\(\alpha_n=\dfrac{(-1)^n}{\sqrt n}\) 的数列 \((\alpha_n)\)。
{: .zh }

<strong>1.</strong> Montrer que la série \(\sum\alpha_n\) converge mais qu'elle ne converge pas absolument.
{: .fr-exo }

证明级数 \(\sum\alpha_n\) 收敛，但不绝对收敛。
{: .zh }

!!! sol ""

    <strong>Solution.</strong> La suite \((1/\sqrt n)\) est positive, décroissante et tend vers \(0\). La série
    {: .fr-exo }

    <strong>解.</strong> 数列 \((1/\sqrt n)\) 为正、递减且趋于 \(0\)。级数
    {: .zh }

    \[
    \sum_{n\geqslant1}\frac{(-1)^n}{\sqrt n}
    \]

    converge donc par le critère des séries alternées.
    {: .fr-exo }

    因此由交错级数判别法收敛。
    {: .zh }

    En revanche,
    {: .fr-exo }

    然而，
    {: .zh }

    \[
    |\alpha_n|=\frac{1}{\sqrt n},
    \]

    et la série \(\sum1/\sqrt n\) diverge (série de Riemann d'exposant \(1/2\leqslant1\)). Donc la série \(\sum\alpha_n\) ne converge pas absolument.
    {: .fr-exo }

    而级数 \(\sum1/\sqrt n\) 发散（指数 \(1/2\leqslant1\) 的黎曼级数）。因此级数 \(\sum\alpha_n\) 不绝对收敛。
    {: .zh }

    \[
    \boxed{\sum\alpha_n\ \text{converge mais n'est pas absolument convergente}}.
    \]

<strong>2.</strong> Montrer que la série \(\sum u_n\), de terme général \(\forall n\in\mathbb{N}^*\), \(u_n=\alpha_{n+1}-\alpha_n\), converge.
{: .fr-exo }

证明通项为 \(\forall n\in\mathbb{N}^*\)，\(u_n=\alpha_{n+1}-\alpha_n\) 的级数 \(\sum u_n\) 收敛。
{: .zh }

!!! sol ""

    <strong>Solution.</strong> La somme partielle est télescopique :
    {: .fr-exo }

    <strong>解.</strong> 部分和裂项：
    {: .zh }

    \[
    \sum_{n=1}^{N}u_n=\sum_{n=1}^{N}(\alpha_{n+1}-\alpha_n)=\alpha_{N+1}-\alpha_1.
    \]

    Or \(\alpha_n\to0\) et \(\alpha_1=-1\). Donc
    {: .fr-exo }

    而 \(\alpha_n\to0\) 且 \(\alpha_1=-1\)。因此
    {: .zh }

    \[
    \sum_{n=1}^{N}u_n\longrightarrow0-(-1)=1.
    \]

    Ainsi,
    {: .fr-exo }

    于是
    {: .zh }

    \[
    \boxed{\sum_{n\geqslant1}u_n\ \text{converge et vaut }1}.
    \]

<strong>3.</strong> Montrer que la série \(\sum u_n\) ne converge pas absolument.
{: .fr-exo }

证明级数 \(\sum u_n\) 不绝对收敛。
{: .zh }

!!! sol ""

    <strong>Solution.</strong> On a
    {: .fr-exo }

    <strong>解.</strong> 有
    {: .zh }

    \[
    u_n=\alpha_{n+1}-\alpha_n
    =\frac{(-1)^{n+1}}{\sqrt{n+1}}-\frac{(-1)^n}{\sqrt n}.
    \]

    Comme \((-1)^{n+1}=-(-1)^n\),
    {: .fr-exo }

    由于 \((-1)^{n+1}=-(-1)^n\)，
    {: .zh }

    \[
    u_n=-(-1)^n\left(\frac{1}{\sqrt n}+\frac{1}{\sqrt{n+1}}\right),
    \]

    donc
    {: .fr-exo }

    因此
    {: .zh }

    \[
    |u_n|=\frac{1}{\sqrt n}+\frac{1}{\sqrt{n+1}}\sim\frac{2}{\sqrt n}.
    \]

    Or la série \(\sum1/\sqrt n\), positive, diverge. Donc, par comparaison, la série \(\sum|u_n|\) diverge.
    {: .fr-exo }

    而正项级数 \(\sum1/\sqrt n\) 发散。故由比较判别法，级数 \(\sum|u_n|\) 发散。
    {: .zh }

    \[
    \boxed{\sum u_n\ \text{ne converge pas absolument}}.
    \]

### Exercice 5 <span class="heading-zh">练习 5</span>

<p class="exo-type">Séries de Bertrand　伯特兰级数</p>

<strong>1.</strong> En dérivant la fonction \(x\mapsto\ln(\ln x)\) et en utilisant le théorème de comparaison série-intégrale, montrer que la série \(\displaystyle\sum_{n=2}^{+\infty}\frac{1}{n(\ln n)}\) diverge.
{: .fr-exo }

对函数 \(x\mapsto\ln(\ln x)\) 求导，并利用级数–积分比较定理，证明级数 \(\displaystyle\sum_{n=2}^{+\infty}\frac{1}{n(\ln n)}\) 发散。
{: .zh }

!!! sol ""

    <strong>Solution.</strong> La fonction \(f:x\mapsto\frac{1}{x\ln x}\) est positive, continue et décroissante sur \([2,+\infty[\). De plus,
    {: .fr-exo }

    <strong>解.</strong> 函数 \(f:x\mapsto\frac{1}{x\ln x}\) 在 \([2,+\infty[\) 上为正、连续且递减。此外，
    {: .zh }

    \[
    \int_2^N\frac{dx}{x\ln x}=[\ln(\ln x)]_2^N=\ln(\ln N)-\ln(\ln2)\longrightarrow+\infty.
    \]

    Par comparaison série-intégrale, la série \(\sum_{n=2}^{+\infty}\frac{1}{n\ln n}\) diverge.
    {: .fr-exo }

    由级数–积分比较，级数 \(\sum_{n=2}^{+\infty}\frac{1}{n\ln n}\) 发散。
    {: .zh }

    \[
    \boxed{\sum_{n=2}^{+\infty}\frac{1}{n\ln n}\ \text{diverge}}.
    \]

<strong>2.</strong> Soit \(\beta\in\mathbb{R}\setminus\{1\}\).
{: .fr-exo }

设 \(\beta\in\mathbb{R}\setminus\{1\}\)。
{: .zh }

<strong>(a)</strong> Calculer la dérivée de la fonction \(F_\beta:x\mapsto\ln^{1-\beta}x\). On pose \(f_\beta=\dfrac{F_\beta'}{1-\beta}\).
{: .fr-exo }

<strong>(a)</strong> 计算函数 \(F_\beta:x\mapsto\ln^{1-\beta}x\) 的导数。令 \(f_\beta=\dfrac{F_\beta'}{1-\beta}\)。
{: .zh }

!!! sol ""

    <strong>Solution.</strong> Pour \(x>1\),
    {: .fr-exo }

    <strong>解.</strong> 当 \(x>1\) 时，
    {: .zh }

    \[
    F_\beta(x)=(\ln x)^{1-\beta},
    \]

    donc
    {: .fr-exo }

    因此
    {: .zh }

    \[
    F_\beta'(x)=(1-\beta)(\ln x)^{-\beta}\frac{1}{x}.
    \]

    Ainsi,
    {: .fr-exo }

    于是
    {: .zh }

    \[
    \boxed{f_\beta(x)=\frac{F_\beta'(x)}{1-\beta}=\frac{1}{x(\ln x)^\beta}}.
    \]

<strong>(b)</strong> Faire une étude de la fonction \(f_\beta\).
{: .fr-exo }

<strong>(b)</strong> 研究函数 \(f_\beta\)。
{: .zh }

!!! sol ""

    <strong>Solution.</strong> La fonction \(f_\beta\) est définie, positive et continue sur \(]1,+\infty[\). De plus,
    {: .fr-exo }

    <strong>解.</strong> 函数 \(f_\beta\) 在 \(]1,+\infty[\) 上有定义、为正且连续。此外，
    {: .zh }

    \[
    f_\beta(x)=\frac{1}{x(\ln x)^\beta}.
    \]

    Quand \(x\to1^+\), si \(\beta>0\), alors \((\ln x)^\beta\to0^+\), donc \(f_\beta(x)\to+\infty\); si \(\beta<0\), alors \(f_\beta(x)\to0\).
    {: .fr-exo }

    当 \(x\to1^+\) 时，若 \(\beta>0\)，则 \((\ln x)^\beta\to0^+\)，故 \(f_\beta(x)\to+\infty\)；若 \(\beta<0\)，则 \(f_\beta(x)\to0\)。
    {: .zh }

    Quand \(x\to+\infty\), \(x\) domine toute puissance de \(\ln x\), donc
    {: .fr-exo }

    当 \(x\to+\infty\) 时，\(x\) 支配 \(\ln x\) 的任意幂，故
    {: .zh }

    \[
    f_\beta(x)\longrightarrow0.
    \]

    Enfin, \(f_\beta\) est dérivable et
    {: .fr-exo }

    最后，\(f_\beta\) 可导，且
    {: .zh }

    \[
    f_\beta'(x)=-x^{-2}(\ln x)^{-\beta}-\beta x^{-2}(\ln x)^{-\beta-1},
    \]

    soit
    {: .fr-exo }

    即
    {: .zh }

    \[
    \boxed{f_\beta'(x)=-\frac{\ln x+\beta}{x^2(\ln x)^{\beta+1}},\qquad x>1}.
    \]

    Le dénominateur est strictement positif sur \(]1,+\infty[\). Le signe de \(f_\beta'\) est donc l'opposé du signe de \(\ln x+\beta\).
    {: .fr-exo }

    分母在 \(]1,+\infty[\) 上严格为正。因此 \(f_\beta'\) 的符号与 \(\ln x+\beta\) 的符号相反。
    {: .zh }

    Selon la position de \(\beta\) par rapport à \(0\) on a les tableaux de variations suivants :
    {: .fr-exo }

    按 \(\beta\) 相对于 \(0\) 的位置，有如下变化表：
    {: .zh }

    <strong>Cas \(\beta>0\)</strong>
    {: .fr-exo }

    <strong>情形 \(\beta>0\)</strong>
    {: .zh }

    \[
    \begin{array}{c|cc}
    x & 1 & +\infty \\ \hline
    f_\beta'(x) & & - \\ \hline
    f_\beta(x) & +\infty & \searrow\ 0
    \end{array}
    \]

    <strong>Cas \(\beta=0\)</strong>
    {: .fr-exo }

    <strong>情形 \(\beta=0\)</strong>
    {: .zh }

    \[
    \begin{array}{c|cc}
    x & 1 & +\infty \\ \hline
    f_0'(x) & & - \\ \hline
    f_0(x) & 1 & \searrow\ 0
    \end{array}
    \]

    <strong>Cas \(\beta<0\)</strong>
    {: .fr-exo }

    <strong>情形 \(\beta<0\)</strong>
    {: .zh }

    \[
    \begin{array}{c|cccc}
    x & 1 & e^{-\beta} & & +\infty \\ \hline
    f_\beta'(x) & & + & 0 & - \\ \hline
    f_\beta(x) & 0 & \nearrow\ \dfrac{e^\beta}{(-\beta)^\beta} & \searrow & 0
    \end{array}
    \]

    Pour \(x\) assez grand, \(1+\frac{\beta}{\ln x}>0\), donc \(f_\beta'(x)<0\). La fonction \(f_\beta\) est donc positive et décroissante à partir d'un certain rang.
    {: .fr-exo }

    当 \(x\) 足够大时，\(1+\frac{\beta}{\ln x}>0\)，故 \(f_\beta'(x)<0\)。因此 \(f_\beta\) 为正，且从某一项起递减。
    {: .zh }

<strong>(c\)</strong> Montrer que pour \(n\) suffisamment grand on peut appliquer le théorème de comparaison série-intégrale pour étudier la convergence de la série
{: .fr-exo }

<strong>(c\)</strong> 证明当 \(n\) 充分大时可以应用级数–积分比较定理来研究级数
{: .zh }

\[
{\color{ExoBlue}
\sum_{n=2}^{+\infty}\frac{1}{n(\ln n)^\beta}.}
\]

!!! sol ""

    <strong>Solution.</strong> D'après l'étude précédente, \(f_\beta\) est positive, continue et décroissante sur \([N,+\infty[\) pour \(N\) assez grand. On peut donc appliquer le théorème de comparaison série-intégrale : la série \(\sum_{n\geqslant N}f_\beta(n)\) a même nature que l'intégrale
    {: .fr-exo }

    <strong>解.</strong> 由前面的研究，当 \(N\) 足够大时，\(f_\beta\) 在 \([N,+\infty[\) 上为正、 连续且递减。因此可应用级数–积分比较定理：级数 \(\sum_{n\geqslant N}f_\beta(n)\) 与积分同性质：
    {: .zh }

    \[
    \int_N^{+\infty}f_\beta(x)\,dx.
    \]

    Or, on sait \(F_\beta'=(1-\beta)f_\beta\) donc pour \(2\leqslant n<N\),
    {: .fr-exo }

    而已知 \(F_\beta'=(1-\beta)f_\beta\)，故对 \(2\leqslant n<N\)，
    {: .zh }

    \[
    \int_n^N\frac{dx}{x(\ln x)^\beta}
    =\left[\frac{F_\beta(x)}{1-\beta}\right]_n^N
    =\frac{1}{1-\beta}\left((\ln N)^{1-\beta}-(\ln n)^{1-\beta}\right).
    \]

    Donc cette intégrale converge si et seulement si \(\lim\limits_{N\to+\infty}(\ln N)^{1-\beta}<+\infty\) et \(\beta\neq1\) c'est-à-dire \(\beta>1\). Donc la série
    {: .fr-exo }

    因此该积分收敛当且仅当 \(\lim\limits_{N\to+\infty}(\ln N)^{1-\beta}<+\infty\) 且 \(\beta\neq1\)，即 \(\beta>1\)。故级数
    {: .zh }

    \[
    \sum_{n=2}^{+\infty}\frac{1}{n(\ln n)^\beta}
    \]

    converge si et seulement si \(\beta>1\).
    {: .fr-exo }

    收敛当且仅当 \(\beta>1\)。
    {: .zh }

    \[
    \boxed{\sum_{n=2}^{+\infty}\frac{1}{n(\ln n)^\beta}\ \text{converge}
    \iff\beta>1}.
    \]

<strong>3.</strong> Discuter selon les valeurs du paramètre \(\beta\in\mathbb{R}\) la nature, absolument convergente, semi-convergente ou divergente, de la série :
{: .fr-exo }

按参数 \(\beta\in\mathbb{R}\) 的取值，讨论级数的性质：绝对收敛、半收敛还是发散：
{: .zh }

\[
{\color{ExoBlue}
\sum_{n=2}^{+\infty}\frac{(-1)^n}{n(\ln n)^\beta}.}
\]

!!! sol ""

    <strong>Solution.</strong> La série est alternée. Posons
    {: .fr-exo }

    <strong>解.</strong> 级数为交错级数。令
    {: .zh }

    \[
    a_n=\frac{1}{n(\ln n)^\beta}.
    \]

    Pour \(n\) assez grand, \(a_n\) est positive, décroissante et tend vers \(0\). Par le critère des séries alternées, la série
    {: .fr-exo }

    当 \(n\) 足够大时，\(a_n\) 为正、递减且趋于 \(0\)。由交错级数判别法，级数
    {: .zh }

    \[
    \sum_{n=2}^{+\infty}(-1)^na_n
    \]

    converge pour tout \(\beta\in\mathbb{R}\).
    {: .fr-exo }

    对任意 \(\beta\in\mathbb{R}\) 都收敛。
    {: .zh }

    La convergence absolue équivaut à la convergence de
    {: .fr-exo }

    绝对收敛等价于
    {: .zh }

    \[
    \sum_{n=2}^{+\infty}\frac{1}{n(\ln n)^\beta},
    \]

    qui converge si et seulement si \(\beta>1\) d'après la question précédente.
    {: .fr-exo }

    的收敛；由前一问，它收敛当且仅当 \(\beta>1\)。
    {: .zh }

    Ainsi :
    {: .fr-exo }

    于是：
    {: .zh }

    \[
    \boxed{
    \begin{cases}
    \beta>1, & \text{la série converge absolument ;}\\[3pt]
    \beta\leqslant1, & \text{la série converge simplement, mais pas absolument
    (semi-convergente).}
    \end{cases}}
    \]

    Il n'y a pas de cas divergent.
    {: .fr-exo }

    不存在发散的情形。
    {: .zh }

!!! warning "Vocabulaire clé&nbsp;&nbsp;重点词汇<br><span class='zh-title'>第一部分（Exercices à préparer）核心术语</span>"

    - <strong>convergence absolue</strong>：绝对收敛
    - <strong>semi-convergent</strong>：半收敛
    - <strong>critère de d'Alembert</strong>：达朗贝尔判别法
    - <strong>critère des séries alternées</strong>：交错级数判别法
    - <strong>critère d'Abel</strong>：阿贝尔判别法
    - <strong>série géométrique</strong>：几何级数
    - <strong>série alternée</strong>：交错级数
    - <strong>série télescopique</strong>：裂项级数
    - <strong>série de Bertrand</strong>：伯特兰级数
    - <strong>série harmonique</strong>：调和级数
    - <strong>série de Riemann</strong>：黎曼级数
    - <strong>série à termes positifs</strong>：正项级数
    - <strong>tableau de variations</strong>：变化表
    - <strong>comparaison série--intégrale</strong>：级数–积分比较
    - <strong>discuter selon les valeurs du paramètre</strong>：按参数取值讨论
    - <strong>en déduire</strong>：由此推出

## Exercices supplémentaires <span class="heading-zh">补充练习</span>

### Exercice 6 <span class="heading-zh">练习 6</span>

<p class="exo-type">Semi-convergence ou convergence absolue　半收敛还是绝对收敛</p>

Pour \(a\in\mathbb{R}\), déterminer si les séries suivantes sont absolument convergentes, semi-convergentes ou divergentes :
{: .fr-exo }

对 \(a\in\mathbb{R}\)，判断下列级数是绝对收敛、半收敛还是发散：
{: .zh }

1. \(\displaystyle\sum_{n=1}^{+\infty}\frac{a^n}{n}\)

2. \(\displaystyle\sum_{n=1}^{+\infty}\left(\frac{an}{n+1}\right)^{n}\)

3. \(\displaystyle\sum_{n=1}^{+\infty}\frac{(-1)^{\lfloor\sqrt n\rfloor}}{n^a}\)

(Indication : regrouper les termes pour \(n\in[N^2,(N+1)^2-1]\), \(N\in\mathbb{N}^*\).)
{: .fr-exo }

（提示：把 \(n\in[N^2,(N+1)^2-1]\)，\(N\in\mathbb{N}^*\) 的项合并。）
{: .zh }

!!! sol ""

    <strong>1.</strong> <strong>Solution.</strong> <strong>1.</strong> Si \(|a|<1\), alors
    {: .fr-exo }

    <strong>解.</strong> <strong>1.</strong> 若 \(|a|<1\)，则
    {: .zh }

    \[
    \left|\frac{a^n}{n}\right|\leqslant|a|^n,
    \]

    et la série converge absolument.
    {: .fr-exo }

    级数绝对收敛。
    {: .zh }

    Si \(a=1\), on obtient la série harmonique, qui diverge.
    {: .fr-exo }

    若 \(a=1\)，得到调和级数，它发散。
    {: .zh }

    Si \(a=-1\), on obtient la série harmonique alternée, qui converge mais ne converge pas absolument : elle est semi-convergente.
    {: .fr-exo }

    若 \(a=-1\)，得到交错调和级数，它收敛但不绝对收敛：它是半收敛的。
    {: .zh }

    \[
    \boxed{
    \begin{cases}
    |a|<1, & \text{convergence absolue ;}\\
    a=-1, & \text{semi-convergence ;}\\
    a=1\ \text{ou}\ |a|>1, & \text{divergence.}
    \end{cases}}
    \]

    Si \(|a|>1\), alors
    {: .fr-exo }

    若 \(|a|>1\)，则
    {: .zh }

    \[
    \left|\frac{a^n}{n}\right|=\frac{|a|^n}{n}\longrightarrow+\infty,
    \]

    donc le terme général ne tend pas vers \(0\) : la série diverge.
    {: .fr-exo }

    故通项不趋于 \(0\)：级数发散。
    {: .zh }

!!! sol ""

    <strong>2.</strong> <strong>Solution.</strong> <strong>2.</strong> Posons
    {: .fr-exo }

    <strong>解.</strong> <strong>2.</strong> 令
    {: .zh }

    \[
    u_n=\left(\frac{an}{n+1}\right)^n.
    \]

    Alors
    {: .fr-exo }

    则
    {: .zh }

    \[
    |u_n|^{1/n}=\frac{|a|n}{n+1}\longrightarrow|a|.
    \]

    Par le critère de la racine :
    {: .fr-exo }

    由根值判别法：
    {: .zh }

    — si \(|a|<1\), la série converge absolument ;
    {: .fr-exo }

    — 若 \(|a|<1\)，级数绝对收敛；
    {: .zh }

    — si \(|a|>1\), la série diverge ;
    {: .fr-exo }

    — 若 \(|a|>1\)，级数发散；
    {: .zh }

    — si \(|a|=1\), alors
    {: .fr-exo }

    — 若 \(|a|=1\)，则
    {: .zh }

    \[
    |u_n|=\left(\frac{n}{n+1}\right)^n\longrightarrow\frac{1}{e}\neq0,
    \]

    donc le terme général ne tend pas vers \(0\) : la série diverge.
    {: .fr-exo }

    故通项不趋于 \(0\)：级数发散。
    {: .zh }

    \[
    \boxed{
    \begin{cases}
    |a|<1, & \text{convergence absolue ;}\\
    |a|\geqslant1, & \text{divergence.}
    \end{cases}}
    \]

!!! sol ""

    <strong>3.</strong> <strong>Solution.</strong> <strong>3.</strong> Posons
    {: .fr-exo }

    <strong>解.</strong> <strong>3.</strong> 令
    {: .zh }

    \[
    B_N=\sum_{n=N^2}^{(N+1)^2-1}\frac{(-1)^{\lfloor\sqrt n\rfloor}}{n^a}.
    \]

    Pour \(n\in[N^2,(N+1)^2-1]\), on a \(\lfloor\sqrt n\rfloor=N\), donc
    {: .fr-exo }

    当 \(n\in[N^2,(N+1)^2-1]\) 时，\(\lfloor\sqrt n\rfloor=N\)，故
    {: .zh }

    \[
    B_N=(-1)^N\sum_{n=N^2}^{(N+1)^2-1}\frac{1}{n^a}.
    \]

    La somme contient \(2N+1\) termes et, pour \(n\in[N^2,(N+1)^2-1]\),
    {: .fr-exo }

    该和含 \(2N+1\) 项，且对 \(n\in[N^2,(N+1)^2-1]\) 有
    {: .zh }

    \[
    \frac{1}{(N+1)^{2a}}\leqslant\frac{1}{n^a}\leqslant\frac{1}{N^{2a}}.
    \]

    Ainsi,
    {: .fr-exo }

    于是
    {: .zh }

    \[
    \frac{2N+1}{(N+1)^{2a}}\leqslant|B_N|\leqslant\frac{2N+1}{N^{2a}}.
    \]

    Donc
    {: .fr-exo }

    因此
    {: .zh }

    \[
    B_N\sim2N^{1-2a}.
    \]

    La série initiale converge absolument si et seulement si
    {: .fr-exo }

    原级数绝对收敛当且仅当
    {: .zh }

    \[
    \sum\frac{1}{n^a}
    \]

    converge, c'est-à-dire si \(a>1\).
    {: .fr-exo }

    收敛，即 \(a>1\)。
    {: .zh }

    Pour \(1/2<a\leqslant1\), on a \(B_N\sim2N^{1-2a}\) avec \(1-2a<0\), donc \(B_N\to0\) et la série alternée \(\sum(-1)^N|B_N|\) converge par le critère des séries alternées. La série initiale converge donc, mais pas absolument : elle est semi-convergente.
    {: .fr-exo }

    当 \(1/2<a\leqslant1\) 时，\(B_N\sim2N^{1-2a}\) 且 \(1-2a<0\)，故 \(B_N\to0\)， 交错级数 \(\sum(-1)^N|B_N|\) 由交错级数判别法收敛。因此原级数收敛，但不绝对收敛：它是半收敛的。
    {: .zh }

    Pour \(a\leqslant1/2\), on a \(1-2a\geqslant0\), donc \(|B_N|\) ne tend pas vers \(0\) ; la série diverge.
    {: .fr-exo }

    当 \(a\leqslant1/2\) 时，\(1-2a\geqslant0\)，故 \(|B_N|\) 不趋于 \(0\)；级数发散。
    {: .zh }

    \[
    \boxed{
    \begin{cases}
    a>1, & \text{convergence absolue ;}\\
    1/2<a\leqslant1, & \text{semi-convergence ;}\\
    a\leqslant1/2, & \text{divergence.}
    \end{cases}}
    \]

### Exercice 7 <span class="heading-zh">练习 7</span>

<p class="exo-type">Critère d'Abel　阿贝尔判别法</p>

En utilisant le critère d'Abel, étudier la convergence des séries suivantes
{: .fr-exo }

利用阿贝尔判别法研究下列级数的收敛性：
{: .zh }

\[
\text{1.}\ \sum_{n=1}^{+\infty}\frac{\ln n}{n}\sin n,
\qquad
\text{2.}\ \sum_{n=2}^{+\infty}\frac{1}{(\ln n)^2}\cos\left(\pi\frac{n^2}{n+1}\right),
\qquad
\text{3.}\ \sum_{n=1}^{+\infty}(-1)^n\frac{\sin^2n}{n}.
\]

!!! sol ""

    <strong>Solution.</strong> <strong>1.</strong> Posons
    {: .fr-exo }

    <strong>解.</strong> <strong>1.</strong> 令
    {: .zh }

    \[
    a_n=\frac{\ln n}{n},\qquad b_n=\sin n.
    \]

    La suite \((a_n)\) est positive, décroissante à partir d'un certain rang et tend vers \(0\). De plus, les sommes partielles de \((\sin n)\) sont bornées :
    {: .fr-exo }

    数列 \((a_n)\) 为正，从某一项起递减，且趋于 \(0\)。此外，\((\sin n)\) 的部分和有界：
    {: .zh }

    \[
    \left|\sum_{k=1}^{n}\sin k\right|
    \leqslant\left|\operatorname{Im}\left(\sum_{k=1}^{n}e^{ik}\right)\right|
    \leqslant\left|\frac{1-e^{in}}{1-e^i}\right|
    \leqslant\left|\frac{2}{e^{-i/2}-e^{i/2}}\right|
    \leqslant\frac{1}{\left|\sin\frac{1}{2}\right|}.
    \]

    Par le critère d'Abel, la série \(\sum a_nb_n\) converge.
    {: .fr-exo }

    由阿贝尔判别法，级数 \(\sum a_nb_n\) 收敛。
    {: .zh }

    Elle n'est pas absolument convergente : en utilisant \(|\sin n|\geqslant\sin^2n\),
    {: .fr-exo }

    它不绝对收敛：利用 \(|\sin n|\geqslant\sin^2n\)，
    {: .zh }

    \[
    \sum\frac{\ln n}{n}|\sin n|
    \geqslant\sum\frac{\ln n}{n}\sin^2n
    =\frac{1}{2}\sum\frac{\ln n}{n}-\frac{1}{2}\sum\frac{\ln n}{n}\cos(2n).
    \]

    La série \(\sum\frac{\ln n}{n}\) diverge, tandis que \(\sum\frac{\ln n}{n}\cos(2n)\) converge par Dirichlet. Donc la série des valeurs absolues diverge.
    {: .fr-exo }

    级数 \(\sum\frac{\ln n}{n}\) 发散，而 \(\sum\frac{\ln n}{n}\cos(2n)\) 由狄利克雷判别法收敛。因此绝对值级数发散。
    {: .zh }

    \[
    \boxed{\text{La série converge, mais pas absolument (semi-convergente).}}
    \]

    <strong>2.</strong> On simplifie l'argument du cosinus :
    {: .fr-exo }

    <strong>2.</strong> 化简余弦的变量：
    {: .zh }

    \[
    \frac{n^2}{n+1}=n-1+\frac{1}{n+1}.
    \]

    Donc
    {: .fr-exo }

    因此
    {: .zh }

    \[
    \cos\left(\pi\frac{n^2}{n+1}\right)
    =\cos\left(\pi(n-1)+\frac{\pi}{n+1}\right)
    =(-1)^{n-1}\cos\left(\frac{\pi}{n+1}\right).
    \]

    La série devient
    {: .fr-exo }

    级数变为
    {: .zh }

    \[
    \sum_{n=2}^{+\infty}(-1)^{n-1}\frac{\cos\left(\frac{\pi}{n+1}\right)}{(\ln n)^2}.
    \]

    Posons
    {: .fr-exo }

    令
    {: .zh }

    \[
    a_n=\frac{1}{(\ln n)^2},\qquad
    b_n=(-1)^{n-1}\cos\left(\frac{\pi}{n+1}\right).
    \]

    La suite \((a_n)\) est positive, décroissante et tend vers \(0\).
    {: .fr-exo }

    数列 \((a_n)\) 为正、递减且趋于 \(0\)。
    {: .zh }

    Pour les sommes partielles de \((b_n)\), on a, si \(n\geqslant2\)
    {: .fr-exo }

    对 \((b_n)\) 的部分和，当 \(n\geqslant2\) 时有
    {: .zh }

    \[
    \cos\left(\frac{\pi}{n+1}\right)
    =1-\frac{\pi^2}{2(n+1)^2}+o\left(\frac{1}{n^2}\right).
    \]

    Donc la série \(\sum_{n\geqslant2}\left|\cos\left(\frac{\pi}{n+1}\right)-1\right|\) converge absolument et
    {: .fr-exo }

    因此级数 \(\sum_{n\geqslant2}\left|\cos\left(\frac{\pi}{n+1}\right)-1\right|\) 绝对收敛，且
    {: .zh }

    \[
    \left|\sum_{k=2}^{n}b_k\right|
    \leqslant1+\sum_{n\geqslant2}\left|\cos\left(\frac{\pi}{n+1}\right)-1\right|.
    \]

    Les sommes partielles de \((b_n)\) sont bornées. Par le critère d'Abel, la série converge.
    {: .fr-exo }

    \((b_n)\) 的部分和有界。由阿贝尔判别法，级数收敛。
    {: .zh }

    Elle n'est pas absolument convergente, car
    {: .fr-exo }

    它不绝对收敛，因为
    {: .zh }

    \[
    \left|\frac{(-1)^{n-1}\cos(\pi/(n+1))}{(\ln n)^2}\right|\sim\frac{1}{(\ln n)^2},
    \]

    et la série \(\sum1/(\ln n)^2\) diverge.
    {: .fr-exo }

    而级数 \(\sum1/(\ln n)^2\) 发散。
    {: .zh }

    \[
    \boxed{\text{La série converge, mais pas absolument (semi-convergente).}}
    \]

    <strong>3.</strong> On écrit
    {: .fr-exo }

    <strong>3.</strong> 写成
    {: .zh }

    \[
    \sin^2n=\frac{1-\cos(2n)}{2}.
    \]

    Donc
    {: .fr-exo }

    因此
    {: .zh }

    \[
    (-1)^n\frac{\sin^2n}{n}
    =\frac{1}{2}\frac{(-1)^n}{n}-\frac{1}{2}\frac{(-1)^n\cos(2n)}{n}.
    \]

    La série \(\sum(-1)^n/n\) converge (série harmonique alternée).
    {: .fr-exo }

    级数 \(\sum(-1)^n/n\) 收敛（交错调和级数）。
    {: .zh }

    Pour la seconde série, posons
    {: .fr-exo }

    对第二个级数，令
    {: .zh }

    \[
    a_n=\frac{1}{n},\qquad b_n=(-1)^n\cos(2n).
    \]

    La suite \((a_n)\) est positive, décroissante et tend vers \(0\). Les sommes partielles de \((b_n)\) sont bornées, car
    {: .fr-exo }

    数列 \((a_n)\) 为正、递减且趋于 \(0\)。\((b_n)\) 的部分和有界，因为
    {: .zh }

    \[
    \left|\sum_{k=0}^{n}(-1)^k\cos(2k)\right|\leqslant\frac{1}{\cos1}.
    \]

    Par le critère d'Abel, la seconde série converge.
    {: .fr-exo }

    由阿贝尔判别法，第二个级数收敛。
    {: .zh }

    Ainsi la série initiale converge.
    {: .fr-exo }

    因此原级数收敛。
    {: .zh }

    Elle n'est pas absolument convergente : en utilisant \(\sin^2n=(1-\cos2n)/2\),
    {: .fr-exo }

    它不绝对收敛：利用 \(\sin^2n=(1-\cos2n)/2\)，
    {: .zh }

    \[
    \sum\frac{\sin^2n}{n}=\frac{1}{2}\sum\frac{1}{n}-\frac{1}{2}\sum\frac{\cos2n}{n}.
    \]

    La série harmonique diverge, tandis que \(\sum\cos(2n)/n\) converge par Dirichlet. Donc \(\sum\sin^2n/n\) diverge.
    {: .fr-exo }

    调和级数发散，而 \(\sum\cos(2n)/n\) 由狄利克雷判别法收敛。因此 \(\sum\sin^2n/n\) 发散。
    {: .zh }

    \[
    \boxed{\text{La série converge, mais pas absolument (semi-convergente).}}
    \]

!!! warning "Vocabulaire clé&nbsp;&nbsp;重点词汇<br><span class='zh-title'>第一部分（Exercices à préparer）核心术语（练习 6–7）</span>"

    - <strong>critère de la racine</strong>：根值判别法
    - <strong>regrouper les termes</strong>：合并项
    - <strong>partie entière \(\lfloor\cdot\rfloor\)</strong>：下取整
    - <strong>série alternée</strong>：交错级数
    - <strong>convergence absolue</strong>：绝对收敛
    - <strong>semi-convergence</strong>：半收敛
    - <strong>critère d'Abel</strong>：阿贝尔判别法
    - <strong>sommes partielles bornées</strong>：部分和有界
    - <strong>valeurs absolues</strong>：绝对值
    - <strong>par Dirichlet</strong>：由狄利克雷判别法
    - <strong>argument du cosinus</strong>：余弦的变量
    - <strong>tendre vers \(0\)</strong>：趋于 \(0\)

## Exercices supplémentaires (suite) <span class="heading-zh">补充练习（续）</span>

### Exercice 8 <span class="heading-zh">练习 8</span>

<p class="exo-type">Encadrement　夹逼</p>

Soient \((u_n)\), \((v_n)\) et \((w_n)\) des suites réelles telles que \(\forall n\in\mathbb{N}\), \(u_n\leqslant v_n\leqslant w_n\).
{: .fr-exo }

设 \((u_n)\)、\((v_n)\)、\((w_n)\) 为实数列，满足 \(\forall n\in\mathbb{N}\)，\(u_n\leqslant v_n\leqslant w_n\)。
{: .zh }

On suppose que les séries \(\sum u_n\) et \(\sum w_n\) convergent. Montrer que \(\sum v_n\) converge.
{: .fr-exo }

假设级数 \(\sum u_n\) 与 \(\sum w_n\) 收敛。证明 \(\sum v_n\) 收敛。
{: .zh }

!!! sol ""

    <strong>Solution.</strong> Comme \(u_n\leqslant v_n\leqslant w_n\), on a
    {: .fr-exo }

    <strong>解.</strong> 由于 \(u_n\leqslant v_n\leqslant w_n\)，有
    {: .zh }

    \[
    0\leqslant v_n-u_n\leqslant w_n-u_n.
    \]

    Or les séries \(\sum u_n\) et \(\sum w_n\) convergent, donc la série \(\sum(w_n-u_n)\) converge. Par comparaison de séries à termes positifs, la série \(\sum(v_n-u_n)\) converge.
    {: .fr-exo }

    而级数 \(\sum u_n\) 与 \(\sum w_n\) 收敛，故级数 \(\sum(w_n-u_n)\) 收敛。由正项级数的比较判别法，级数 \(\sum(v_n-u_n)\) 收敛。
    {: .zh }

    Enfin,
    {: .fr-exo }

    最后，
    {: .zh }

    \[
    \sum v_n=\sum u_n+\sum(v_n-u_n),
    \]

    comme somme de deux séries convergentes. Donc \(\sum v_n\) converge.
    {: .fr-exo }

    作为两个收敛级数之和。因此 \(\sum v_n\) 收敛。
    {: .zh }

    \[
    \boxed{\sum v_n\ \text{converge}}.
    \]

### Exercice 9 <span class="heading-zh">练习 9</span>

<p class="exo-type">Calcul avec la constante d'Euler　用欧拉常数计算</p>

Déterminer la somme de la série
{: .fr-exo }

求级数的和
{: .zh }

\[
{\color{ExoBlue}
\sum_{n=1}^{+\infty}(-1)^n\frac{\ln n}{n}.}
\]

!!! sol ""

    <strong>Solution.</strong> Pour \(N\geqslant1\), notons
    {: .fr-exo }

    <strong>解.</strong> 对 \(N\geqslant1\)，记
    {: .zh }

    \[
    S_{2N}=\sum_{n=1}^{2N}(-1)^n\frac{\ln n}{n}.
    \]

    En séparant les termes pairs et impairs, on a
    {: .fr-exo }

    把偶数项与奇数项分开，得
    {: .zh }

    \[
    S_{2N}=2\sum_{k=1}^{N}\frac{\ln(2k)}{2k}-\sum_{n=1}^{2N}\frac{\ln n}{n}.
    \]

    Or
    {: .fr-exo }

    而
    {: .zh }

    \[
    2\sum_{k=1}^{N}\frac{\ln(2k)}{2k}
    =\sum_{k=1}^{N}\frac{\ln2+\ln k}{k}
    =\ln2\,H_N+\sum_{k=1}^{N}\frac{\ln k}{k}.
    \]

    Donc
    {: .fr-exo }

    因此
    {: .zh }

    \[
    S_{2N}=\ln2\,H_N+\sum_{k=1}^{N}\frac{\ln k}{k}-\sum_{n=1}^{2N}\frac{\ln n}{n},
    \]

    c'est-à-dire
    {: .fr-exo }

    即
    {: .zh }

    \[
    \boxed{S_{2N}=\ln2\,H_N-\sum_{n=N+1}^{2N}\frac{\ln n}{n}}.
    \]

    Il reste à évaluer
    {: .fr-exo }

    只需估计
    {: .zh }

    \[
    T_N=\sum_{n=N+1}^{2N}\frac{\ln n}{n}.
    \]

    La fonction \(x\mapsto\frac{\ln x}{x}\) est positive et décroissante pour \(x\) assez grand. Par comparaison série-intégrale,
    {: .fr-exo }

    函数 \(x\mapsto\frac{\ln x}{x}\) 当 \(x\) 足够大时为正且递减。由级数–积分比较，
    {: .zh }

    \[
    T_N=\int_N^{2N}\frac{\ln x}{x}\,dx+o(1).
    \]

    Or
    {: .fr-exo }

    而
    {: .zh }

    \[
    \int_N^{2N}\frac{\ln x}{x}\,dx
    =\frac{1}{2}\left[(\ln x)^2\right]_N^{2N}
    =\frac{1}{2}\left((\ln(2N))^2-(\ln N)^2\right).
    \]

    Comme \(\ln(2N)=\ln N+\ln2\),
    {: .fr-exo }

    由于 \(\ln(2N)=\ln N+\ln2\)，
    {: .zh }

    \[
    \frac{1}{2}\left((\ln N+\ln2)^2-(\ln N)^2\right)
    =\ln2\,\ln N+\frac{(\ln2)^2}{2}.
    \]

    Ainsi,
    {: .fr-exo }

    于是
    {: .zh }

    \[
    T_N=\ln2\,\ln N+\frac{(\ln2)^2}{2}+o(1).
    \]

    Par conséquent,
    {: .fr-exo }

    因此
    {: .zh }

    \[
    S_{2N}=\ln2\,H_N-\ln2\,\ln N-\frac{(\ln2)^2}{2}+o(1).
    \]

    Or, par définition de la constante d'Euler,
    {: .fr-exo }

    而由欧拉常数的定义，
    {: .zh }

    \[
    H_N-\ln N\longrightarrow\gamma.
    \]

    Donc
    {: .fr-exo }

    因此
    {: .zh }

    \[
    S_{2N}\longrightarrow\gamma\ln2-\frac{(\ln2)^2}{2}.
    \]

    Enfin,
    {: .fr-exo }

    最后，
    {: .zh }

    \[
    S_{2N+1}=S_{2N}-\frac{\ln(2N+1)}{2N+1}
    \]

    et
    {: .fr-exo }

    且
    {: .zh }

    \[
    \frac{\ln(2N+1)}{2N+1}\longrightarrow0,
    \]

    donc les sommes partielles d'indice impair ont la même limite. La série converge donc et
    {: .fr-exo }

    因此奇数项部分和具有相同极限。级数收敛，且
    {: .zh }

    \[
    \boxed{\sum_{n=1}^{+\infty}(-1)^n\frac{\ln n}{n}
    =\gamma\ln2-\frac{(\ln2)^2}{2}}.
    \]

!!! warning "Vocabulaire clé&nbsp;&nbsp;重点词汇<br><span class='zh-title'>第二部分（Exercices supplémentaires）核心术语</span>"

    - <strong>encadrement</strong>：夹逼；上下界估计
    - <strong>suites réelles</strong>：实数列
    - <strong>constante d'Euler</strong>：欧拉常数 \(\gamma\)
    - <strong>regrouper les termes</strong>：合并项
    - <strong>par linéarité</strong>：由线性性
    - <strong>par comparaison</strong>：由比较
    - <strong>série harmonique</strong>：调和级数
    - <strong>passer à la limite</strong>：取极限
    - <strong>somme partielle d'indice impair</strong>：奇数项部分和
    - <strong>on obtient</strong>：得到
    - <strong>en déduire</strong>：由此推出
    - <strong>converger vers</strong>：收敛于
