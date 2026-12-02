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

On considère la fonction \(f:x\mapsto(1+x)^{-1/x}\) définie sur \(]-1,0[\,\cup\,]0,+\infty[\).
{: .fr-exo }

考虑定义在 \(]-1,0[\,\cup\,]0,+\infty[\) 上的函数 \(f:x\mapsto(1+x)^{-1/x}\)。
{: .zh }

Montrer que \(f\) admet des prolongements par continuité en \(0\) et en \(-1\).
{: .fr-exo }

证明 \(f\) 在 \(0\) 与 \(-1\) 处均可作连续延拓。
{: .zh }

!!! sol ""

    <strong>Solution.</strong> La fonction \(f\) est continue sur son domaine (composée de fonctions continues). Pour \(x\neq0\) et \(x>-1\), on écrit
    {: .fr-exo }

    <strong>解.</strong> 函数 \(f\) 在其定义域上连续（连续函数的复合）。对 \(x\neq0\) 且 \(x>-1\)，可写
    {: .zh }

    \[
    f(x)=\exp\Bigl(-\frac{\ln(1+x)}{x}\Bigr).
    \]

    <strong>En \(0\) :</strong> au voisinage de \(0\), \(\ln(1+x)\sim x\), donc \(-\frac{\ln(1+x)}{x}\longrightarrow-1\). Par continuité de l'exponentielle,
    {: .fr-exo }

    <strong>在 \(0\) 处：</strong>\(0\) 的邻域内 \(\ln(1+x)\sim x\)，故 \(-\frac{\ln(1+x)}{x}\longrightarrow-1\)。由指数函数的连续性，
    {: .zh }

    \[
    \lim_{x\to0}f(x)=e^{-1}=\frac1e .
    \]

    Le prolongement par continuité en \(0\) est donc \(\tilde f(0)=\frac1e\).
    {: .fr-exo }

    因此 \(0\) 处的连续延拓为 \(\tilde f(0)=\frac1e\)。
    {: .zh }

    <strong>En \(-1\) :</strong> posons \(u=1+x\longrightarrow0^+\), de sorte que \(x=u-1\) et \(-\frac1x=\frac1{1-u}\longrightarrow1\). Comme \(\ln(1+x)=\ln u\longrightarrow-\infty\),
    {: .fr-exo }

    <strong>在 \(-1\) 处：</strong>令 \(u=1+x\longrightarrow0^+\)，则 \(x=u-1\)，\(-\frac1x=\frac1{1-u}\longrightarrow1\)。由于 \(\ln(1+x)=\ln u\longrightarrow-\infty\)，
    {: .zh }

    \[
    -\frac{\ln(1+x)}{x}=\frac{\ln u}{1-u}\longrightarrow-\infty,
    \qquad\text{donc}\qquad
    f(x)=e^{\frac{\ln u}{1-u}}\longrightarrow0 .
    \]

    Ainsi \(f\) admet un prolongement par continuité en \(-1\), donné par \(\tilde f(-1)=0\).
    {: .fr-exo }

    于是 \(f\) 在 \(-1\) 处有连续延拓，且 \(\tilde f(-1)=0\)。
    {: .zh }

    \[
    \boxed{\ \tilde f(0)=\frac1e,\qquad \tilde f(-1)=0.\ }
    \]

    <p class="cqfd">∎</p>

### Exercice 2 <span class="heading-zh">练习 2</span>

<p class="exo-type">Valeurs intermédiaires　介值</p>

<strong>1.</strong> Montrer que l'équation \((1-x)\cos x=\sin x\) admet au moins une solution dans \(]0,1[\). Montrer que cette solution est unique.
{: .fr-exo }

<strong>1.</strong> 证明方程 \((1-x)\cos x=\sin x\) 在 \(]0,1[\) 内至少有一个解，并证明该解唯一。
{: .zh }

<strong>2.</strong> Donner un algorithme de dichotomie permettant de déterminer une approximation numérique de cette solution. Combien faut-il d'itérations pour que cette approximation soit précise à \(10^{-6}\) près ?
{: .fr-exo }

<strong>2.</strong> 给出求该解数值近似的二分法算法。要使近似精确到 \(10^{-6}\)，需要多少次迭代？
{: .zh }

<strong>3.</strong> Soit \(P\) un polynôme non nul. Montrer que l'équation \(|P(x)|=e^x\) admet au moins une solution dans \(\mathbb R\).
{: .fr-exo }

<strong>3.</strong> 设 \(P\) 为非零多项式。证明方程 \(|P(x)|=e^x\) 在 \(\mathbb R\) 内至少有一个解。
{: .zh }

!!! sol ""

    <strong>Solution.</strong> <strong>1.</strong> Posons \(\varphi(x)=(1-x)\cos x-\sin x\), continue sur \([0,1]\). On a
    {: .fr-exo }

    <strong>解.</strong> <strong>1.</strong> 令 \(\varphi(x)=(1-x)\cos x-\sin x\)，它在 \([0,1]\) 上连续。有
    {: .zh }

    \[
    \varphi(0)=1>0,\qquad \varphi(1)=-\sin1<0 .
    \]

    Par le <strong>théorème des valeurs intermédiaires</strong>, il existe \(c\in\,]0,1[\) tel que \(\varphi(c)=0\), c'est-à-dire \((1-c)\cos c=\sin c\).
    {: .fr-exo }

    由<strong>介值定理</strong>，存在 \(c\in\,]0,1[\) 使 \(\varphi(c)=0\)，即 \((1-c)\cos c=\sin c\)。
    {: .zh }

    <strong>Unicité.</strong> Pour \(x\in[0,1]\),
    {: .fr-exo }

    <strong>唯一性。</strong>对 \(x\in[0,1]\)，
    {: .zh }

    \[
    \varphi'(x)=-\cos x-(1-x)\sin x-\cos x=-2\cos x-(1-x)\sin x<0,
    \]

    car \(\cos x\geqslant\cos1>0\) (on a \(1<\frac\pi2\)) et \((1-x)\sin x\geqslant0\). La fonction \(\varphi\) est donc <strong>strictement décroissante</strong> sur \([0,1]\) : elle s'annule <strong>au plus une fois</strong>. La solution est donc unique.
    {: .fr-exo }

    因为 \(\cos x\geqslant\cos1>0\)（因 \(1<\frac\pi2\)）且 \((1-x)\sin x\geqslant0\)。故 \(\varphi\) 在 \([0,1]\) 上<strong>严格递减</strong>：它<strong>至多</strong>有一个零点。因此解唯一。
    {: .zh }

    <strong>2.</strong> On applique la <strong>méthode de dichotomie</strong> au segment \([0,1]\), sur lequel \(\varphi(0)>0>\varphi(1)\).
    {: .fr-exo }

    <strong>2.</strong> 在区间 \([0,1]\) 上使用<strong>二分法</strong>，此时 \(\varphi(0)>0>\varphi(1)\)。
    {: .zh }

    \[
    \begin{array}{l}
    \textbf{Entrée : } n\in\mathbb N^*\\[2pt]
    a\leftarrow0;\quad b\leftarrow1\\[2pt]
    \textbf{pour } k=1,\dots,n \textbf{ faire}\\
    \qquad m\leftarrow\dfrac{a+b}{2}\\
    \qquad \textbf{si } \varphi(m)>0 \textbf{ alors } a\leftarrow m
           \textbf{ sinon } b\leftarrow m\\[2pt]
    \textbf{retourner } \dfrac{a+b}{2}
    \end{array}
    \]

    À chaque itération l'intervalle est divisé par \(2\) : après \(n\) itérations, \([a,b]\) contient la solution et \(b-a=2^{-n}\). Le milieu est donc une approximation à \(2^{-n-1}\) près, et toute valeur de \([a,b]\) est à \(2^{-n}\) près de la solution. Pour une précision de \(10^{-6}\), il suffit que
    {: .fr-exo }

    每次迭代把区间长度除以 \(2\)：\(n\) 次迭代后，\([a,b]\) 仍包含解且 \(b-a=2^{-n}\)。故中点近似误差不超过 \(2^{-n-1}\)，而 \([a,b]\) 中任一点与解的误差不超过 \(2^{-n}\)。要精确到 \(10^{-6}\)，只需
    {: .zh }

    \[
    2^{-n}\leqslant10^{-6}
    \iff n\geqslant\frac{6\ln10}{\ln2}\approx19{,}93 .
    \]

    Ainsi \(n=20\) itérations suffisent (\(2^{-20}\approx9{,}54\cdot10^{-7}<10^{-6}\)). Si l'on retourne le milieu de l'intervalle final, \(19\) itérations suffisent déjà, car l'erreur vaut alors \(2^{-20}\).
    {: .fr-exo }

    因此 \(n=20\) 次迭代足够（\(2^{-20}\approx9{,}54\cdot10^{-7}<10^{-6}\)）。若返回最终区间的中点，则 \(19\) 次迭代已足够，因为此时误差为 \(2^{-20}\)。
    {: .zh }

    <strong>3.</strong> Posons \(\psi(x)=|P(x)|-e^x\), continue sur \(\mathbb R\). Comme l'exponentielle l'emporte sur tout polynôme en \(+\infty\),
    {: .fr-exo }

    <strong>3.</strong> 令 \(\psi(x)=|P(x)|-e^x\)，它在 \(\mathbb R\) 上连续。由于在 \(+\infty\) 处指数函数增长快于任何多项式，
    {: .zh }

    \[
    \frac{|P(x)|}{e^x}\longrightarrow0\quad(x\to+\infty),
    \qquad\text{donc}\qquad
    \psi(x)\sim-e^x\longrightarrow-\infty .
    \]

    En \(-\infty\), \(e^x\to0\) et \(|P(x)|\to+\infty\) si \(P\) n'est pas constant (si \(P\equiv c\neq0\), alors \(|P(x)|=|c|>0\)) ; donc
    {: .fr-exo }

    当 \(x\to-\infty\) 时 \(e^x\to0\)，且若 \(P\) 非常数则 \(|P(x)|\to+\infty\)（若 \(P\equiv c\neq0\)，则 \(|P(x)|=|c|>0\)）；因此
    {: .zh }

    \[
    \psi(x)\longrightarrow+\infty\quad(x\to-\infty).
    \]

    Il existe donc \(a<b\) avec \(\psi(a)>0\) et \(\psi(b)<0\) ; par le théorème des valeurs intermédiaires, \(\psi\) s'annule sur \(]a,b[\), c'est-à-dire \(|P(x)|=e^x\) pour un certain \(x\in\mathbb R\).
    {: .fr-exo }

    故存在 \(a<b\) 使 \(\psi(a)>0\)、\(\psi(b)<0\)；由介值定理，\(\psi\) 在 \(]a,b[\) 内取零值，即存在 \(x\in\mathbb R\) 使 \(|P(x)|=e^x\)。
    {: .zh }

    <p class="cqfd">∎</p>

