---
title: TD10 连续性解答
comments: true
---

# 第 10 次习题课　连续性

<div class="lecture-hero">
<p class="lecture-hero__fr">TD n°10 — Continuité</p>
<p class="lecture-badge">ÉNONCÉ &amp; CORRIGÉ · 题目与参考解答</p>
<p class="lecture-hero__meta">中法对照讲义 · 由 LaTeX 源文件渲染</p>
</div>

!!! info "阅读说明"

    每段先列法语原文；其下缩进、带深蓝竖条的小字号段落为中文翻译。<strong>加粗</strong>为关键词，括号内为中文释义。方框内为按法国习题课标准方式撰写的参考解答：先引用定理，再逐步推导，最后框出结论。

    本页为第 10 次习题课的题目与参考解答，与第 4 章「函数的极限与连续性」配套。

## Exercices à préparer <span class="heading-zh">课前准备练习</span>

### Exercice 1 <span class="heading-zh">练习 1</span>

<p class="exo-type">Prolongement par continuité　连续延拓</p>

On considère la fonction \(f:x\mapsto(1+x)^{-1/x}\) définie sur \(]-1,0[\cup]0,+\infty[\).<br> Montrer que \(f\) admet des prolongements par continuité en \(0\) et en \(-1\).
{: .fr-exo }

考虑定义在 \(]-1,0[\cup]0,+\infty[\) 上的函数 \(f:x\mapsto(1+x)^{-1/x}\)。<br> 证明 \(f\) 在 \(0\) 与 \(-1\) 处有连续延拓。
{: .zh }

!!! sol ""

    <strong>Solution.</strong> Pour \(x>0\) ou \(x\in ]-1,0[\), on a
    {: .fr-exo }

    <strong>解.</strong> 对 \(x>0\) 或 \(x\in ]-1,0[\)，有
    {: .zh }

    \[
    \ln f(x)=-\frac{1}{x}\ln(1+x).
    \]

    Quand \(x\to0\), \(\ln(1+x)\sim x\), donc
    {: .fr-exo }

    当 \(x\to0\) 时，\(\ln(1+x)\sim x\)，故
    {: .zh }

    \[
    \ln f(x)\longrightarrow-1.
    \]

    Ainsi, par continuité de \(\exp\),
    {: .fr-exo }

    因此，由 \(\exp\) 的连续性，
    {: .zh }

    \[
    \boxed{\lim_{x\to0}f(x)=e^{-1}.}
    \]

    On peut donc prolonger \(f\) en \(0\) en posant \(f(0)=e^{-1}\).
    {: .fr-exo }

    于是可令 \(f(0)=e^{-1}\)，把 \(f\) 连续延拓到 \(0\)。
    {: .zh }

    Quand \(x\to-1^+\), posons \(u=1+x>0\). Alors \(x=-1+u\) et
    {: .fr-exo }

    当 \(x\to-1^+\) 时，令 \(u=1+x>0\)。则 \(x=-1+u\)，且
    {: .zh }

    \[
    f(x)=u^{1/(1-u)}=\exp\left(\frac{\ln u}{1-u}\right).
    \]

    Comme \(\ln u\to-\infty\) et \(1-u\to1\), on obtient
    {: .fr-exo }

    由于 \(\ln u\to-\infty\) 且 \(1-u\to1\)，得
    {: .zh }

    \[
    f(x)\longrightarrow0.
    \]

    On peut donc prolonger \(f\) en \(-1\) en posant
    {: .fr-exo }

    于是可令
    {: .zh }

    \[
    \boxed{f(-1)=0.}
    \]

    Ainsi \(f\) admet des prolongements par continuité en \(0\) et en \(-1\).
    {: .fr-exo }

    因此 \(f\) 在 \(0\) 与 \(-1\) 处有连续延拓。
    {: .zh }

### Exercice 2 <span class="heading-zh">练习 2</span>

<p class="exo-type">Valeurs intermédiaires　介值</p>

<strong>1.</strong> Montrer que l'équation \((1-x)\cos x=\sin x\) admet au moins une solution dans \(]0,1[\). Montrer que cette solution est unique.
{: .fr-exo }

证明方程 \((1-x)\cos x=\sin x\) 在 \(]0,1[\) 中至少有一个解。证明该解唯一。
{: .zh }

!!! sol ""

    <strong>Solution.</strong> Posons
    {: .fr-exo }

    <strong>解.</strong> 令
    {: .zh }

    \[
    h:x\mapsto(1-x)\cos x-\sin x.
    \]

    La fonction \(h\) est continue sur \([0,1]\), et
    {: .fr-exo }

    函数 \(h\) 在 \([0,1]\) 上连续，且
    {: .zh }

    \[
    h(0)=1>0,\qquad h(1)=-\sin1<0.
    \]

    D'après le théorème des valeurs intermédiaires, il existe \(c\in ]0,1[\) tel que \(h(c)=0\).
    {: .fr-exo }

    由介值定理，存在 \(c\in ]0,1[\) 使 \(h(c)=0\)。
    {: .zh }

    De plus, \(h\) est dérivable et \(\forall x\in[0,1]\),
    {: .fr-exo }

    此外，\(h\) 可导，且 \(\forall x\in[0,1]\)，
    {: .zh }

    \[
    h'(x)=-\cos x-(1-x)\sin x-\cos x=-2\cos x-(1-x)\sin x.
    \]

    Sur \(]0,1[\), on a \(\cos x>0\), \(\sin x>0\) et \(1-x>0\), donc \(h'(x)<0\). La fonction \(h\) est strictement décroissante sur \([0,1]\) et s'y annule donc une seule fois.
    {: .fr-exo }

    在 \(]0,1[\) 上，\(\cos x>0\)、\(\sin x>0\) 且 \(1-x>0\)，故 \(h'(x)<0\)。函数 \(h\) 在 \([0,1]\) 上严格递减，因而在其中只取零值一次。
    {: .zh }

    \[
    \boxed{\text{L'équation admet une unique solution dans }]0,1[.}
    \]

<strong>2.</strong> Donner un algorithme de dichotomie permettant de déterminer une approximation numérique de cette solution. Combien faut-il d'itérations pour que cette approximation soit précise à \(10^{-6}\) près.
{: .fr-exo }

给出一个二分法算法，用以确定该解的数值近似。要使这一近似精确到 \(10^{-6}\)，需要多少次迭代？
{: .zh }

!!! sol ""

    <strong>Solution.</strong> On pose \(a_0=0\), \(b_0=1\). À chaque étape, on calcule
    {: .fr-exo }

    <strong>解.</strong> 令 \(a_0=0\)，\(b_0=1\)。每一步计算
    {: .zh }

    \[
    m_n=\frac{a_n+b_n}{2}.
    \]

    Si \(h(m_n)>0\), on pose \(a_{n+1}=m_n\) et \(b_{n+1}=b_n\) ; sinon, on pose \(a_{n+1}=a_n\) et \(b_{n+1}=m_n\).
    {: .fr-exo }

    若 \(h(m_n)>0\)，令 \(a_{n+1}=m_n\) 且 \(b_{n+1}=b_n\)；否则令 \(a_{n+1}=a_n\) 且 \(b_{n+1}=m_n\)。
    {: .zh }

    La solution est encadrée par \(a_n\) et \(b_n\), et l'erreur est majorée par
    {: .fr-exo }

    解被 \(a_n\) 与 \(b_n\) 夹在中间，误差不超过
    {: .zh }

    \[
    b_n-a_n=\frac{1}{2^n}.
    \]

    Pour avoir une précision de \(10^{-6}\), il suffit que
    {: .fr-exo }

    要精确到 \(10^{-6}\)，只需
    {: .zh }

    \[
    \frac{1}{2^n}\leqslant10^{-6},
    \]

    c'est-à-dire
    {: .fr-exo }

    即
    {: .zh }

    \[
    2^n\geqslant10^6.
    \]

    Or
    {: .fr-exo }

    而
    {: .zh }

    \[
    n\geqslant\frac{\ln(10^6)}{\ln2}\approx19,93.
    \]

    Il faut donc
    {: .fr-exo }

    因此需要
    {: .zh }

    \[
    \boxed{\text{20 itérations.}}
    \]

<strong>3.</strong> Soit \(P\) un polynôme non nul. Montrer que l'équation \(|P(x)|=e^x\) admet au moins une solution dans \(\mathbb{R}\).
{: .fr-exo }

设 \(P\) 为非零多项式。证明方程 \(|P(x)|=e^x\) 在 \(\mathbb{R}\) 中至少有一个解。
{: .zh }

!!! sol ""

    <strong>Solution.</strong> Posons
    {: .fr-exo }

    <strong>解.</strong> 令
    {: .zh }

    \[
    \varphi(x)=|P(x)|-e^x.
    \]

    La fonction \(\varphi\) est continue sur \(\mathbb{R}\).
    {: .fr-exo }

    函数 \(\varphi\) 在 \(\mathbb{R}\) 上连续。
    {: .zh }

    Quand \(x\to-\infty\), \(e^x\to0\). Si \(P\) est constant non nul, \(|P(x)|\) est constant strictement positif ; sinon \(|P(x)|\to+\infty\). Dans les deux cas,
    {: .fr-exo }

    当 \(x\to-\infty\) 时，\(e^x\to0\)。若 \(P\) 为非零常数，则 \(|P(x)|\) 是正常数；否则 \(|P(x)|\to+\infty\)。两种情形下都有
    {: .zh }

    \[
    \exists A<0,\quad\forall x\leqslant A,\quad\varphi(x)>0.
    \]

    Quand \(x\to+\infty\), la croissance exponentielle domine celle d'un polynôme par le théorème des croissances comparées, donc
    {: .fr-exo }

    当 \(x\to+\infty\) 时，由增长比较定理，指数增长支配多项式增长，故
    {: .zh }

    \[
    \varphi(x)\longrightarrow-\infty.
    \]

    Il existe donc \(B>A\) tel que \(\varphi(B)<0\). Par le théorème des valeurs intermédiaires, il existe \(c\in ]A,B[\) tel que \(\varphi(c)=0\), c'est-à-dire
    {: .fr-exo }

    因此存在 \(B>A\) 使 \(\varphi(B)<0\)。由介值定理，存在 \(c\in ]A,B[\) 使 \(\varphi(c)=0\)，即
    {: .zh }

    \[
    \boxed{|P(c)|=e^c.}
    \]

    L'équation admet donc au moins une solution réelle.
    {: .fr-exo }

    故该方程至少有一个实解。
    {: .zh }

### Exercice 3 <span class="heading-zh">练习 3</span>

<p class="exo-type">Continuité　连续性</p>

On veut étudier la continuité des fonctions suivantes :
{: .fr-exo }

我们研究下列函数的连续性：
{: .zh }

<strong>1.</strong> \(f:x\mapsto x-\lfloor x\rfloor-(x-\lfloor x\rfloor)^2\)
{: .fr-exo }

函数 \(f:x\mapsto x-\lfloor x\rfloor-(x-\lfloor x\rfloor)^2\)
{: .zh }

<strong>(a)</strong> Montrer que \(f\) est une fonction périodique. Déterminer sa période.
{: .fr-exo }

<strong>(a)</strong> 证明 \(f\) 是周期函数，并确定其周期。
{: .zh }

!!! sol ""

    <strong>Solution.</strong> On note pour \(x\in\mathbb{R}\), \(\{x\}=x-\lfloor x\rfloor\). Alors
    {: .fr-exo }

    <strong>解.</strong> 对 \(x\in\mathbb{R}\)，记 \(\{x\}=x-\lfloor x\rfloor\)。则
    {: .zh }

    \[
    f(x)=\{x\}-\{x\}^2.
    \]

    Comme \(\{x+1\}=\{x\}\), on a
    {: .fr-exo }

    由于 \(\{x+1\}=\{x\}\)，有
    {: .zh }

    \[
    f(x+1)=f(x).
    \]

    La fonction \(f\) est donc 1-périodique. La période est 1.
    {: .fr-exo }

    因此函数 \(f\) 是 1-周期的，周期为 1。
    {: .zh }

    \[
    \boxed{f\ \text{est 1-périodique.}}
    \]

<strong>(b)</strong> Étudier \(f\) sur \([0,1[\) et montrer qu'elle est paire et continue. La tracer sur \([-1,1]\).
{: .fr-exo }

<strong>(b)</strong> 研究 \(f\) 在 \([0,1[\) 上的性质，证明它是偶函数且连续。作出其在 \([-1,1]\) 上的图像。
{: .zh }

!!! sol ""

    <strong>Solution.</strong> Sur \([0,1[\), on a \(\lfloor x\rfloor=0\) et
    {: .fr-exo }

    <strong>解.</strong> 在 \([0,1[\) 上，\(\lfloor x\rfloor=0\)，且
    {: .zh }

    \[
    f(x)=x-x^2.
    \]

    La fonction \(x\mapsto x-x^2\) est croissante sur \([0,1/2]\) et décroissante sur \([1/2,1[\). Elle vérifie
    {: .fr-exo }

    函数 \(x\mapsto x-x^2\) 在 \([0,1/2]\) 上递增，在 \([1/2,1[\) 上递减。它满足
    {: .zh }

    \[
    f(0)=0,\qquad f\left(\frac{1}{2}\right)=\frac{1}{4},\qquad\lim_{x\to1^-}f(x)=0.
    \]

    Montrons que \(f\) est paire. Pour \(x\in]0,1[\), on a
    {: .fr-exo }

    下面证明 \(f\) 是偶函数。对 \(x\in]0,1[\)，有
    {: .zh }

    \[
    f(-x)=\{-x\}-\{-x\}^2=(1-x)-(1-x)^2=x-x^2=f(x).
    \]

    Le résultat s'étend par périodicité et aux entiers où \(\forall k\in\mathbb{Z}\), \(f(k)=0\). Donc \(f\) est paire.
    {: .fr-exo }

    由周期性以及整数点处 \(\forall k\in\mathbb{Z}, f(k)=0\)，结论可推广到整个 \(\mathbb{R}\)。故 \(f\) 是偶函数。
    {: .zh }

    Enfin, \(f\) est continue sur chaque intervalle \([k,k+1[\). Aux entiers \(k\), on a
    {: .fr-exo }

    最后，\(f\) 在每个区间 \([k,k+1[\) 上连续。在整数 \(k\) 处，有
    {: .zh }

    \[
    \lim_{x\to k^-}f(x)=0=f(k),\qquad\lim_{x\to k^+}f(x)=0=f(k).
    \]

    Donc \(f\) est continue sur \(\mathbb{R}\).
    {: .fr-exo }

    因此 \(f\) 在 \(\mathbb{R}\) 上连续。
    {: .zh }

    <span class="lecture-figure"><img class="fig-light" src="../../../../../../assets/images/lectures/analyse-reelle/td10-continuite/fig-01.svg" alt="讲义插图 1"><img class="fig-dark" src="../../../../../../assets/images/lectures/analyse-reelle/td10-continuite/fig-01-dark.svg" alt="讲义插图 1"></span>

<strong>2.</strong> \(g:x\mapsto(-1)^{\lfloor x\rfloor}\left(x-\lfloor x\rfloor-\dfrac12\right)\)
{: .fr-exo }

函数 \(g:x\mapsto(-1)^{\lfloor x\rfloor}\left(x-\lfloor x\rfloor-\dfrac12\right)\)
{: .zh }

<strong>(a)</strong> Montrer que \(g\) est une fonction périodique. Déterminer sa période.
{: .fr-exo }

<strong>(a)</strong> 证明 \(g\) 是周期函数，并确定其周期。
{: .zh }

!!! sol ""

    <strong>Solution.</strong> On a, si \(x\in\mathbb{R}\),
    {: .fr-exo }

    <strong>解.</strong> 若 \(x\in\mathbb{R}\)，有
    {: .zh }

    \[
    \lfloor x+2\rfloor=\lfloor x\rfloor+2,\qquad(-1)^{\lfloor x+2\rfloor}=(-1)^{\lfloor x\rfloor},
    \]

    et
    {: .fr-exo }

    且
    {: .zh }

    \[
    x+2-\lfloor x+2\rfloor=x-\lfloor x\rfloor.
    \]

    Donc
    {: .fr-exo }

    因此
    {: .zh }

    \[
    g(x+2)=g(x).
    \]

    La fonction \(g\) est 2-périodique. On vérifie que 1 n'est pas une période : par exemple \(g(0)=-1/2\) et \(g(1)=1/2\).
    {: .fr-exo }

    函数 \(g\) 是 2-周期的。可验证 1 不是周期：例如 \(g(0)=-1/2\) 而 \(g(1)=1/2\)。
    {: .zh }

    \[
    \boxed{g\ \text{est 2-périodique.}}
    \]

<strong>(b)</strong> Étudier \(g\) sur \([0,1[\) puis sur \([1,2[\) et montrer qu'elle est continue. Montrer que \(g\) est paire puis la tracer sur \([-2,2]\).
{: .fr-exo }

<strong>(b)</strong> 研究 \(g\) 在 \([0,1[\) 上以及在 \([1,2[\) 上的表达式，证明它连续。证明 \(g\) 是偶函数，并作出其在 \([-2,2]\) 上的图像。
{: .zh }

!!! sol ""

    <strong>Solution.</strong> Sur \([0,1[\), on a \(\lfloor x\rfloor=0\), donc
    {: .fr-exo }

    <strong>解.</strong> 在 \([0,1[\) 上，\(\lfloor x\rfloor=0\)，故
    {: .zh }

    \[
    g(x)=x-\frac12.
    \]

    Sur \([1,2[\), on a \(\lfloor x\rfloor=1\), donc
    {: .fr-exo }

    在 \([1,2[\) 上，\(\lfloor x\rfloor=1\)，故
    {: .zh }

    \[
    g(x)=-\left(x-1-\frac12\right)=\frac32-x.
    \]

    En \(x=1\), on a \(g(1)=1/2\), valeur que donnent aussi les limites à gauche et à droite des deux formules. En \(x=2\), on a \(\lim_{x\to2^-}g(x)=-1/2=g(0)\), ce qui est encore la limite à gauche et à droite. Par périodicité, \(g\) est continue sur \(\mathbb{R}\).
    {: .fr-exo }

    在 \(x=1\) 处，\(g(1)=1/2\)，而两个公式的左极限与右极限也都给出此值。在 \(x=2\) 处，\(\lim_{x\to2^-}g(x)=-1/2=g(0)\)，这同样是左极限与右极限。由周期性，\(g\) 在 \(\mathbb{R}\) 上连续。
    {: .zh }

    Montrons que \(g\) est paire. Pour \(x\in]0,1[\), on a
    {: .fr-exo }

    下面证明 \(g\) 是偶函数。对 \(x\in]0,1[\)，有
    {: .zh }

    \[
    g(-x)=-\left(1-x-\frac12\right)=x-\frac12=g(x).
    \]

    Pour \(x\in]1,2[\), on a
    {: .fr-exo }

    对 \(x\in]1,2[\)，有
    {: .zh }

    \[
    g(-x)=(-x+2)-\frac12=\frac32-x=g(x).
    \]

    Par continuité et périodicité, \(g\) est paire sur \(\mathbb{R}\).
    {: .fr-exo }

    由连续性与周期性，\(g\) 在 \(\mathbb{R}\) 上是偶函数。
    {: .zh }

    <span class="lecture-figure"><img class="fig-light" src="../../../../../../assets/images/lectures/analyse-reelle/td10-continuite/fig-02.svg" alt="讲义插图 2"><img class="fig-dark" src="../../../../../../assets/images/lectures/analyse-reelle/td10-continuite/fig-02-dark.svg" alt="讲义插图 2"></span>

### Exercice 4 <span class="heading-zh">练习 4</span>

<p class="exo-type">Continuité　连续性</p>

On veut étudier la continuité de la fonction \(f:x\mapsto\begin{cases}x & \text{si } x\in\mathbb{Q}\\ 0 & \text{si } x\in\mathbb{R}\setminus\mathbb{Q}\end{cases}\)
{: .fr-exo }

我们研究函数 \(f:x\mapsto\begin{cases}x & \text{若 } x\in\mathbb{Q}\\ 0 & \text{若 } x\in\mathbb{R}\setminus\mathbb{Q}\end{cases}\) 的连续性。
{: .zh }

<strong>1.</strong> Montrer que \(f\) est continue en \(0\).
{: .fr-exo }

证明 \(f\) 在 \(0\) 处连续。
{: .zh }

!!! sol ""

    <strong>Solution.</strong> Pour tout \(x\in\mathbb{R}\),
    {: .fr-exo }

    <strong>解.</strong> 对任意 \(x\in\mathbb{R}\)，
    {: .zh }

    \[
    |f(x)-f(0)|=|f(x)|\leqslant|x|,
    \]

    car si \(x\in\mathbb{Q}\), \(|f(x)|=|x|\), et si \(x\notin\mathbb{Q}\), \(f(x)=0\). Donc, pour tout \(\varepsilon>0\), en choisissant \(\delta=\varepsilon\), on a
    {: .fr-exo }

    因为若 \(x\in\mathbb{Q}\)，\(|f(x)|=|x|\)；若 \(x\notin\mathbb{Q}\)，\(f(x)=0\)。因此对任意 \(\varepsilon>0\)，取 \(\delta=\varepsilon\)，有
    {: .zh }

    \[
    |x|<\delta\implies|f(x)-f(0)|<\varepsilon.
    \]

    Ainsi,
    {: .fr-exo }

    于是，
    {: .zh }

    \[
    \boxed{f\ \text{est continue en }0.}
    \]

<strong>2.</strong> Soit \(x\neq0\). Justifier l'existence de deux suites, \((r_n)\) de \(\mathbb{Q}\), et \((u_n)\) de \(\mathbb{R}\setminus\mathbb{Q}\) qui convergent vers \(x\). En déduire que \(f\) n'est pas continue en \(x\).
{: .fr-exo }

设 \(x\neq0\)。说明存在 \(\mathbb{Q}\) 中的数列 \((r_n)\) 与 \(\mathbb{R}\setminus\mathbb{Q}\) 中的数列 \((u_n)\) 都收敛于 \(x\)。由此推出 \(f\) 在 \(x\) 处不连续。
{: .zh }

!!! sol ""

    <strong>Solution.</strong> Par densité de \(\mathbb{Q}\) et de \(\mathbb{R}\setminus\mathbb{Q}\) dans \(\mathbb{R}\), il existe une suite \((r_n)\) de rationnels et une suite \((u_n)\) d'irrationnels telles que
    {: .fr-exo }

    <strong>解.</strong> 由 \(\mathbb{Q}\) 与 \(\mathbb{R}\setminus\mathbb{Q}\) 在 \(\mathbb{R}\) 中的稠密性，存在有理数列 \((r_n)\) 与无理数列 \((u_n)\) 使
    {: .zh }

    \[
    r_n\longrightarrow x,\qquad u_n\longrightarrow x.
    \]

    Alors
    {: .fr-exo }

    则
    {: .zh }

    \[
    f(r_n)=r_n\longrightarrow x,\qquad f(u_n)=0\longrightarrow0.
    \]

    Comme \(x\neq0\), les deux limites sont différentes. La fonction \(f\) n'admet donc pas de limite en \(x\), et n'est pas continue en \(x\).
    {: .fr-exo }

    由于 \(x\neq0\)，两个极限不同。故函数 \(f\) 在 \(x\) 处没有极限，因而在 \(x\) 处不连续。
    {: .zh }

    \[
    \boxed{f\ \text{n'est continue qu'en }0.}
    \]

### Exercice 5 <span class="heading-zh">练习 5</span>

<p class="exo-type">Convergence　收敛</p>

Soit \(f:\mathbb{R}_+\to\mathbb{R}\) continue admettant une limite finie en \(+\infty\). Montrer que \(f\) est bornée et qu'elle atteint au moins l'une de ses bornes.
{: .fr-exo }

设 \(f:\mathbb{R}_+\to\mathbb{R}\) 连续，且在 \(+\infty\) 处有有限极限。证明 \(f\) 有界，并且它至少达到其一个界。
{: .zh }

!!! sol ""

    <strong>Solution.</strong> Notons
    {: .fr-exo }

    <strong>解.</strong> 记
    {: .zh }

    \[
    L=\lim_{x\to+\infty}f(x).
    \]

    Comme \(f\) admet une limite finie en \(+\infty\), il existe \(A>0\) tel que
    {: .fr-exo }

    由于 \(f\) 在 \(+\infty\) 处有有限极限，存在 \(A>0\) 使
    {: .zh }

    \[
    |f(x)-L|\leqslant1\qquad\text{pour tout }x\geqslant A.
    \]

    Sur le segment \([0,A]\), la fonction \(f\) est continue, donc bornée. La fonction \(f\) est donc bornée sur \(\mathbb{R}_+\).
    {: .fr-exo }

    在闭区间段 \([0,A]\) 上，函数 \(f\) 连续，故有界。因此 \(f\) 在 \(\mathbb{R}_+\) 上有界。
    {: .zh }

    Posons
    {: .fr-exo }

    令
    {: .zh }

    \[
    M=\sup_{x\geqslant0}f(x),\qquad m=\inf_{x\geqslant0}f(x).
    \]

    Alors \(m\) et \(M\) sont finis et, pour tout \(x\geqslant0\),
    {: .fr-exo }

    则 \(m\) 与 \(M\) 有限，且对任意 \(x\geqslant0\)，
    {: .zh }

    \[
    m\leqslant f(x)\leqslant M.
    \]

    Si \(f\) est constante, alors \(f\) atteint ses deux bornes en \(0\).
    {: .fr-exo }

    若 \(f\) 为常数，则 \(f\) 在 \(0\) 处同时达到它的两个界。
    {: .zh }

    Si \(f\) n'est pas constante alors il existe \(x_0\in\mathbb{R}_+\) tel que \(f(x_0)\neq L\).
    {: .fr-exo }

    若 \(f\) 不是常数，则存在 \(x_0\in\mathbb{R}_+\) 使 \(f(x_0)\neq L\)。
    {: .zh }

    Si \(f(x_0)<L\), l'autre cas étant analogue, alors il existe \(B>x_0\) tel que pour tout \(x>B\), \(f(x)>f(x_0)\).
    {: .fr-exo }

    若 \(f(x_0)<L\)（另一种情形类似），则存在 \(B>x_0\) 使对任意 \(x>B\) 有 \(f(x)>f(x_0)\)。
    {: .zh }

    D'après le théorème des bornes atteintes, \(f\) atteint son minimum sur \([0,B]\). Soit \(c\in[0,B]\) tel que \(f\) atteigne son minimum sur \([0,B]\) en \(c\). On a alors en particulier \(f(x_0)\geqslant f(c)\). Donc \(\forall x>B\), \(f(x)>f(x_0)\geqslant f(c)\). D'où \(f\) atteint son minimum sur \(\mathbb{R}_+\) en \(c\).
    {: .fr-exo }

    由最值定理，\(f\) 在 \([0,B]\) 上达到其最小值。设 \(c\in[0,B]\) 使 \(f\) 在 \(c\) 处取得在 \([0,B]\) 上的最小值。则特别地有 \(f(x_0)\geqslant f(c)\)。因此 \(\forall x>B\)，\(f(x)>f(x_0)\geqslant f(c)\)。从而 \(f\) 在 \(c\) 处取得其在 \(\mathbb{R}_+\) 上的最小值。
    {: .zh }

    \[
    \boxed{f\ \text{est bornée et atteint au moins l'une de ses bornes.}}
    \]

### Exercice 6 <span class="heading-zh">练习 6</span>

<p class="exo-type">Équation fonctionnelle de Cauchy　柯西函数方程</p>

<strong>1.</strong> On considère la fonction \(f:\mathbb{R}\to\mathbb{R}\) vérifiant l'équation fonctionnelle de Cauchy :
{: .fr-exo }

考虑满足柯西函数方程的函数 \(f:\mathbb{R}\to\mathbb{R}\)：
{: .zh }

\[
\forall x,y\in\mathbb{R},\qquad f(x+y)=f(x)+f(y)
\]

<strong>(a)</strong> Calculer \(f(0)\). Montrer que \(f\) est impaire, c'est-à-dire \(\forall x\in\mathbb{R}\), \(f(-x)=-f(x)\).
{: .fr-exo }

<strong>(a)</strong> 计算 \(f(0)\)。证明 \(f\) 是奇函数，即 \(\forall x\in\mathbb{R}, f(-x)=-f(x)\)。
{: .zh }

!!! sol ""

    <strong>Solution.</strong> En prenant \(x=y=0\), on obtient
    {: .fr-exo }

    <strong>解.</strong> 取 \(x=y=0\)，得
    {: .zh }

    \[
    f(0)=f(0)+f(0),
    \]

    donc
    {: .fr-exo }

    故
    {: .zh }

    \[
    \boxed{f(0)=0.}
    \]

    Ensuite, pour tout \(x\in\mathbb{R}\),
    {: .fr-exo }

    其次，对任意 \(x\in\mathbb{R}\)，
    {: .zh }

    \[
    0=f(0)=f(x+(-x))=f(x)+f(-x),
    \]

    donc
    {: .fr-exo }

    故
    {: .zh }

    \[
    \boxed{f(-x)=-f(x).}
    \]

    La fonction \(f\) est impaire.
    {: .fr-exo }

    函数 \(f\) 是奇函数。
    {: .zh }

<strong>(b)</strong> Soient \(n\in\mathbb{N}\) et \(x\in\mathbb{R}\). Montrer que \(f(nx)=nf(x)\).
{: .fr-exo }

<strong>(b)</strong> 设 \(n\in\mathbb{N}\)，\(x\in\mathbb{R}\)。证明 \(f(nx)=nf(x)\)。
{: .zh }

!!! sol ""

    <strong>Solution.</strong> Pour \(n=0\), \(f(0)=0=0\cdot f(x)\). Pour \(n\geqslant1\), on montre par récurrence que \(f(nx)=nf(x)\) :
    {: .fr-exo }

    <strong>解.</strong> 当 \(n=0\) 时，\(f(0)=0=0\cdot f(x)\)。当 \(n\geqslant1\) 时，用数学归纳法证明 \(f(nx)=nf(x)\)：
    {: .zh }

    <strong>Initialisation :</strong> C'est vrai pour \(n=1\).
    {: .fr-exo }

    <strong>初始：</strong> \(n=1\) 时成立。
    {: .zh }

    <strong>Hérédité :</strong> Si \(f(nx)=nf(x)\), alors
    {: .fr-exo }

    <strong>归纳：</strong> 若 \(f(nx)=nf(x)\)，则
    {: .zh }

    \[
    f((n+1)x)=f(nx+x)=f(nx)+f(x)=nf(x)+f(x)=(n+1)f(x).
    \]

    Conclusion : Pour tout \(n\in\mathbb{N}\),
    {: .fr-exo }

    <strong>结论：</strong> 对一切 \(n\in\mathbb{N}\)，
    {: .zh }

    \[
    \boxed{f(nx)=nf(x).}
    \]

<strong>(c\)</strong> Soient \(r\in\mathbb{Q}\) et \(x\in\mathbb{R}\). Montrer que \(f(rx)=rf(x)\).
{: .fr-exo }

<strong>(c\)</strong> 设 \(r\in\mathbb{Q}\)，\(x\in\mathbb{R}\)。证明 \(f(rx)=rf(x)\)。
{: .zh }

!!! sol ""

    <strong>Solution.</strong> Écrivons \(r=p/q\) avec \(p\in\mathbb{Z}\) et \(q\in\mathbb{N}^*\). D'après la question précédente, on a
    {: .fr-exo }

    <strong>解.</strong> 写 \(r=p/q\)，其中 \(p\in\mathbb{Z}\)，\(q\in\mathbb{N}^*\)。由上一问，有
    {: .zh }

    \[
    qf\left(\frac{x}{q}\right)=f(x),
    \]

    donc
    {: .fr-exo }

    故
    {: .zh }

    \[
    f\left(\frac{x}{q}\right)=\frac1qf(x).
    \]

    Puis si \(p\geqslant0\),
    {: .fr-exo }

    又若 \(p\geqslant0\)，
    {: .zh }

    \[
    f\left(\frac{p}{q}x\right)=pf\left(\frac xq\right)=\frac pqf(x).
    \]

    Pour \(p<0\), on utilise l'imparité de \(f\). Ainsi,
    {: .fr-exo }

    当 \(p<0\) 时，利用 \(f\) 的奇性。于是，
    {: .zh }

    \[
    \boxed{\forall r\in\mathbb{Q},\quad f(rx)=rf(x).}
    \]

<strong>(d)</strong> Montrer que si \(f\) est une fonction continue alors \(\exists a\in\mathbb{R}\) tel que \(\forall x\in\mathbb{R}\), \(f(x)=ax\).
{: .fr-exo }

<strong>(d)</strong> 证明：若 \(f\) 连续，则 \(\exists a\in\mathbb{R}\) 使 \(\forall x\in\mathbb{R}, f(x)=ax\)。
{: .zh }

!!! sol ""

    <strong>Solution.</strong> Posons \(a=f(1)\). Pour tout \(r\in\mathbb{Q}\), la question précédente donne
    {: .fr-exo }

    <strong>解.</strong> 令 \(a=f(1)\)。对任意 \(r\in\mathbb{Q}\)，上一问给出
    {: .zh }

    \[
    f(r)=rf(1)=ar.
    \]

    Soit \(x\in\mathbb{R}\). Par densité de \(\mathbb{Q}\) dans \(\mathbb{R}\), il existe une suite \((r_n)\) de rationnels telle que \(r_n\to x\). Par continuité de \(f\),
    {: .fr-exo }

    设 \(x\in\mathbb{R}\)。由 \(\mathbb{Q}\) 在 \(\mathbb{R}\) 中的稠密性，存在有理数列 \((r_n)\) 使 \(r_n\to x\)。由 \(f\) 的连续性，
    {: .zh }

    \[
    f(x)=\lim_{n\to+\infty}f(r_n)=\lim_{n\to+\infty}ar_n=ax.
    \]

    Donc
    {: .fr-exo }

    故
    {: .zh }

    \[
    \boxed{f(x)=ax.}
    \]

<strong>(e)</strong> Soit \(x_0\in\mathbb{R}\). Montrer que si \(f\) est continue en \(x_0\) alors \(f\) est continue en \(0\). En déduire que \(f\) est continue sur \(\mathbb{R}\).
{: .fr-exo }

<strong>(e)</strong> 设 \(x_0\in\mathbb{R}\)。证明：若 \(f\) 在 \(x_0\) 处连续，则 \(f\) 在 \(0\) 处连续。由此推出 \(f\) 在 \(\mathbb{R}\) 上连续。
{: .zh }

!!! sol ""

    <strong>Solution.</strong> On a, pour tout \(h\in\mathbb{R}\),
    {: .fr-exo }

    <strong>解.</strong> 对任意 \(h\in\mathbb{R}\)，有
    {: .zh }

    \[
    f(x_0+h)-f(x_0)=f(h).
    \]

    Si \(f\) est continue en \(x_0\), alors \(f(x_0+h)\to f(x_0)\) quand \(h\to0\), donc \(f(h)\to0=f(0)\). Ainsi \(f\) est continue en \(0\).
    {: .fr-exo }

    若 \(f\) 在 \(x_0\) 处连续，则当 \(h\to0\) 时 \(f(x_0+h)\to f(x_0)\)，故 \(f(h)\to0=f(0)\)。因此 \(f\) 在 \(0\) 处连续。
    {: .zh }

    Si \(f\) est continue en \(0\), alors pour tout \(x\in\mathbb{R}\),
    {: .fr-exo }

    若 \(f\) 在 \(0\) 处连续，则对任意 \(x\in\mathbb{R}\)，
    {: .zh }

    \[
    f(x+h)-f(x)=f(h)\longrightarrow0
    \]

    quand \(h\to0\). Donc \(f\) est continue en \(x\). Ainsi,
    {: .fr-exo }

    当 \(h\to0\) 时成立。故 \(f\) 在 \(x\) 处连续。因此，
    {: .zh }

    \[
    \boxed{f\ \text{continue en un point}\implies f\ \text{continue sur}\ \mathbb{R}.}
    \]

<strong>(f)</strong> Montrer que si \(f\) est majorée sur un intervalle \([a,b]\), \(a<b\), alors il existe un intervalle non vide centré en \(0\) sur lequel \(f\) est bornée. En déduire qu'alors \(f\) est continue en \(0\).
{: .fr-exo }

<strong>(f)</strong> 证明：若 \(f\) 在区间 \([a,b]\)（\(a<b\)）上有上界，则存在一个以 \(0\) 为中心的非空区间，使 \(f\) 在其上有界。由此推出此时 \(f\) 在 \(0\) 处连续。
{: .zh }

!!! sol ""

    <strong>Solution.</strong> Supposons \(f\) majorée sur \([a,b]\) par \(M\). Posons \(\delta=b-a>0\).
    {: .fr-exo }

    <strong>解.</strong> 设 \(f\) 在 \([a,b]\) 上以 \(M\) 为上界。令 \(\delta=b-a>0\)。
    {: .zh }

    Pour \(x\in[0,\delta]\), on a \(a+x\in[a,b]\), donc
    {: .fr-exo }

    对 \(x\in[0,\delta]\)，有 \(a+x\in[a,b]\)，故
    {: .zh }

    \[
    f(a+x)=f(a)+f(x)\leqslant M,
    \]

    d'où
    {: .fr-exo }

    由此
    {: .zh }

    \[
    f(x)\leqslant M-f(a).
    \]

    Pour \(x\in[-\delta,0]\), on a \(b+x\in[a,b]\), donc
    {: .fr-exo }

    对 \(x\in[-\delta,0]\)，有 \(b+x\in[a,b]\)，故
    {: .zh }

    \[
    f(b+x)=f(b)+f(x)\leqslant M,
    \]

    d'où
    {: .fr-exo }

    由此
    {: .zh }

    \[
    f(x)\leqslant M-f(b).
    \]

    De plus, en utilisant \(f(-x)=-f(x)\), on obtient des minorations : pour \(x\in[0,\delta]\),
    {: .fr-exo }

    此外，利用 \(f(-x)=-f(x)\) 可得下界估计：对 \(x\in[0,\delta]\)，
    {: .zh }

    \[
    f(x)\geqslant f(b)-M,
    \]

    et pour \(x\in[-\delta,0]\),
    {: .fr-exo }

    且对 \(x\in[-\delta,0]\)，
    {: .zh }

    \[
    f(x)\geqslant f(a)-M.
    \]

    Ainsi \(f\) est bornée sur \([-\delta,\delta]\). Il existe donc \(K>0\) tel que
    {: .fr-exo }

    因此 \(f\) 在 \([-\delta,\delta]\) 上有界。于是存在 \(K>0\) 使
    {: .zh }

    \[
    |f(x)|\leqslant K\quad\text{pour }|x|\leqslant\delta.
    \]

    Soit \(\varepsilon>0\). Choisissons \(n\in\mathbb{N}^*\) tel que \(K/n<\varepsilon\). Pour \(|x|<\delta/n\), on a \(nx\in[-\delta,\delta]\), donc
    {: .fr-exo }

    设 \(\varepsilon>0\)。取 \(n\in\mathbb{N}^*\) 使 \(K/n<\varepsilon\)。当 \(|x|<\delta/n\) 时，有 \(nx\in[-\delta,\delta]\)，故
    {: .zh }

    \[
    |f(nx)|\leqslant K.
    \]

    Or \(f(nx)=nf(x)\), donc
    {: .fr-exo }

    而 \(f(nx)=nf(x)\)，故
    {: .zh }

    \[
    |f(x)|=\frac{|f(nx)|}{n}\leqslant\frac Kn<\varepsilon.
    \]

    Ainsi \(f\) est continue en \(0\).
    {: .fr-exo }

    因此 \(f\) 在 \(0\) 处连续。
    {: .zh }

    \[
    \boxed{f\ \text{est continue en }0.}
    \]

<strong>(g)</strong> Montrer que si \(f\) est monotone sur \(\mathbb{R}\) alors \(\exists a\in\mathbb{R}\) tel que \(\forall x\in\mathbb{R}\), \(f(x)=ax\).
{: .fr-exo }

<strong>(g)</strong> 证明：若 \(f\) 在 \(\mathbb{R}\) 上单调，则 \(\exists a\in\mathbb{R}\) 使 \(\forall x\in\mathbb{R}, f(x)=ax\)。
{: .zh }

!!! sol ""

    <strong>Solution.</strong> Si \(f\) est monotone sur \(\mathbb{R}\), elle est bornée sur tout segment \([a,b]\). D'après la question précédente, \(f\) est continue en \(0\). D'après la question 1e, \(f\) est alors continue sur \(\mathbb{R}\). Enfin, d'après la question 1d, il existe \(a\in\mathbb{R}\) tel que
    {: .fr-exo }

    <strong>解.</strong> 若 \(f\) 在 \(\mathbb{R}\) 上单调，则它在任意闭区间段 \([a,b]\) 上有界。由上一问，\(f\) 在 \(0\) 处连续。再由第 1e 问，\(f\) 在 \(\mathbb{R}\) 上连续。最后由第 1d 问，存在 \(a\in\mathbb{R}\) 使
    {: .zh }

    \[
    \boxed{f(x)=ax\quad\text{pour tout }x\in\mathbb{R}.}
    \]

<strong>2.</strong> Montrer que les seules solutions continues sur \(\mathbb{R}_+^*\) de l'équation fonctionnelle \(\forall x,y>0\), \(f(xy)=f(x)+f(y)\) qui ne sont pas identiquement nulles sont les fonctions logarithmiques.
{: .fr-exo }

证明：函数方程 \(\forall x,y>0, f(xy)=f(x)+f(y)\) 在 \(\mathbb{R}_+^*\) 上连续且不恒为零的解只有对数函数。
{: .zh }

!!! sol ""

    <strong>Solution.</strong> On a
    {: .fr-exo }

    <strong>解.</strong> 有
    {: .zh }

    \[
    f(1)=f(1\cdot1)=f(1)+f(1),
    \]

    donc \(f(1)=0\).
    {: .fr-exo }

    故 \(f(1)=0\)。
    {: .zh }

    Considérons la fonction \(h:t\mapsto f(e^t)\) définie sur \(\mathbb{R}\). Alors \(h\) est continue sur \(\mathbb{R}\), et pour tous \(s,t\in\mathbb{R}\),
    {: .fr-exo }

    考虑定义在 \(\mathbb{R}\) 上的函数 \(h:t\mapsto f(e^t)\)。则 \(h\) 在 \(\mathbb{R}\) 上连续，且对任意 \(s,t\in\mathbb{R}\)，
    {: .zh }

    \[
    h(s+t)=f(e^{s+t})=f(e^se^t)=f(e^s)+f(e^t)=h(s)+h(t).
    \]

    La fonction \(h\) vérifie donc l'équation de Cauchy et est continue. D'après la question 1d, il existe \(a\in\mathbb{R}\) tel que \(h(t)=at\). Ainsi, pour \(x>0\),
    {: .fr-exo }

    因此函数 \(h\) 满足柯西方程且连续。由第 1d 问，存在 \(a\in\mathbb{R}\) 使 \(h(t)=at\)。于是对 \(x>0\)，
    {: .zh }

    \[
    f(x)=h(\ln x)=a\ln x.
    \]

    Si \(f\) n'est pas identiquement nulle, alors \(a\neq0\). Donc
    {: .fr-exo }

    若 \(f\) 不恒为零，则 \(a\neq0\)。故
    {: .zh }

    \[
    \boxed{f(x)=a\ln x,\qquad a\in\mathbb{R}^*.}
    \]

<strong>3.</strong> On considère l'équation fonctionnelle de Jensen \(\forall x,y\in\mathbb{R}\), \(f\left(\dfrac{x+y}{2}\right)=\dfrac{f(x)+f(y)}{2}\).<br> Montrer que \(g:x\mapsto f(x)-f(0)\) vérifie l'équation fonctionnelle de Cauchy. En déduire les solutions continues de l'équation fonctionnelle de Jensen.
{: .fr-exo }

考虑 Jensen 函数方程 \(\forall x,y\in\mathbb{R}, f\left(\dfrac{x+y}{2}\right)=\dfrac{f(x)+f(y)}{2}\)。<br> 证明 \(g:x\mapsto f(x)-f(0)\) 满足柯西函数方程。由此求出 Jensen 函数方程的连续解。
{: .zh }

!!! sol ""

    <strong>Solution.</strong> Posons \(g(x)=f(x)-f(0)\). Alors \(g(0)=0\) et \(g\) vérifie encore l'équation de Jensen :
    {: .fr-exo }

    <strong>解.</strong> 令 \(g(x)=f(x)-f(0)\)。则 \(g(0)=0\)，且 \(g\) 仍满足 Jensen 方程：
    {: .zh }

    \[
    g\left(\frac{x+y}{2}\right)=\frac{g(x)+g(y)}{2}.
    \]

    En prenant \(y=0\), on obtient
    {: .fr-exo }

    取 \(y=0\)，得
    {: .zh }

    \[
    g\left(\frac x2\right)=\frac{g(x)}{2},
    \]

    donc \(g(x)=2g(x/2)\).
    {: .fr-exo }

    故 \(g(x)=2g(x/2)\)。
    {: .zh }

    Soit \(u,v\in\mathbb{R}\), en appliquant Jensen à \(g\) en \(x=2u\) et \(y=2v\),
    {: .fr-exo }

    设 \(u,v\in\mathbb{R}\)，对 \(g\) 在 \(x=2u\)、\(y=2v\) 处应用 Jensen 方程，
    {: .zh }

    \[
    g(u+v)=\frac{g(2u)+g(2v)}{2}.
    \]

    Or \(g(2u)=2g(u)\) et \(g(2v)=2g(v)\), donc
    {: .fr-exo }

    而 \(g(2u)=2g(u)\)，\(g(2v)=2g(v)\)，故
    {: .zh }

    \[
    g(u+v)=g(u)+g(v).
    \]

    La fonction \(g\) vérifie donc l'équation de Cauchy.
    {: .fr-exo }

    因此函数 \(g\) 满足柯西方程。
    {: .zh }

    Si \(f\) est continue, alors \(g\) est continue. D'après la question 1d, il existe \(a\in\mathbb{R}\) tel que \(g(x)=ax\). Finalement,
    {: .fr-exo }

    若 \(f\) 连续，则 \(g\) 连续。由第 1d 问，存在 \(a\in\mathbb{R}\) 使 \(g(x)=ax\)。最终，
    {: .zh }

    \[
    \boxed{f(x)=ax+b,\qquad a,b\in\mathbb{R}.}
    \]

!!! warning "Vocabulaire clé&nbsp;&nbsp;重点词汇<br><span class='zh-title'>第一部分（Exercices à préparer）核心术语</span>"

    - <strong>prolongement par continuité</strong>：连续延拓
    - <strong>en posant \(f(0)=e^{-1}\)</strong>：令 \(f(0)=e^{-1}\)
    - <strong>théorème des valeurs intermédiaires</strong>：介值定理
    - <strong>dichotomie</strong>：二分法
    - <strong>itération</strong>：迭代
    - <strong>s'annuler</strong>：取零值
    - <strong>racine / solution</strong>：根 / 解
    - <strong>théorème des croissances comparées</strong>：增长比较定理
    - <strong>fonction périodique / période</strong>：周期函数 / 周期
    - <strong>partie entière \(\lfloor x\rfloor\)</strong>：取整（向下取整）
    - <strong>fonction paire / impaire</strong>：偶函数 / 奇函数
    - <strong>densité de \(\mathbb{Q}\) dans \(\mathbb{R}\)</strong>：\(\mathbb{Q}\) 在 \(\mathbb{R}\) 中的稠密性
    - <strong>théorème des bornes atteintes</strong>：最值定理（界可达定理）
    - <strong>équation fonctionnelle de Cauchy</strong>：柯西函数方程
    - <strong>par récurrence (initialisation, hérédité)</strong>：数学归纳法（初始、归纳）
    - <strong>être majorée / minorée</strong>：有上界 / 有下界

## Exercices supplémentaires <span class="heading-zh">补充练习</span>

### Exercice 7 <span class="heading-zh">练习 7</span>

<p class="exo-type">Intervalles croissants　递增区间</p>

Soit \(f:\mathbb{R}_+^*\to\mathbb{R}\) une fonction continue vérifiant
{: .fr-exo }

设 \(f:\mathbb{R}_+^*\to\mathbb{R}\) 是连续函数，且满足
{: .zh }

\[
\forall x>0,\quad\forall n\in\mathbb{N}^*,\quad f(x)\leqslant f(nx).
\]

Montrer que \(f\) a une limite (finie ou infinie) en \(+\infty\).
{: .fr-exo }

证明 \(f\) 在 \(+\infty\) 处有极限（有限或无穷）。
{: .zh }

!!! sol ""

    <strong>Solution.</strong> Posons
    {: .fr-exo }

    <strong>解.</strong> 令
    {: .zh }

    \[
    L=\sup_{x>0}f(x)\in\mathbb{R}\cup\{+\infty\}.
    \]

    On veut montrer que
    {: .fr-exo }

    要证明
    {: .zh }

    \[
    f(t)\longrightarrow L\qquad\text{quand }t\to+\infty.
    \]

    Comme \(L\) est la borne supérieure de \(f\), on a déjà
    {: .fr-exo }

    由于 \(L\) 是 \(f\) 的上确界，已有
    {: .zh }

    \[
    f(t)\leqslant L\qquad\text{pour tout }t>0.
    \]

    Il reste à montrer que, pour tout \(A<L\), on a \(f(t)>A\) pour \(t\) assez grand.
    {: .fr-exo }

    只需再证：对任意 \(A<L\)，当 \(t\) 充分大时 \(f(t)>A\)。
    {: .zh }

    Soit donc \(A<L\). Par définition de la borne supérieure, il existe \(x_0>0\) tel que
    {: .fr-exo }

    设 \(A<L\)。由上确界的定义，存在 \(x_0>0\) 使
    {: .zh }

    \[
    f(x_0)>A.
    \]

    Par continuité de \(f\) en \(x_0\), il existe \(\delta>0\), que l'on peut choisir tel que \(0<\delta<x_0\), pour lequel
    {: .fr-exo }

    由 \(f\) 在 \(x_0\) 处的连续性，存在 \(\delta>0\)（可选 \(0<\delta<x_0\)）使
    {: .zh }

    \[
    f(y)>A\qquad\text{pour tout }y\in]x_0-\delta,x_0+\delta[.
    \]

    Soit \(t>0\) grand. On cherche un entier \(n\geqslant1\) tel que
    {: .fr-exo }

    设 \(t>0\) 很大。寻找整数 \(n\geqslant1\) 使
    {: .zh }

    \[
    \frac tn\in]x_0-\delta,x_0+\delta[.
    \]

    Cette condition équivaut à
    {: .fr-exo }

    此条件等价于
    {: .zh }

    \[
    n\in\left]\frac{t}{x_0+\delta},\frac{t}{x_0-\delta}\right[.
    \]

    La longueur de cet intervalle vaut
    {: .fr-exo }

    该区间的长度为
    {: .zh }

    \[
    \frac{t}{x_0-\delta}-\frac{t}{x_0+\delta}=t\frac{2\delta}{x_0^2-\delta^2}\longrightarrow+\infty\qquad\text{quand }t\to+\infty.
    \]

    Pour \(t\) assez grand, cet intervalle contient donc un entier \(n\geqslant1\). Pour un tel \(n\), en posant \(y=t/n\), on a \(y\in]x_0-\delta,x_0+\delta[\), donc \(f(y)>A\). Or, d'après l'hypothèse,
    {: .fr-exo }

    当 \(t\) 充分大时，该区间包含一个整数 \(n\geqslant1\)。对这样的 \(n\)，令 \(y=t/n\)，则 \(y\in]x_0-\delta,x_0+\delta[\)，故 \(f(y)>A\)。又由假设，
    {: .zh }

    \[
    f(y)\leqslant f(ny)=f(t).
    \]

    Ainsi, soit \(T=\frac{x_0^2-\delta^2}{2\delta}\). Pour tout \(t>T\),
    {: .fr-exo }

    于是取 \(T=\frac{x_0^2-\delta^2}{2\delta}\)。对任意 \(t>T\)，
    {: .zh }

    \[
    f(t)\geqslant f(y)>A.
    \]

    On a donc montré que, pour tout \(A<L\), il existe \(T>0\) tel que
    {: .fr-exo }

    这就证明了：对任意 \(A<L\)，存在 \(T>0\) 使
    {: .zh }

    \[
    t\geqslant T\implies f(t)>A.
    \]

    Autrement dit,
    {: .fr-exo }

    换言之，
    {: .zh }

    \[
    \boxed{\lim_{t\to+\infty}f(t)=L.}
    \]

    La limite est finie si \(L<+\infty\), et vaut \(+\infty\) si \(L=+\infty\).
    {: .fr-exo }

    当 \(L<+\infty\) 时极限有限；当 \(L=+\infty\) 时极限为 \(+\infty\)。
    {: .zh }

### Exercice 8 <span class="heading-zh">练习 8</span>

<p class="exo-type">Limites monotones　单调极限</p>

Soit \(f:[0,1]\to\mathbb{R}\) une fonction telle que \(f(0)<0\) et \(f(1)>0\), et telle qu'il existe une fonction \(g:[0,1]\to\mathbb{R}\) continue pour laquelle \(f+g\) est décroissante.<br> Montrer que l'équation \(f(x)=0\) admet une solution dans l'intervalle \(]0,1[\).
{: .fr-exo }

设 \(f:[0,1]\to\mathbb{R}\) 满足 \(f(0)<0\)、\(f(1)>0\)，且存在连续函数 \(g:[0,1]\to\mathbb{R}\) 使 \(f+g\) 递减。<br> 证明方程 \(f(x)=0\) 在区间 \(]0,1[\) 中有解。
{: .zh }

!!! sol ""

    <strong>Solution.</strong> Posons
    {: .fr-exo }

    <strong>解.</strong> 令
    {: .zh }

    \[
    h=f+g.
    \]

    La fonction \(h\) est décroissante et \(g\) est continue.
    {: .fr-exo }

    函数 \(h\) 递减，\(g\) 连续。
    {: .zh }

    Soit
    {: .fr-exo }

    令
    {: .zh }

    \[
    A=\{x\in[0,1]\mid f(x)<0\}.
    \]

    L'ensemble \(A\) est non vide, car \(f(0)<0\), et il est majoré par 1. Il admet donc une borne supérieure
    {: .fr-exo }

    集合 \(A\) 非空（因 \(f(0)<0\)），且以 1 为上界，故有上确界
    {: .zh }

    \[
    c=\sup A.
    \]

    On vérifie que \(c\in]0,1[\).
    {: .fr-exo }

    下面验证 \(c\in]0,1[\)。
    {: .zh }

    La continuité de \(g\) en \(0\) donne que pour \(x>0\) assez petit, \(|g(x)-g(0)|<\frac{|f(0)|}{2}\). La décroissance de \(h\) donne \(h(x)\leqslant h(0)\). Donc
    {: .fr-exo }

    由 \(g\) 在 \(0\) 处的连续性，当 \(x>0\) 足够小时 \(|g(x)-g(0)|<\frac{|f(0)|}{2}\)。由 \(h\) 的递减性有 \(h(x)\leqslant h(0)\)。故
    {: .zh }

    \[
    f(x)=h(x)-g(x)\leqslant h(0)-g(x)=f(0)+g(0)-g(x)\leqslant\frac{f(0)}{2}<0.
    \]

    Ainsi \(c>0\).
    {: .fr-exo }

    因此 \(c>0\)。
    {: .zh }

    De même, pour \(x<1\) assez proche de \(1\), \(h(x)\geqslant h(1)\) et \(g(x)\to g(1)\), donc
    {: .fr-exo }

    同理，当 \(x<1\) 且充分接近 \(1\) 时，\(h(x)\geqslant h(1)\) 且 \(g(x)\to g(1)\)，故
    {: .zh }

    \[
    f(x)\geqslant h(1)-g(x)=f(1)+g(1)-g(x)>0.
    \]

    Il existe \(\varepsilon>0\) tel que \(]1-\varepsilon,1]\cap A=\emptyset\), donc \(c<1\).
    {: .fr-exo }

    存在 \(\varepsilon>0\) 使 \(]1-\varepsilon,1]\cap A=\emptyset\)，故 \(c<1\)。
    {: .zh }

    La fonction \(h\) est monotone, donc elle admet des limites à gauche et à droite en \(c\). Comme \(g\) est continue, \(f=h-g\) admet aussi des limites à gauche et à droite en \(c\), notées \(\ell^-\) et \(\ell^+\). De plus, la décroissance de \(h\) donne
    {: .fr-exo }

    函数 \(h\) 单调，故在 \(c\) 处有左极限与右极限。由于 \(g\) 连续，\(f=h-g\) 在 \(c\) 处也有左、右极限，记为 \(\ell^-\) 与 \(\ell^+\)。此外，\(h\) 的递减性给出
    {: .zh }

    \[
    \lim_{x\to c^-}h(x)\geqslant h(c)\geqslant\lim_{x\to c^+}h(x).
    \]

    En retranchant \(g(c)\), on obtient
    {: .fr-exo }

    减去 \(g(c)\)，得
    {: .zh }

    \[
    \ell^-\geqslant\ell^+.
    \]

    Par définition de \(c=\sup A\), pour tout \(\varepsilon>0\) il existe \(y\in]c-\varepsilon,c]\) tel que \(f(y)<0\). Or en \(y\), la fonction \(f+g\) admet une limite à droite vérifiant \(\lim_{x\to y^+}f(x)+g(x)\leqslant f(y)+g(y)\).
    {: .fr-exo }

    由 \(c=\sup A\) 的定义，对任意 \(\varepsilon>0\)，存在 \(y\in]c-\varepsilon,c]\) 使 \(f(y)<0\)。而在 \(y\) 处，函数 \(f+g\) 有右极限且满足 \(\lim_{x\to y^+}f(x)+g(x)\leqslant f(y)+g(y)\)。
    {: .zh }

    Comme \(\lim_{x\to y^+}g(x)=g(y)\), on a existence de la limite à droite de \(f\) en \(y\), et celle-ci vérifie \(\lim_{x\to y^+}f(x)\leqslant f(y)<0\), ce qui exclut \(y=c\), car \(\forall x>c\), \(f(x)\geqslant0\).
    {: .fr-exo }

    由于 \(\lim_{x\to y^+}g(x)=g(y)\)，\(f\) 在 \(y\) 处的右极限存在，且满足 \(\lim_{x\to y^+}f(x)\leqslant f(y)<0\)；这排除了 \(y=c\)，因为 \(\forall x>c, f(x)\geqslant0\)。
    {: .zh }

    D'où l'existence d'une suite \((y_n)\) strictement inférieure à \(c\) et tendant vers \(c\) vérifiant pour tout \(n\in\mathbb{N}\), \(f(y_n)<0\). Donc
    {: .fr-exo }

    因此存在严格小于 \(c\) 且趋于 \(c\) 的数列 \((y_n)\)，满足对一切 \(n\in\mathbb{N}\)，\(f(y_n)<0\)。故
    {: .zh }

    \[
    \ell^-\leqslant0.
    \]

    Par définition de \(c\), \(\forall x>c\), \(f(x)\geqslant0\), donc
    {: .fr-exo }

    由 \(c\) 的定义，\(\forall x>c, f(x)\geqslant0\)，故
    {: .zh }

    \[
    \ell^+\geqslant0.
    \]

    Ainsi,
    {: .fr-exo }

    于是，
    {: .zh }

    \[
    \ell^-\geqslant\ell^+\qquad\text{et}\qquad\ell^-\leqslant0\leqslant\ell^+.
    \]

    Par conséquent,
    {: .fr-exo }

    从而
    {: .zh }

    \[
    \ell^-=\ell^+=0.
    \]

    Enfin, comme \(h\) est décroissante,
    {: .fr-exo }

    最后，由于 \(h\) 递减，
    {: .zh }

    \[
    \lim_{x\to c^-}h(x)\geqslant h(c)\geqslant\lim_{x\to c^+}h(x).
    \]

    Or
    {: .fr-exo }

    而
    {: .zh }

    \[
    \lim_{x\to c^-}h(x)=\ell^-+g(c)=g(c),\qquad\lim_{x\to c^+}h(x)=\ell^++g(c)=g(c).
    \]

    Donc par encadrement \(h(c)=g(c)\), c'est-à-dire
    {: .fr-exo }

    由夹逼得 \(h(c)=g(c)\)，即
    {: .zh }

    \[
    f(c)=0.
    \]

    Comme \(c\in]0,1[\), on conclut que
    {: .fr-exo }

    由于 \(c\in]0,1[\)，可得
    {: .zh }

    \[
    \boxed{\exists c\in]0,1[,\quad f(c)=0.}
    \]

!!! warning "Vocabulaire clé&nbsp;&nbsp;重点词汇<br><span class='zh-title'>第二部分（Exercices supplémentaires）核心术语</span>"

    - <strong>borne supérieure</strong>：上确界
    - <strong>intervalle croissant</strong>：递增区间
    - <strong>limite à gauche / à droite</strong>：左极限 / 右极限
    - <strong>décroissante</strong>：递减
    - <strong>ensemble non vide</strong>：非空集合
    - <strong>suite strictement inférieure à \(c\)</strong>：严格小于 \(c\) 的数列
    - <strong>par encadrement</strong>：夹逼
    - <strong>on en déduit</strong>：由此推出
    - <strong>on conclut que</strong>：可得……
    - <strong>autrement dit</strong>：换言之
    - <strong>d'où</strong>：由此
    - <strong>vérifier</strong>：验证；满足
    - <strong>être majoré par</strong>：以……为上界
    - <strong>par définition de</strong>：由……的定义
    - <strong>il reste à montrer que</strong>：只需再证……
    - <strong>quand \(t\to+\infty\)</strong>：当 \(t\to+\infty\) 时