### Exercice 3 <span class="heading-zh">练习 3</span>

<p class="exo-type">Continuité　连续性</p>

On veut étudier la continuité des fonctions suivantes :
{: .fr-exo }

研究下列函数的连续性：
{: .zh }

<strong>1.</strong> \(f:x\mapsto x-\lfloor x\rfloor-\bigl(x-\lfloor x\rfloor\bigr)^2\)
{: .fr-exo }

<strong>1.</strong> \(f:x\mapsto x-\lfloor x\rfloor-\bigl(x-\lfloor x\rfloor\bigr)^2\)
{: .zh }

<strong>(a)</strong> Montrer que \(f\) est une fonction périodique. Déterminer sa période.
{: .fr-exo }

<strong>(a)</strong> 证明 \(f\) 是周期函数，并求出其周期。
{: .zh }

<strong>(b)</strong> Étudier \(f\) sur \([0,1[\) et montrer qu'elle est paire et continue. La tracer sur \([-1,1]\).
{: .fr-exo }

<strong>(b)</strong> 研究 \(f\) 在 \([0,1[\) 上的性质，证明它是偶函数且连续，并画出它在 \([-1,1]\) 上的图像。
{: .zh }

<strong>2.</strong> \(g:x\mapsto(-1)^{\lfloor x\rfloor}\bigl(x-\lfloor x\rfloor-\frac12\bigr)\)
{: .fr-exo }

<strong>2.</strong> \(g:x\mapsto(-1)^{\lfloor x\rfloor}\bigl(x-\lfloor x\rfloor-\frac12\bigr)\)
{: .zh }

<strong>(a)</strong> Montrer que \(g\) est une fonction périodique. Déterminer sa période.
{: .fr-exo }

<strong>(a)</strong> 证明 \(g\) 是周期函数，并求出其周期。
{: .zh }

<strong>(b)</strong> Étudier \(g\) sur \([0,1[\) puis sur \([1,2[\) et montrer qu'elle est continue. Montrer que \(g\) est paire puis la tracer sur \([-2,2]\).
{: .fr-exo }

<strong>(b)</strong> 分别研究 \(g\) 在 \([0,1[\) 与 \([1,2[\) 上的性质并证明它连续；证明 \(g\) 是偶函数，并画出它在 \([-2,2]\) 上的图像。
{: .zh }

!!! sol ""

    <strong>Solution.</strong> <strong>1. (a)</strong> Pour tout \(x\in\mathbb R\), \(\lfloor x+1\rfloor=\lfloor x\rfloor+1\), donc
    {: .fr-exo }

    <strong>解.</strong> <strong>1. (a)</strong> 对一切 \(x\in\mathbb R\)，有 \(\lfloor x+1\rfloor=\lfloor x\rfloor+1\)，故
    {: .zh }

    \[
    x+1-\lfloor x+1\rfloor=\bigl(x-\lfloor x\rfloor\bigr)+1-1=x-\lfloor x\rfloor .
    \]

    Ainsi \(f(x+1)=f(x)\) : la fonction \(f\) est <strong>périodique de période \(1\)</strong>.
    {: .fr-exo }

    于是 \(f(x+1)=f(x)\)：函数 \(f\) <strong>以 \(1\) 为周期</strong>。
    {: .zh }

    <strong>Période fondamentale.</strong> Posons \(t=x-\lfloor x\rfloor\in[0,1[\) ; alors
    {: .fr-exo }

    <strong>基本周期。</strong>令 \(t=x-\lfloor x\rfloor\in[0,1[\)，则
    {: .zh }

    \[
    f(x)=t-t^2=t(1-t),
    \qquad\text{donc}\qquad
    f(x)=0\iff t=0\iff x\in\mathbb Z .
    \]

    Les zéros de \(f\) sont donc exactement les entiers. Si \(T>0\) est une période de \(f\), alors \(f(T)=f(0)=0\), donc \(T\in\mathbb N^*\), et par suite \(T\geqslant1\). Comme \(1\) est une période, la période fondamentale est \(1\).
    {: .fr-exo }

    因此 \(f\) 的零点恰为全体整数。若 \(T>0\) 是 \(f\) 的周期，则 \(f(T)=f(0)=0\)，故 \(T\in\mathbb N^*\)，从而 \(T\geqslant1\)。既然 \(1\) 是周期，基本周期就是 \(1\)。
    {: .zh }

    <strong>(b) Sur \([0,1[\) :</strong> on a \(\lfloor x\rfloor=0\), donc
    {: .fr-exo }

    <strong>(b) 在 \([0,1[\) 上：</strong>\(\lfloor x\rfloor=0\)，故
    {: .zh }

    \[
    f(x)=x-x^2=x(1-x)=\frac14-\Bigl(x-\frac12\Bigr)^2 .
    \]

    \(f\) croît sur \(\bigl[0,\frac12\bigr]\) de \(0\) à \(f\bigl(\frac12\bigr)=\frac14\), puis décroît sur \(\bigl[\frac12,1\bigr[\) de \(\frac14\) vers \(0\) (valeur non atteinte).
    {: .fr-exo }

    \(f\) 在 \(\bigl[0,\frac12\bigr]\) 上从 \(0\) 递增到 \(f\bigl(\frac12\bigr)=\frac14\)，再在 \(\bigl[\frac12,1\bigr[\) 上从 \(\frac14\) 递减趋于 \(0\)（\(0\) 不取到）。
    {: .zh }

    <strong>Parité.</strong> Pour \(x\notin\mathbb Z\), on a \(\{-x\}=1-\{x\}\), donc
    {: .fr-exo }

    <strong>奇偶性。</strong>对 \(x\notin\mathbb Z\)，有 \(\{-x\}=1-\{x\}\)，故
    {: .zh }

    \[
    f(-x)=\{-x\}\bigl(1-\{-x\}\bigr)=(1-\{x\})\{x\}=f(x),
    \]

    et pour \(x\in\mathbb Z\), \(f(-x)=f(x)=0\). La fonction \(f\) est donc <strong>paire</strong>.
    {: .fr-exo }

    而对 \(x\in\mathbb Z\)，\(f(-x)=f(x)=0\)。故 \(f\) 是<strong>偶函数</strong>。
    {: .zh }

    <strong>Continuité.</strong> Sur chaque intervalle \([n,n+1[\), \(f\) coïncide avec le polynôme \(x\mapsto(x-n)-(x-n)^2\), donc est continue ; en un entier \(n\), \(f(n)=0\) et, lorsque \(x\to n^{\pm}\), \(\{x\}\to0\) ou \(1\), donc \(f(x)=\{x\}(1-\{x\})\to0\). Ainsi \(f\) est continue en tout point de \(\mathbb R\).
    {: .fr-exo }

    <strong>连续性。</strong>在每个区间 \([n,n+1[\) 上，\(f\) 与多项式 \(x\mapsto(x-n)-(x-n)^2\) 重合，故连续；在整数 \(n\) 处，\(f(n)=0\)，且当 \(x\to n^{\pm}\) 时 \(\{x\}\to0\) 或 \(1\)，故 \(f(x)=\{x\}(1-\{x\})\to0\)。因此 \(f\) 在 \(\mathbb R\) 上处处连续。
    {: .zh }

    <strong>Tracé sur \([-1,1]\) :</strong> la parité et la \(1\)-périodicité donnent deux arcs de parabole symétriques :
    {: .fr-exo }

    <strong>\([-1,1]\) 上的图像：</strong>由偶性与 \(1\)-周期性，得到两段对称的抛物线弧：
    {: .zh }

    <span class="lecture-figure"><img class="fig-light" src="../../../../../../assets/images/lectures/analyse-reelle/td10-continuite/fig-01.svg" alt="讲义插图 1"><img class="fig-dark" src="../../../../../../assets/images/lectures/analyse-reelle/td10-continuite/fig-01-dark.svg" alt="讲义插图 1"></span>

    <strong>2. (a)</strong> Pour tout \(x\in\mathbb R\), \(\lfloor x+1\rfloor=\lfloor x\rfloor+1\), donc
    {: .fr-exo }

    <strong>2. (a)</strong> 对一切 \(x\in\mathbb R\)，\(\lfloor x+1\rfloor=\lfloor x\rfloor+1\)，故
    {: .zh }

    \[
    g(x+1)=(-1)^{\lfloor x\rfloor+1}\Bigl(x+1-(\lfloor x\rfloor+1)-\frac12\Bigr)
    =-(-1)^{\lfloor x\rfloor}\Bigl(x-\lfloor x\rfloor-\frac12\Bigr)=-g(x).
    \]

    On en déduit \(g(x+2)=-g(x+1)=g(x)\) : \(g\) est <strong>périodique de période \(2\)</strong>.
    {: .fr-exo }

    由此 \(g(x+2)=-g(x+1)=g(x)\)：\(g\) <strong>以 \(2\) 为周期</strong>。
    {: .zh }

    <strong>Période fondamentale.</strong> Sur \([0,1[\), \(g(x)=x-\frac12\), dont le zéro est \(x=\frac12\) ; sur \([1,2[\), \(g(x)=-(x-\frac32)\), dont le zéro est \(x=\frac32\). Par \(2\)-périodicité, les zéros de \(g\) sont exactement les \(k+\frac12\), \(k\in\mathbb Z\). Si \(T>0\) est une période, alors \(\frac12+T\) est un zéro, donc \(T\in\mathbb Z\). Or \(g(0)=-\frac12\) et \(g(1)=\frac12\), donc \(1\) n'est pas une période ; la plus petite période entière strictement positive est donc \(2\). La période fondamentale est \(2\).
    {: .fr-exo }

    <strong>基本周期。</strong>在 \([0,1[\) 上 \(g(x)=x-\frac12\)，零点为 \(x=\frac12\)；在 \([1,2[\) 上 \(g(x)=-(x-\frac32)\)，零点为 \(x=\frac32\)。由 \(2\)-周期性，\(g\) 的零点恰为 \(k+\frac12\)（\(k\in\mathbb Z\)）。若 \(T>0\) 是周期，则 \(\frac12+T\) 也是零点，故 \(T\in\mathbb Z\)。又 \(g(0)=-\frac12\)、\(g(1)=\frac12\)，故 \(1\) 不是周期；最小正周期只能是 \(2\)。因此基本周期为 \(2\)。
    {: .zh }

    <strong>(b) Sur \([0,1[\) :</strong> \(g(x)=x-\frac12\), fonction affine croissante de \(-\frac12\) à \(\frac12\) (valeur en \(1\) non atteinte sur \([0,1[\)).
    {: .fr-exo }

    <strong>(b) 在 \([0,1[\) 上：</strong>\(g(x)=x-\frac12\)，是从 \(-\frac12\) 递增到 \(\frac12\) 的仿射函数（\([0,1[\) 上不取到 \(x=1\) 的值）。
    {: .zh }

    <strong>Sur \([1,2[\) :</strong> \(g(x)=-(x-\frac32)=\frac32-x\), fonction affine décroissante de \(\frac12\) à \(-\frac12\).
    {: .fr-exo }

    <strong>在 \([1,2[\) 上：</strong>\(g(x)=-(x-\frac32)=\frac32-x\)，是从 \(\frac12\) 递减到 \(-\frac12\) 的仿射函数。
    {: .zh }

    <strong>Continuité.</strong> Sur \(]n,n+1[\), \(g\) est affine donc continue. En un entier \(n\), on calcule
    {: .fr-exo }

    <strong>连续性。</strong>在 \(]n,n+1[\) 上 \(g\) 为仿射函数，故连续。在整数 \(n\) 处计算：
    {: .zh }

    \[
    g(n)=(-1)^n\Bigl(-\frac12\Bigr)=\frac{(-1)^{n+1}}2,
    \]

    \[
    \lim_{x\to n^-}g(x)=(-1)^{n-1}\Bigl(1-\frac12\Bigr)=\frac{(-1)^{n-1}}2
    =\frac{(-1)^{n+1}}2,
    \]

    \[
    \lim_{x\to n^+}g(x)=(-1)^{n}\Bigl(-\frac12\Bigr)=\frac{(-1)^{n+1}}2 .
    \]

    Les trois quantités coïncident : \(g\) est <strong>continue</strong> en \(n\), donc sur \(\mathbb R\).
    {: .fr-exo }

    三者相等：\(g\) 在 \(n\) 处<strong>连续</strong>，从而在 \(\mathbb R\) 上连续。
    {: .zh }

    <strong>Parité.</strong> Pour \(x\in\,]0,1[\), on a \(\lfloor-x\rfloor=-1\) et
    {: .fr-exo }

    <strong>奇偶性。</strong>对 \(x\in\,]0,1[\)，有 \(\lfloor-x\rfloor=-1\)，且
    {: .zh }

    \[
    g(-x)=(-1)^{-1}\Bigl(-x+1-\frac12\Bigr)=-\Bigl(\frac12-x\Bigr)=x-\frac12=g(x).
    \]

    Pour \(x\in\,]1,2[\), on a \(\lfloor-x\rfloor=-2\) et
    {: .fr-exo }

    对 \(x\in\,]1,2[\)，有 \(\lfloor-x\rfloor=-2\)，且
    {: .zh }

    \[
    g(-x)=(-1)^{-2}\Bigl(-x+2-\frac12\Bigr)=\frac32-x=g(x).
    \]

    En \(x=0\) et \(x=1\), l'égalité se vérifie directement ; comme \(g\) est \(2\)-périodique, ces cas couvrent tout \(\mathbb R\) : \(g\) est <strong>paire</strong>.
    {: .fr-exo }

    在 \(x=0\) 与 \(x=1\) 处可直接验证等式；由于 \(g\) 是 \(2\)-周期的，这些情形覆盖整个 \(\mathbb R\)：\(g\) 是<strong>偶函数</strong>。
    {: .zh }

    <strong>Tracé sur \([-2,2]\) :</strong> on obtient une <strong>onde triangulaire</strong> de période \(2\) et d'amplitude \(\frac12\) :
    {: .fr-exo }

    <strong>\([-2,2]\) 上的图像：</strong>得到周期为 \(2\)、振幅为 \(\frac12\) 的<strong>三角波</strong>：
    {: .zh }

    <span class="lecture-figure"><img class="fig-light" src="../../../../../../assets/images/lectures/analyse-reelle/td10-continuite/fig-02.svg" alt="讲义插图 2"><img class="fig-dark" src="../../../../../../assets/images/lectures/analyse-reelle/td10-continuite/fig-02-dark.svg" alt="讲义插图 2"></span>

    <p class="cqfd">∎</p>

### Exercice 4 <span class="heading-zh">练习 4</span>

<p class="exo-type">Continuité　连续性</p>

On veut étudier la continuité de la fonction
{: .fr-exo }

研究函数
{: .zh }

\[
f:x\mapsto
\begin{cases}
x & \text{si } x\in\mathbb Q,\\[2pt]
0 & \text{si } x\in\mathbb R\setminus\mathbb Q
\end{cases}
\]

sur \(\mathbb R\).
{: .fr-exo }

在 \(\mathbb R\) 上的连续性。
{: .zh }

<strong>1.</strong> Montrer que \(f\) est continue en \(0\).
{: .fr-exo }

<strong>1.</strong> 证明 \(f\) 在 \(0\) 处连续。
{: .zh }

<strong>2.</strong> Soit \(x\neq0\). Justifier l'existence de deux suites, \((r_n)\) de \(\mathbb Q\), et \((u_n)\) de \(\mathbb R\setminus\mathbb Q\), qui convergent vers \(x\). En déduire que \(f\) n'est pas continue en \(x\).
{: .fr-exo }

<strong>2.</strong> 设 \(x\neq0\)。论证存在有理数列 \((r_n)\) 与无理数列 \((u_n)\) 均收敛于 \(x\)；由此推出 \(f\) 在 \(x\) 处不连续。
{: .zh }

!!! sol ""

    <strong>Solution.</strong> <strong>1.</strong> Pour tout \(x\in\mathbb R\), on a \(|f(x)|\leqslant|x|\) : en effet, si \(x\in\mathbb Q\), \(f(x)=x\), sinon \(f(x)=0\). Donc
    {: .fr-exo }

    <strong>解.</strong> <strong>1.</strong> 对一切 \(x\in\mathbb R\)，有 \(|f(x)|\leqslant|x|\)：事实上，若 \(x\in\mathbb Q\) 则 \(f(x)=x\)，否则 \(f(x)=0\)。因此
    {: .zh }

    \[
    0\leqslant|f(x)-f(0)|\leqslant|x|\longrightarrow0\quad(x\to0),
    \]

    ce qui prouve que \(f\) est continue en \(0\).
    {: .fr-exo }

    这证明 \(f\) 在 \(0\) 处连续。
    {: .zh }

    <strong>2.</strong> Soit \(x\neq0\). Pour \(n\in\mathbb N^*\), posons
    {: .fr-exo }

    <strong>2.</strong> 设 \(x\neq0\)。对 \(n\in\mathbb N^*\)，令
    {: .zh }

    \[
    r_n=\frac{\lfloor nx\rfloor}{n}\in\mathbb Q,
    \qquad
    u_n=r_n+\frac{\sqrt2}{n}\in\mathbb R\setminus\mathbb Q .
    \]

    On a \(0\leqslant nx-\lfloor nx\rfloor<1\), donc
    {: .fr-exo }

    由于 \(0\leqslant nx-\lfloor nx\rfloor<1\)，有
    {: .zh }

    \[
    |r_n-x|=\frac{nx-\lfloor nx\rfloor}{n}<\frac1n\longrightarrow0,
    \]

    et de même \(|u_n-x|\leqslant\frac{1+\sqrt2}{n}\to0\) : les deux suites convergent vers \(x\). Or
    {: .fr-exo }

    同理 \(|u_n-x|\leqslant\frac{1+\sqrt2}{n}\to0\)：两数列都收敛于 \(x\)。而
    {: .zh }

    \[
    f(r_n)=r_n\longrightarrow x
    \qquad\text{et}\qquad
    f(u_n)=0\longrightarrow0 .
    \]

    Si \(f\) était continue en \(x\), toute suite \((t_n)\) convergeant vers \(x\) vérifierait \(f(t_n)\to f(x)\) ; on aurait donc à la fois \(f(x)=x\) et \(f(x)=0\), d'où \(x=0\), ce qui est absurde. Ainsi \(f\) n'est continue en aucun point \(x\neq0\).
    {: .fr-exo }

    若 \(f\) 在 \(x\) 处连续，则任何收敛于 \(x\) 的数列 \((t_n)\) 都应满足 \(f(t_n)\to f(x)\)；于是同时有 \(f(x)=x\) 与 \(f(x)=0\)，从而 \(x=0\)，矛盾。因此 \(f\) 在任何 \(x\neq0\) 处都不连续。
    {: .zh }

    <p class="cqfd">∎</p>

### Exercice 5 <span class="heading-zh">练习 5</span>

<p class="exo-type">Convergence　收敛性</p>

Soit \(f:\mathbb R_+\to\mathbb R\) continue admettant une limite finie en \(+\infty\). Montrer que \(f\) est bornée et qu'elle atteint au moins l'une de ses bornes.
{: .fr-exo }

设 \(f:\mathbb R_+\to\mathbb R\) 连续且在 \(+\infty\) 处有有限极限。证明 \(f\) 有界，并且至少取到它的一个上下确界。
{: .zh }

!!! sol ""

    <strong>Solution.</strong> Notons \(\ell=\lim_{x\to+\infty}f(x)\in\mathbb R\).
    {: .fr-exo }

    <strong>解.</strong> 记 \(\ell=\lim_{x\to+\infty}f(x)\in\mathbb R\)。
    {: .zh }

    <strong>Bornitude.</strong> Il existe \(A>0\) tel que \(x\geqslant A\) implique \(|f(x)-\ell|\leqslant1\), donc \(|f(x)|\leqslant|\ell|+1\) pour \(x\geqslant A\). Sur le segment \([0,A]\), \(f\) est continue donc bornée (et atteint ses bornes). Ainsi \(f\) est bornée sur \(\mathbb R_+\).
    {: .fr-exo }

    <strong>有界性。</strong>存在 \(A>0\)，使 \(x\geqslant A\) 时 \(|f(x)-\ell|\leqslant1\)，故 \(x\geqslant A\) 时 \(|f(x)|\leqslant|\ell|+1\)。在闭区间 \([0,A]\) 上 \(f\) 连续，故有界（且取到上下确界）。因此 \(f\) 在 \(\mathbb R_+\) 上有界。
    {: .zh }

    Soient \(M=\sup_{\mathbb R_+}f\) et \(m=\inf_{\mathbb R_+}f\), qui sont finis. Montrons que \(M\) ou \(m\) est atteint.
    {: .fr-exo }

    令 \(M=\sup_{\mathbb R_+}f\)、\(m=\inf_{\mathbb R_+}f\)，二者均有限。下面证明 \(M\) 或 \(m\) 至少有一个被取到。
    {: .zh }

    <strong>Premier cas : \(M>\ell\).</strong> Soit \((x_n)\) une suite telle que \(f(x_n)\to M\) (une telle suite existe par définition du sup). Pour \(n\) assez grand, \(f(x_n)>\frac{M+\ell}2>\ell\) ; comme \(f\to\ell\) en \(+\infty\), la suite \((x_n)\) est <strong>bornée</strong> (sinon une sous-suite tendrait vers \(+\infty\) et \(f\) y tendrait vers \(\ell\)). On peut donc en extraire une sous-suite convergente \(x_{n_k}\to a\in[0,+\infty[\) ; par continuité, \(f(a)=\lim f(x_{n_k})=M\). Donc \(M\) est atteint.
    {: .fr-exo }

    <strong>情形一：\(M>\ell\)。</strong>取数列 \((x_n)\) 使 \(f(x_n)\to M\)（由上确界的定义这样的数列存在）。当 \(n\) 充分大时 \(f(x_n)>\frac{M+\ell}2>\ell\)；由于 \(f\) 在 \(+\infty\) 处趋于 \(\ell\)，数列 \((x_n)\) <strong>有界</strong>（否则存在子列趋于 \(+\infty\)，\(f\) 沿该子列趋于 \(\ell\)）。于是可取出收敛子列 \(x_{n_k}\to a\in[0,+\infty[\)；由连续性 \(f(a)=\lim f(x_{n_k})=M\)。故 \(M\) 被取到。
    {: .zh }

    <strong>Second cas : \(M=\ell\).</strong> Alors \(f\leqslant\ell\) partout. Si \(m=\ell\), \(f\equiv\ell\) est constante et atteint ses deux bornes. Si \(m<\ell\), une suite \((y_n)\) avec \(f(y_n)\to m\) est bornée (même argument : une sous-suite tendant vers \(+\infty\) donnerait \(f\to\ell>m\)) ; par extraction et continuité, \(m\) est atteint.
    {: .fr-exo }

    <strong>情形二：\(M=\ell\)。</strong>此时处处 \(f\leqslant\ell\)。若 \(m=\ell\)，则 \(f\equiv\ell\) 为常数，两个界都取到。若 \(m<\ell\)，取数列 \((y_n)\) 使 \(f(y_n)\to m\)，它必有界（同理：若有子列趋于 \(+\infty\)，则 \(f\to\ell>m\)）；由抽取子列与连续性，\(m\) 被取到。
    {: .zh }

    Dans tous les cas, \(f\) atteint au moins l'une de ses bornes.
    {: .fr-exo }

    总之，\(f\) 至少取到它的一个上下确界。
    {: .zh }

    <p class="cqfd">∎</p>

### Exercice 6 <span class="heading-zh">练习 6</span>

<p class="exo-type">Équation fonctionnelle de Cauchy　柯西函数方程</p>

<strong>1.</strong> On considère la fonction \(f:\mathbb R\to\mathbb R\) vérifiant l'équation fonctionnelle de Cauchy :
{: .fr-exo }

<strong>1.</strong> 考虑满足柯西函数方程的 \(f:\mathbb R\to\mathbb R\)：
{: .zh }

\[
\forall x,y\in\mathbb R,\qquad f(x+y)=f(x)+f(y).
\]

<strong>(a)</strong> Calculer \(f(0)\). Montrer que \(f\) est impaire, c'est-à-dire \(\forall x\in\mathbb R\), \(f(-x)=-f(x)\).
{: .fr-exo }

<strong>(a)</strong> 计算 \(f(0)\)；证明 \(f\) 是奇函数，即对一切 \(x\in\mathbb R\)，有 \(f(-x)=-f(x)\)。
{: .zh }

<strong>(b)</strong> Soient \(n\in\mathbb N\) et \(x\in\mathbb R\). Montrer que \(f(nx)=nf(x)\).
{: .fr-exo }

<strong>(b)</strong> 设 \(n\in\mathbb N\)、\(x\in\mathbb R\)。证明 \(f(nx)=nf(x)\)。
{: .zh }

<strong>(c\)</strong> Soient \(r\in\mathbb Q\) et \(x\in\mathbb R\). Montrer que \(f(rx)=rf(x)\).
{: .fr-exo }

<strong>(c\)</strong> 设 \(r\in\mathbb Q\)、\(x\in\mathbb R\)。证明 \(f(rx)=rf(x)\)。
{: .zh }

<strong>(d)</strong> Montrer que si \(f\) est une fonction continue alors \(\exists a\in\mathbb R\) tel que \(\forall x\in\mathbb R\), \(f(x)=ax\).
{: .fr-exo }

<strong>(d)</strong> 证明：若 \(f\) 连续，则存在 \(a\in\mathbb R\) 使对一切 \(x\in\mathbb R\) 有 \(f(x)=ax\)。
{: .zh }

<strong>(e)</strong> Soit \(x_0\in\mathbb R\). Montrer que si \(f\) est continue en \(x_0\) alors \(f\) est continue en \(0\). En déduire que \(f\) est continue sur \(\mathbb R\).
{: .fr-exo }

<strong>(e)</strong> 设 \(x_0\in\mathbb R\)。证明：若 \(f\) 在 \(x_0\) 处连续，则 \(f\) 在 \(0\) 处连续；由此推出 \(f\) 在 \(\mathbb R\) 上连续。
{: .zh }

<strong>(f)</strong> Montrer que si \(f\) est majorée sur un intervalle \([a,b]\), \(a<b\), alors il existe un intervalle non vide centré en \(0\) sur lequel \(f\) est bornée. En déduire qu'alors \(f\) est continue en \(0\).
{: .fr-exo }

<strong>(f)</strong> 证明：若 \(f\) 在区间 \([a,b]\)（\(a<b\)）上有上界，则存在以 \(0\) 为中心的区间使 \(f\) 在其上有界；由此推出此时 \(f\) 在 \(0\) 处连续。
{: .zh }

<strong>(g)</strong> Montrer que si \(f\) est monotone sur \(\mathbb R\) alors \(\exists a\in\mathbb R\) tel que \(\forall x\in\mathbb R\), \(f(x)=ax\).
{: .fr-exo }

<strong>(g)</strong> 证明：若 \(f\) 在 \(\mathbb R\) 上单调，则存在 \(a\in\mathbb R\) 使对一切 \(x\in\mathbb R\) 有 \(f(x)=ax\)。
{: .zh }

<strong>2.</strong> Montrer que les seules solutions continues sur \(\mathbb R_+^*\) de l'équation fonctionnelle
{: .fr-exo }

<strong>2.</strong> 证明函数方程
{: .zh }

\[
\forall x,y>0,\qquad f(xy)=f(x)+f(y)
\]

qui ne sont pas identiquement nulles sont les fonctions logarithmiques.
{: .fr-exo }

在 \(\mathbb R_+^*\) 上的连续解中，不恒为零的解恰为对数函数。
{: .zh }

<strong>3.</strong> On considère l'équation fonctionnelle de Jensen
{: .fr-exo }

<strong>3.</strong> 考虑詹森函数方程
{: .zh }

\[
\forall x,y\in\mathbb R,\qquad
f\Bigl(\frac{x+y}{2}\Bigr)=\frac{f(x)+f(y)}2 .
\]

Montrer que \(g:x\mapsto f(x)-f(0)\) vérifie l'équation fonctionnelle de Cauchy. En déduire les solutions continues de l'équation fonctionnelle de Jensen.
{: .fr-exo }

证明 \(g:x\mapsto f(x)-f(0)\) 满足柯西函数方程；由此求出詹森函数方程的连续解。
{: .zh }

!!! sol ""

    <strong>Solution.</strong> <strong>1. (a)</strong> En prenant \(x=y=0\) :
    {: .fr-exo }

    <strong>解.</strong> <strong>1. (a)</strong> 取 \(x=y=0\)：
    {: .zh }

    \[
    f(0)=f(0)+f(0)\quad\Longrightarrow\quad f(0)=0 .
    \]

    Pour tout \(x\in\mathbb R\), \(f(x)+f(-x)=f(0)=0\), donc \(f(-x)=-f(x)\) : \(f\) est <strong>impaire</strong>.
    {: .fr-exo }

    对一切 \(x\in\mathbb R\)，\(f(x)+f(-x)=f(0)=0\)，故 \(f(-x)=-f(x)\)：\(f\) 是<strong>奇函数</strong>。
    {: .zh }

    <strong>(b)</strong> Par récurrence sur \(n\in\mathbb N\) : \(f(0\cdot x)=f(0)=0=0\cdot f(x)\), et si \(f(nx)=nf(x)\), alors
    {: .fr-exo }

    <strong>(b)</strong> 对 \(n\in\mathbb N\) 归纳：\(f(0\cdot x)=f(0)=0=0\cdot f(x)\)；若 \(f(nx)=nf(x)\)，则
    {: .zh }

    \[
    f\bigl((n+1)x\bigr)=f(nx+x)=f(nx)+f(x)=(n+1)f(x).
    \]

    Donc \(f(nx)=nf(x)\) pour tout \(n\in\mathbb N\).
    {: .fr-exo }

    故对一切 \(n\in\mathbb N\) 有 \(f(nx)=nf(x)\)。
    {: .zh }

    <strong>(c\)</strong> Soit \(r=\frac pq\) avec \(p\in\mathbb Z\), \(q\in\mathbb N^*\). D'après (b) et (a), pour \(p\in\mathbb Z\) quelconque, \(f(px)=pf(x)\). Alors
    {: .fr-exo }

    <strong>(c\)</strong> 设 \(r=\frac pq\)，其中 \(p\in\mathbb Z\)、\(q\in\mathbb N^*\)。由 (b) 与 (a)，对任意 \(p\in\mathbb Z\) 有 \(f(px)=pf(x)\)。于是
    {: .zh }

    \[
    q\,f(rx)=f(qrx)=f(px)=pf(x),
    \qquad\text{donc}\qquad
    f(rx)=\frac pq\,f(x)=r\,f(x).
    \]

    <strong>(d)</strong> Supposons \(f\) continue. Posons \(a=f(1)\). Pour \(r\in\mathbb Q\), \(f(r)=f(r\cdot1)=rf(1)=ar\). Pour \(x\in\mathbb R\), soit \((r_n)\) une suite de rationnels avec \(r_n\to x\) ; par continuité,
    {: .fr-exo }

    <strong>(d)</strong> 设 \(f\) 连续。令 \(a=f(1)\)。对 \(r\in\mathbb Q\)，\(f(r)=f(r\cdot1)=rf(1)=ar\)。对 \(x\in\mathbb R\)，取有理数列 \((r_n)\) 使 \(r_n\to x\)；由连续性，
    {: .zh }

    \[
    f(x)=\lim_{n\to\infty}f(r_n)=\lim_{n\to\infty}a\,r_n=ax .
    \]

    Ainsi \(f(x)=ax\) pour tout \(x\in\mathbb R\).
    {: .fr-exo }

    因此对一切 \(x\in\mathbb R\) 有 \(f(x)=ax\)。
    {: .zh }

    <strong>(e)</strong> Supposons \(f\) continue en \(x_0\). Pour \(h\to0\),
    {: .fr-exo }

    <strong>(e)</strong> 设 \(f\) 在 \(x_0\) 处连续。当 \(h\to0\) 时，
    {: .zh }

    \[
    f(h)=f(x_0+h)-f(x_0)\longrightarrow f(x_0)-f(x_0)=0=f(0),
    \]

    donc \(f\) est continue en \(0\). Pour tout \(x\in\mathbb R\) et \(h\to0\), \(f(x+h)-f(x)=f(h)\to0\), donc \(f\) est continue en \(x\). Ainsi \(f\) est continue sur \(\mathbb R\).
    {: .fr-exo }

    故 \(f\) 在 \(0\) 处连续。对任意 \(x\in\mathbb R\)，当 \(h\to0\) 时 \(f(x+h)-f(x)=f(h)\to0\)，故 \(f\) 在 \(x\) 处连续。因此 \(f\) 在 \(\mathbb R\) 上连续。
    {: .zh }

    <strong>(f)</strong> Soit \(M\) tel que \(f(x)\leqslant M\) sur \([a,b]\), et posons \(c=b-a>0\). Pour \(x\in[0,c]\), on a \(a+x\in[a,b]\) et \(b-x\in[a,b]\), donc
    {: .fr-exo }

    <strong>(f)</strong> 设 \(f\) 在 \([a,b]\) 上有上界 \(M\)，并令 \(c=b-a>0\)。对 \(x\in[0,c]\)，有 \(a+x\in[a,b]\)、\(b-x\in[a,b]\)，故
    {: .zh }

    \[
    f(x)=f(a+x)-f(a)\leqslant M-f(a),
    \qquad
    f(x)=f(b)-f(b-x)\geqslant f(b)-M .
    \]

    Ainsi \(f\) est bornée sur \([0,c]\), et par imparité sur \([-c,c]\) : il existe \(K\geqslant0\) avec \(|f|\leqslant K\) sur \([-c,c]\). Soit \(\varepsilon>0\) et \(n\in\mathbb N^*\) tel que \(\frac Kn<\varepsilon\). Si \(|x|<\frac cn\), alors \(nx\in\,]-c,c[\), donc \(|f(nx)|\leqslant K\), c'est-à-dire \(n|f(x)|\leqslant K\), d'où \(|f(x)|<\varepsilon\). Ainsi \(f\) est continue en \(0\).
    {: .fr-exo }

    于是 \(f\) 在 \([0,c]\) 上有界；由奇性，在 \([-c,c]\) 上也有界：存在 \(K\geqslant0\) 使 \([-c,c]\) 上 \(|f|\leqslant K\)。设 \(\varepsilon>0\)，取 \(n\in\mathbb N^*\) 使 \(\frac Kn<\varepsilon\)。若 \(|x|<\frac cn\)，则 \(nx\in\,]-c,c[\)，故 \(|f(nx)|\leqslant K\)，即 \(n|f(x)|\leqslant K\)，从而 \(|f(x)|<\varepsilon\)。因此 \(f\) 在 \(0\) 处连续。
    {: .zh }

    <strong>(g)</strong> Si \(f\) est monotone sur \(\mathbb R\), alors sur tout segment \([a,b]\) (\(a<b\)) elle est majorée (par \(f(b)\) si elle est croissante, par \(f(a)\) si elle est décroissante). D'après (f), \(f\) est continue en \(0\) ; d'après (e), \(f\) est continue sur \(\mathbb R\) ; d'après (d), il existe \(a\in\mathbb R\) tel que \(f(x)=ax\) pour tout \(x\).
    {: .fr-exo }

    <strong>(g)</strong> 若 \(f\) 在 \(\mathbb R\) 上单调，则在任何区间 \([a,b]\)（\(a<b\)）上有上界（递增时以上界 \(f(b)\)，递减时以 \(f(a)\)）。由 (f)，\(f\) 在 \(0\) 处连续；由 (e)，\(f\) 在 \(\mathbb R\) 上连续；由 (d)，存在 \(a\in\mathbb R\) 使对一切 \(x\) 有 \(f(x)=ax\)。
    {: .zh }

    <strong>2.</strong> Soit \(f\) continue sur \(\mathbb R_+^*\) vérifiant \(f(xy)=f(x)+f(y)\). Posons \(g(t)=f(e^t)\) pour \(t\in\mathbb R\). La fonction \(g\) est continue (composée de fonctions continues) et, pour \(s,t\in\mathbb R\),
    {: .fr-exo }

    <strong>2.</strong> 设 \(f\) 在 \(\mathbb R_+^*\) 上连续且满足 \(f(xy)=f(x)+f(y)\)。令 \(g(t)=f(e^t)\)（\(t\in\mathbb R\)）。函数 \(g\) 连续（连续函数的复合），且对 \(s,t\in\mathbb R\)，
    {: .zh }

    \[
    g(s+t)=f(e^{s+t})=f(e^s e^t)=f(e^s)+f(e^t)=g(s)+g(t).
    \]

    Ainsi \(g\) vérifie l'équation de Cauchy et est continue : d'après 1(d), il existe \(c\in\mathbb R\) tel que \(g(t)=ct\) pour tout \(t\). Pour \(x>0\), \(x=e^{\ln x}\), donc
    {: .fr-exo }

    于是 \(g\) 满足柯西方程且连续：由 1(d)，存在 \(c\in\mathbb R\) 使对一切 \(t\) 有 \(g(t)=ct\)。对 \(x>0\)，\(x=e^{\ln x}\)，故
    {: .zh }

    \[
    f(x)=g(\ln x)=c\ln x .
    \]

    Si \(f\) n'est pas identiquement nulle, alors \(c\neq0\). Réciproquement, pour tout \(c\in\mathbb R\), \(x\mapsto c\ln x\) est continue sur \(\mathbb R_+^*\) et vérifie \(c\ln(xy)=c\ln x+c\ln y\). Les solutions cherchées sont donc les <strong>fonctions logarithmiques</strong> \(x\mapsto c\ln x\).
    {: .fr-exo }

    若 \(f\) 不恒为零，则 \(c\neq0\)。反之，对任意 \(c\in\mathbb R\)，\(x\mapsto c\ln x\) 在 \(\mathbb R_+^*\) 上连续，且满足 \(c\ln(xy)=c\ln x+c\ln y\)。故所求的解正是<strong>对数函数</strong> \(x\mapsto c\ln x\)。
    {: .zh }

    <strong>3.</strong> Posons \(g(x)=f(x)-f(0)\). Alors, pour \(x,y\in\mathbb R\),
    {: .fr-exo }

    <strong>3.</strong> 令 \(g(x)=f(x)-f(0)\)。对 \(x,y\in\mathbb R\)，
    {: .zh }

    \[
    g\Bigl(\frac{x+y}{2}\Bigr)
    =f\Bigl(\frac{x+y}{2}\Bigr)-f(0)
    =\frac{f(x)+f(y)}2-f(0)
    =\frac{g(x)+g(y)}2 .
    \]

    En particulier, avec \(y=0\) (et \(g(0)=0\)) : \(g\bigl(\frac x2\bigr)=\frac{g(x)}2\). Pour \(u,v\in\mathbb R\), en prenant \(x=2u\), \(y=2v\), on obtient
    {: .fr-exo }

    特别地，取 \(y=0\)（且 \(g(0)=0\)）：\(g\bigl(\frac x2\bigr)=\frac{g(x)}2\)。对 \(u,v\in\mathbb R\)，取 \(x=2u\)、\(y=2v\)，得
    {: .zh }

    \[
    g(u+v)=\frac{g(2u)+g(2v)}2=g(u)+g(v).
    \]

    Ainsi \(g\) vérifie l'équation fonctionnelle de Cauchy. Si \(f\) est continue, \(g\) l'est aussi ; d'après 1(d), il existe \(a\in\mathbb R\) tel que \(g(x)=ax\), donc \(f(x)=ax+b\) avec \(b=f(0)\). Réciproquement, toute fonction affine \(f(x)=ax+b\) vérifie l'équation de Jensen. Les solutions continues sont donc les <strong>fonctions affines</strong>.
    {: .fr-exo }

    因此 \(g\) 满足柯西函数方程。若 \(f\) 连续，则 \(g\) 也连续；由 1(d)，存在 \(a\in\mathbb R\) 使 \(g(x)=ax\)，即 \(f(x)=ax+b\)，其中 \(b=f(0)\)。反之，任何仿射函数 \(f(x)=ax+b\) 都满足詹森方程。故连续解恰为<strong>仿射函数</strong>。
    {: .zh }

    <p class="cqfd">∎</p>

!!! warning "Vocabulaire clé&nbsp;&nbsp;重点词汇<br><span class='zh-title'>第一部分（Exercices à préparer）核心术语</span>"

    - <strong>prolongement par continuité</strong>：连续延拓
    - <strong>théorème des valeurs intermédiaires</strong>：介值定理
    - <strong>dichotomie</strong>：二分法
    - <strong>unicité</strong>：唯一性
    - <strong>fonction partie entière \(\lfloor x\rfloor\)</strong>：取整函数（下取整）
    - <strong>période fondamentale</strong>：基本周期
    - <strong>fonction paire / impaire</strong>：偶函数 / 奇函数
    - <strong>continuité en un point</strong>：在某点连续

    - <strong>densité de \(\mathbb Q\) dans \(\mathbb R\)</strong>：有理数在实数中的稠密性
    - <strong>suite bornée</strong>：有界数列
    - <strong>sous-suite convergente</strong>：收敛子列
    - <strong>atteindre ses bornes</strong>：取到上下确界
    - <strong>équation fonctionnelle de Cauchy</strong>：柯西函数方程
    - <strong>équation fonctionnelle de Jensen</strong>：詹森函数方程
    - <strong>additivité</strong>：加性
    - <strong>fonction logarithmique</strong>：对数函数

## Exercices supplémentaires <span class="heading-zh">补充练习</span>

### Exercice 7 <span class="heading-zh">练习 7</span>

<p class="exo-type">Intervalles croissants　递增区间</p>

Soit \(f:\mathbb R_+^*\to\mathbb R\) une fonction continue vérifiant
{: .fr-exo }

设连续函数 \(f:\mathbb R_+^*\to\mathbb R\) 满足
{: .zh }

\[
\forall x>0,\quad\forall n\in\mathbb N^*,\qquad f(x)\leqslant f(nx).
\]

Montrer que \(f\) a une limite (finie ou infinie) en \(+\infty\).
{: .fr-exo }

证明 \(f\) 在 \(+\infty\) 处有极限（有限或无穷）。
{: .zh }

!!! sol ""

    <strong>Solution.</strong> Posons \(M=\sup_{x>0}f(x)\in\mathbb R\cup\{+\infty\}\). Nous montrons que \(f(x)\to M\) quand \(x\to+\infty\) : cela donnera une limite finie ou \(+\infty\).
    {: .fr-exo }

    <strong>解.</strong> 令 \(M=\sup_{x>0}f(x)\in\mathbb R\cup\{+\infty\}\)。我们证明当 \(x\to+\infty\) 时 \(f(x)\to M\)：这就给出了有限或无穷极限。
    {: .zh }

    <strong>Idée.</strong> Supposons que \(f\geqslant A\) sur un intervalle \(I=(a(1-\eta),a(1+\eta))\) centré en \(a\). Pour \(t\in I\) et \(n\in\mathbb N^*\), l'hypothèse donne \(f(nt)\geqslant f(t)\geqslant A\) : donc \(f\geqslant A\) sur l'intervalle \(nI=(na(1-\eta),na(1+\eta))\). Or les intervalles \(nI\) finissent par se recouvrir : dès que
    {: .fr-exo }

    <strong>思路。</strong>设 \(f\) 在以 \(a\) 为中心的区间 \(I=(a(1-\eta),a(1+\eta))\) 上满足 \(f\geqslant A\)。对 \(t\in I\) 与 \(n\in\mathbb N^*\)，假设给出 \(f(nt)\geqslant f(t)\geqslant A\)：故 \(f\geqslant A\) 在区间 \(nI=(na(1-\eta),na(1+\eta))\) 上成立。而区间 \(nI\) 最终会互相重叠：只要
    {: .zh }

    \[
    na(1+\eta)\geqslant(n+1)a(1-\eta)
    \iff n\geqslant\frac{1-\eta}{2\eta},
    \]

    les intervalles \(nI\) et \((n+1)I\) se chevauchent, et donc \(\bigcup_{n\geqslant N}nI\) contient le demi-axe \([Na(1-\eta),+\infty[\).
    {: .fr-exo }

    区间 \(nI\) 与 \((n+1)I\) 重叠，于是 \(\bigcup_{n\geqslant N}nI\) 包含半轴 \([Na(1-\eta),+\infty[\)。
    {: .zh }

    <strong>Si \(M=+\infty\) :</strong> soit \(A\in\mathbb R\). Il existe \(a>0\) avec \(f(a)>A+1\). Par continuité en \(a\), il existe \(\eta\in\,]0,1[\) tel que \(f(t)>A\) pour \(t\in I\). D'après ce qui précède, \(f(x)>A\) pour tout \(x\) assez grand. Donc \(f(x)\to+\infty\) en \(+\infty\).
    {: .fr-exo }

    <strong>若 \(M=+\infty\)：</strong>设 \(A\in\mathbb R\)。存在 \(a>0\) 使 \(f(a)>A+1\)。由 \(f\) 在 \(a\) 处连续，存在 \(\eta\in\,]0,1[\) 使 \(t\in I\) 时 \(f(t)>A\)。由上述讨论，当 \(x\) 充分大时 \(f(x)>A\)。故 \(x\to+\infty\) 时 \(f(x)\to+\infty\)。
    {: .zh }

    <strong>Si \(M<+\infty\) :</strong> soit \(\varepsilon>0\). Il existe \(a>0\) avec \(f(a)>M-\varepsilon\). Par continuité en \(a\), il existe \(\eta\in\,]0,1[\) tel que \(f(t)>M-2\varepsilon\) pour \(t\in I\). D'après ce qui précède, \(f(x)>M-2\varepsilon\) pour tout \(x\) assez grand. Donc \(\liminf_{x\to+\infty}f(x)\geqslant M-2\varepsilon\) pour tout \(\varepsilon>0\), soit \(\liminf_{+\infty}f\geqslant M\). Comme \(f\leqslant M\) partout par définition du sup, \(\limsup_{+\infty}f\leqslant M\) ; ainsi \(\lim_{+\infty}f=M\).
    {: .fr-exo }

    <strong>若 \(M<+\infty\)：</strong>设 \(\varepsilon>0\)。存在 \(a>0\) 使 \(f(a)>M-\varepsilon\)。由 \(f\) 在 \(a\) 处连续，存在 \(\eta\in\,]0,1[\) 使 \(t\in I\) 时 \(f(t)>M-2\varepsilon\)。由上述讨论，当 \(x\) 充分大时 \(f(x)>M-2\varepsilon\)。故对一切 \(\varepsilon>0\) 有 \(\liminf_{x\to+\infty}f(x)\geqslant M-2\varepsilon\)，即 \(\liminf_{+\infty}f\geqslant M\)。又由上确界的定义处处 \(f\leqslant M\)，故 \(\limsup_{+\infty}f\leqslant M\)；于是 \(\lim_{+\infty}f=M\)。
    {: .zh }

    Dans les deux cas, \(f\) admet une limite en \(+\infty\) (finie, égale à \(\sup f\), ou \(+\infty\)).
    {: .fr-exo }

    两种情形下 \(f\) 在 \(+\infty\) 处都有极限（有限且等于 \(\sup f\)，或为 \(+\infty\)）。
    {: .zh }

    <p class="cqfd">∎</p>

### Exercice 8 <span class="heading-zh">练习 8</span>

<p class="exo-type">Limites monotones　单调极限</p>

Soit \(f:[0,1]\to\mathbb R\) une fonction telle que \(f(0)<0\) et \(f(1)>0\), et telle qu'il existe une fonction \(g:[0,1]\to\mathbb R\) continue pour laquelle \(f+g\) est décroissante.
{: .fr-exo }

设 \(f:[0,1]\to\mathbb R\) 满足 \(f(0)<0\)、\(f(1)>0\)，并且存在连续函数 \(g:[0,1]\to\mathbb R\) 使 \(f+g\) 递减。
{: .zh }

Montrer que l'équation \(f(x)=0\) admet une solution dans l'intervalle \(]0,1[\).
{: .fr-exo }

证明方程 \(f(x)=0\) 在区间 \(]0,1[\) 内有解。
{: .zh }

!!! sol ""

    <strong>Solution.</strong> Posons \(h=f+g\), de sorte que \(h\) est décroissante et \(f=h-g\). Soit
    {: .fr-exo }

    <strong>解.</strong> 令 \(h=f+g\)，则 \(h\) 递减且 \(f=h-g\)。令
    {: .zh }

    \[
    A=\{x\in[0,1]:f(x)\geqslant0\},
    \]

    non vide car \(1\in A\) (en effet \(f(1)>0\)), et soit \(c=\inf A\).
    {: .fr-exo }

    它非空，因为 \(1\in A\)（事实上 \(f(1)>0\)）；令 \(c=\inf A\)。
    {: .zh }

    <strong>Étape 1 : \(c\in\,]0,1[\).</strong> <em>Si \(c=0\) :</em> soit \((x_n)\) une suite de \(A\) avec \(x_n\to0\). Pour tout \(n\), \(f(x_n)\geqslant0\), donc \(g(x_n)\leqslant h(x_n)\) ; comme \(h\) est décroissante et \(x_n\geqslant0\), on a \(h(x_n)\leqslant h(0)\), d'où \(g(x_n)\leqslant h(0)\). En passant à la limite : \(g(0)\leqslant h(0)\), c'est-à-dire \(f(0)\geqslant0\), ce qui contredit \(f(0)<0\).
    {: .fr-exo }

    <strong>第一步：\(c\in\,]0,1[\)。</strong><em>若 \(c=0\)：</em>取 \(A\) 中的数列 \((x_n)\) 使 \(x_n\to0\)。对每个 \(n\)，\(f(x_n)\geqslant0\)，故 \(g(x_n)\leqslant h(x_n)\)；又 \(h\) 递减且 \(x_n\geqslant0\)，故 \(h(x_n)\leqslant h(0)\)，从而 \(g(x_n)\leqslant h(0)\)。取极限得 \(g(0)\leqslant h(0)\)，即 \(f(0)\geqslant0\)，与 \(f(0)<0\) 矛盾。
    {: .zh }

    <em>Si \(c=1\) :</em> alors pour tout \(x<1\), \(x\notin A\), donc \(f(x)<0\). Avec \(x_n=1-\frac1n\) : \(g(x_n)>h(x_n)\geqslant h(1)\) (car \(h\) décroissante), d'où à la limite \(g(1)\geqslant h(1)\), c'est-à-dire \(f(1)\leqslant0\), ce qui contredit \(f(1)>0\). Donc \(c\in\,]0,1[\).
    {: .fr-exo }

    <em>若 \(c=1\)：</em>则对一切 \(x<1\) 有 \(x\notin A\)，故 \(f(x)<0\)。取 \(x_n=1-\frac1n\)：\(g(x_n)>h(x_n)\geqslant h(1)\)（因 \(h\) 递减），取极限得 \(g(1)\geqslant h(1)\)，即 \(f(1)\leqslant0\)，与 \(f(1)>0\) 矛盾。因此 \(c\in\,]0,1[\)。
    {: .zh }

    <strong>Étape 2 : \(f(c)=0\).</strong> <em>Montrons \(f(c)\geqslant0\).</em> Sinon \(f(c)<0\), donc \(c\notin A\). Soit \((x_n)\) une suite de \(A\) avec \(c<x_n<c+\frac1n\). Alors \(g(x_n)\leqslant h(x_n)\leqslant h(c)\) (car \(x_n>c\) et \(h\) décroissante), d'où à la limite \(g(c)\leqslant h(c)\), c'est-à-dire \(f(c)\geqslant0\) : contradiction.
    {: .fr-exo }

    <strong>第二步：\(f(c)=0\)。</strong><em>先证 \(f(c)\geqslant0\)。</em>否则 \(f(c)<0\)，即 \(c\notin A\)。取 \(A\) 中的数列 \((x_n)\) 使 \(c<x_n<c+\frac1n\)。则 \(g(x_n)\leqslant h(x_n)\leqslant h(c)\)（因 \(x_n>c\) 且 \(h\) 递减），取极限得 \(g(c)\leqslant h(c)\)，即 \(f(c)\geqslant0\)，矛盾。
    {: .zh }

    <em>Montrons \(f(c)\leqslant0\).</em> Pour \(x<c\), \(x\notin A\), donc \(f(x)<0\) et \(g(x)>h(x)\). Soit \((x_n)\) une suite avec \(x_n\to c\) et \(x_n<c\) ; alors \(g(x_n)>h(x_n)\geqslant h(c)\) (car \(x_n<c\) et \(h\) décroissante), d'où à la limite \(g(c)\geqslant h(c)\), c'est-à-dire \(f(c)\leqslant0\).
    {: .fr-exo }

    <em>再证 \(f(c)\leqslant0\)。</em>对 \(x<c\) 有 \(x\notin A\)，故 \(f(x)<0\)，\(g(x)>h(x)\)。取数列 \((x_n)\) 使 \(x_n\to c\) 且 \(x_n<c\)；则 \(g(x_n)>h(x_n)\geqslant h(c)\)（因 \(x_n<c\) 且 \(h\) 递减），取极限得 \(g(c)\geqslant h(c)\)，即 \(f(c)\leqslant0\)。
    {: .zh }

    Finalement \(f(c)=0\) avec \(c\in\,]0,1[\) : l'équation \(f(x)=0\) admet une solution dans \(]0,1[\).
    {: .fr-exo }

    最终 \(f(c)=0\) 且 \(c\in\,]0,1[\)：方程 \(f(x)=0\) 在 \(]0,1[\) 内有解。
    {: .zh }

    <p class="cqfd">∎</p>

!!! warning "Vocabulaire clé&nbsp;&nbsp;重点词汇<br><span class='zh-title'>第二部分（Exercices supplémentaires）核心术语</span>"

    - <strong>intervalle croissant</strong>：递增区间
    - <strong>dilater un intervalle</strong>：伸缩（放大）区间
    - <strong>recouvrement</strong>：覆盖
    - <strong>borne supérieure (supremum)</strong>：上确界
    - <strong>limite finie ou infinie</strong>：有限或无穷极限
    - <strong>minorée sur un intervalle</strong>：在区间上有下界
    - <strong>majorée</strong>：上有界
    - <strong>fonction monotone</strong>：单调函数

    - <strong>décroissante</strong>：递减的
    - <strong>en passant à la limite</strong>：取极限
    - <strong>contradiction</strong>：矛盾
    - <strong>intervalle non vide centré en \(0\)</strong>：以 \(0\) 为非空中心的区间
    - <strong>infimum (borne inférieure)</strong>：下确界
    - <strong>en déduire</strong>：由此推出
    - <strong>hypothèse</strong>：假设
    - <strong>conclure</strong>：得出结论
