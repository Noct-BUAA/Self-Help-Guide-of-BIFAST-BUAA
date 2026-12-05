---
title: TD5 数列等价解答
comments: true
---

# 第 5 次习题课　数列等价

<div class="lecture-hero">
<p class="lecture-hero__fr">TD n°5 — Équivalent de suite</p>
<p class="lecture-badge">ÉNONCÉ &amp; CORRIGÉ · 题目与参考解答</p>
<p class="lecture-hero__meta">中法对照讲义 · 由 LaTeX 源文件渲染</p>
</div>

!!! info "阅读说明"

    每段先列法语原文；其下缩进、带深蓝竖条的小字号段落为中文翻译。<strong>加粗</strong>为关键词，括号内为中文释义。

## Exercices à préparer <span class="heading-zh">课前准备练习</span>

### Exercice 1 <span class="heading-zh">练习 1</span>

<p class="exo-type">suites équivalentes　等价数列</p>

Trouver une suite simple équivalente à chacune des suites suivantes :
{: .fr-exo }

求下列各数列的一个简单的等价数列：
{: .zh }

1. \(\displaystyle x_n=\sqrt{n+1}-\sqrt{n-1}\)

2. \(\displaystyle x_n=\frac{1}{n-1}-\frac{1}{n+1}\)

3. \(\displaystyle x_n=n\sin\frac{1}{n^2}\)

4. \(\displaystyle x_n=n^{1/n}-1\)

5. \(\displaystyle x_n=\arctan(n+1)-\arctan n\)

6. \(\displaystyle x_n=\tan\left(\frac{\pi}{4}+\frac{1}{n}\right)-1\) (Si \(\theta\in\left]-\frac{\pi}{2},\frac{\pi}{2}\right[\), \(\tan(\theta+x)=\tan\theta+(\tan'\theta)\,x+o(x)\))

7. \(\displaystyle x_n=\left(\tan\left(\frac{\pi}{3}+\frac{1}{n}\right)\right)^{n}\)

8. \(\displaystyle x_n=\left(\tan\left(\frac{\pi}{4}+\frac{1}{n}\right)\right)^{\pi}-1\)

!!! sol ""

    <strong>1.</strong> <strong>Solution.</strong> Soit \(n\geqslant1\),
    {: .fr-exo }

    <strong>解.</strong> 设 \(n\geqslant1\)，
    {: .zh }

    \[
    x_n=\frac{(n+1)-(n-1)}{\sqrt{n+1}+\sqrt{n-1}}
    =\frac{2}{\sqrt{n+1}+\sqrt{n-1}}.
    \]

    Or
    {: .fr-exo }

    而
    {: .zh }

    \[
    \sqrt{n+1}+\sqrt{n-1}\sim2\sqrt{n}.
    \]

    Donc
    {: .fr-exo }

    因此
    {: .zh }

    \[
    \boxed{x_n\sim\frac{1}{\sqrt{n}}}.
    \]

!!! sol ""

    <strong>2.</strong> <strong>Solution.</strong> Soit \(n\geqslant2\),
    {: .fr-exo }

    <strong>解.</strong> 设 \(n\geqslant2\)，
    {: .zh }

    \[
    x_n=\frac{(n+1)-(n-1)}{(n-1)(n+1)}=\frac{2}{n^2-1}.
    \]

    Comme \(n^2-1\sim n^2\),
    {: .fr-exo }

    由于 \(n^2-1\sim n^2\)，
    {: .zh }

    \[
    \boxed{x_n\sim\frac{2}{n^2}}.
    \]

!!! sol ""

    <strong>3.</strong> <strong>Solution.</strong> On utilise \(\sin u\sim u\) lorsque \(u\to0\). Ici \(u=\frac{1}{n^2}\to0\), donc
    {: .fr-exo }

    <strong>解.</strong> 当 \(u\to0\) 时利用 \(\sin u\sim u\)。此处 \(u=\frac{1}{n^2}\to0\)，故
    {: .zh }

    \[
    \sin\frac{1}{n^2}\sim\frac{1}{n^2}.
    \]

    Ainsi,
    {: .fr-exo }

    于是
    {: .zh }

    \[
    \boxed{x_n\sim\frac{1}{n}}.
    \]

!!! sol ""

    <strong>4.</strong> <strong>Solution.</strong> On écrit pour \(n\in\mathbb{N}^*\)
    {: .fr-exo }

    <strong>解.</strong> 对 \(n\in\mathbb{N}^*\)，写成
    {: .zh }

    \[
    x_n=e^{\frac{\ln n}{n}}-1.
    \]

    Comme d'après le théorème des croissances comparées \(\frac{\ln n}{n}\to0\), et que pour \(x\to0\),
    {: .fr-exo }

    由增长比较定理 \(\frac{\ln n}{n}\to0\)，且当 \(x\to0\) 时
    {: .zh }

    \[
    e^x=1+x+o(x),
    \]

    on a
    {: .fr-exo }

    有
    {: .zh }

    \[
    \boxed{x_n\sim\frac{\ln n}{n}}.
    \]

!!! sol ""

    <strong>5.</strong> <strong>Solution.</strong> On a pour \(n\in\mathbb{N}\),
    {: .fr-exo }

    <strong>解.</strong> 对 \(n\in\mathbb{N}\)，有
    {: .zh }

    \[
    x_n=\arctan(n+1)-\arctan n=\int_n^{n+1}\frac{1}{x^2+1}\,dx
    \]

    Or \(\forall x\in[n,n+1]\)
    {: .fr-exo }

    而 \(\forall x\in[n,n+1]\)
    {: .zh }

    \[
    \frac{1}{(n+1)^2+1}\leqslant\frac{1}{x^2+1}\leqslant\frac{1}{n^2+1}
    \]

    Donc \(\forall n\in\mathbb{N}\)
    {: .fr-exo }

    因此 \(\forall n\in\mathbb{N}\)
    {: .zh }

    \[
    \frac{1}{(n+1)^2+1}\leqslant x_n\leqslant\frac{1}{n^2+1}.
    \]

    Comme \(\frac{1}{(n+1)^2+1}\sim\frac{1}{n^2+1}\sim\frac{1}{n^2}\), on a d'après le théorème de limite par encadrement
    {: .fr-exo }

    由于 \(\frac{1}{(n+1)^2+1}\sim\frac{1}{n^2+1}\sim\frac{1}{n^2}\)， 由夹逼定理得
    {: .zh }

    \[
    \boxed{x_n\sim\frac{1}{n^2}}.
    \]

!!! sol ""

    <strong>6.</strong> <strong>Solution.</strong> Pour \(\theta=\frac{\pi}{4}\), on a
    {: .fr-exo }

    <strong>解.</strong> 取 \(\theta=\frac{\pi}{4}\)，有
    {: .zh }

    \[
    \tan\theta=1
    \qquad\text{et}\qquad
    \tan'\theta=1+\tan^2\theta=1+1=2.
    \]

    Donc pour \(n\geqslant2\),
    {: .fr-exo }

    因此当 \(n\geqslant2\) 时，
    {: .zh }

    \[
    \tan\left(\frac{\pi}{4}+\frac{1}{n}\right)
    =1+\frac{2}{n}+o\left(\frac{1}{n}\right).
    \]

    Ainsi,
    {: .fr-exo }

    于是
    {: .zh }

    \[
    \boxed{x_n\sim\frac{2}{n}}.
    \]

!!! sol ""

    <strong>7.</strong> <strong>Solution.</strong> On a \(\tan\frac{\pi}{3}=\sqrt3\) et
    {: .fr-exo }

    <strong>解.</strong> 有 \(\tan\frac{\pi}{3}=\sqrt3\)，且
    {: .zh }

    \[
    \tan'\frac{\pi}{3}=1+\tan^2\frac{\pi}{3}=1+3=4.
    \]

    Donc pour \(n\geqslant2\)
    {: .fr-exo }

    因此当 \(n\geqslant2\) 时
    {: .zh }

    \[
    \tan\left(\frac{\pi}{3}+\frac{1}{n}\right)
    =\sqrt3+\frac{4}{n}+o\left(\frac{1}{n}\right)
    =\sqrt3\left(1+\frac{4}{\sqrt3\,n}+o\left(\frac{1}{n}\right)\right).
    \]

    Ainsi,
    {: .fr-exo }

    于是
    {: .zh }

    \[
    x_n=(\sqrt3)^n\left(1+\frac{4}{\sqrt3\,n}+o\left(\frac{1}{n}\right)\right)^n
    =(\sqrt3)^n\exp\left(n\ln\left(1+\frac{4}{\sqrt3\,n}+o\left(\frac{1}{n}\right)\right)\right).
    \]

    Or
    {: .fr-exo }

    而
    {: .zh }

    \[
    n\ln\left(1+\frac{4}{\sqrt3\,n}+o\left(\frac{1}{n}\right)\right)
    =\frac{4}{\sqrt3}+o(1).
    \]

    Par conséquent,
    {: .fr-exo }

    因此
    {: .zh }

    \[
    x_n=(\sqrt3)^n e^{4/\sqrt3}e^{o(1)}
    \]

    et finalement
    {: .fr-exo }

    最终
    {: .zh }

    \[
    \boxed{x_n\sim(\sqrt3)^n e^{4/\sqrt3}}.
    \]

!!! sol ""

    <strong>8.</strong> <strong>Solution.</strong> Pour \(n\geqslant2\)
    {: .fr-exo }

    <strong>解.</strong> 当 \(n\geqslant2\) 时
    {: .zh }

    \[
    \tan\left(\frac{\pi}{4}+\frac{1}{n}\right)
    =1+\frac{2}{n}+o\left(\frac{1}{n}\right).
    \]

    On utilise alors, pour \(u\to0\)
    {: .fr-exo }

    再利用当 \(u\to0\) 时的展开
    {: .zh }

    \[
    (1+u)^\pi=1+\pi u+o(u).
    \]

    Avec \(u=\frac{2}{n}+o\left(\frac{1}{n}\right)\), on obtient
    {: .fr-exo }

    取 \(u=\frac{2}{n}+o\left(\frac{1}{n}\right)\)，得
    {: .zh }

    \[
    \left(\tan\left(\frac{\pi}{4}+\frac{1}{n}\right)\right)^\pi
    =1+\frac{2\pi}{n}+o\left(\frac{1}{n}\right).
    \]

    Donc
    {: .fr-exo }

    因此
    {: .zh }

    \[
    \boxed{x_n\sim\frac{2\pi}{n}}.
    \]

### Exercice 2 <span class="heading-zh">练习 2</span>

<p class="exo-type">développement limité de logarithme　对数的渐近展开</p>

Trouver
{: .fr-exo }

求
{: .zh }

\[
\lim_{n\to+\infty}\left(1+\frac{1}{n}\right)^{n^2}e^{-n}.
\]

(On rappelle : \(\ln(1+x)=x-\frac{x^2}{2}+o\left(x^2\right)\))
{: .fr-exo }

（回忆：\(\ln(1+x)=x-\frac{x^2}{2}+o\left(x^2\right)\)。）
{: .zh }

!!! sol ""

    <strong>Solution.</strong> Soit pour \(n\in\mathbb{N}^*\)
    {: .fr-exo }

    <strong>解.</strong> 对 \(n\in\mathbb{N}^*\)，令
    {: .zh }

    \[
    u_n=\left(1+\frac{1}{n}\right)^{n^2}e^{-n}.
    \]

    Alors
    {: .fr-exo }

    则
    {: .zh }

    \[
    \ln u_n=n^2\ln\left(1+\frac{1}{n}\right)-n.
    \]

    Or
    {: .fr-exo }

    而
    {: .zh }

    \[
    \ln\left(1+\frac{1}{n}\right)=\frac{1}{n}-\frac{1}{2n^2}+o\left(\frac{1}{n^2}\right).
    \]

    Donc
    {: .fr-exo }

    因此
    {: .zh }

    \[
    \ln u_n=n-\frac{1}{2}-n+o(1)=-\frac{1}{2}+o(1).
    \]

    Ainsi, par continuité de l'exponentielle,
    {: .fr-exo }

    于是由指数函数的连续性，
    {: .zh }

    \[
    \boxed{\lim_{n\to+\infty}u_n=e^{-1/2}}.
    \]

### Exercice 3 <span class="heading-zh">练习 3</span>

<p class="exo-type">Moyenne de Cesàro　切萨罗平均</p>

Soit \((a_n)_{n\geqslant1}\) une suite complexe convergente de limite \(\ell\). Montrer que la suite \((b_n)_{n\geqslant1}\) définie par
{: .fr-exo }

设 \((a_n)_{n\geqslant1}\) 为收敛于 \(\ell\) 的复数列。证明由下式定义的数列 \((b_n)_{n\geqslant1}\)
{: .zh }

\[
\forall n\geqslant1,\qquad b_n=\frac{1}{n}\sum_{k=1}^{n}a_k
\]

converge vers \(\ell\).
{: .fr-exo }

收敛于 \(\ell\)。
{: .zh }

!!! sol ""

    <strong>Solution.</strong> Soit \(\varepsilon>0\). Comme la suite \((a_n)\) a pour limite \(\ell\), il existe \(N\in\mathbb{N}^*\) tel que, pour tout \(k\geqslant N\),
    {: .fr-exo }

    <strong>解.</strong> 设 \(\varepsilon>0\)。由于数列 \((a_n)\) 的极限为 \(\ell\)，存在 \(N\in\mathbb{N}^*\)，使得对任意 \(k\geqslant N\) 有
    {: .zh }

    \[
    |a_k-\ell|<\frac{\varepsilon}{2}.
    \]

    Pour \(n\geqslant N\), on écrit
    {: .fr-exo }

    当 \(n\geqslant N\) 时，写成
    {: .zh }

    \[
    b_n-\ell=\frac{1}{n}\sum_{k=1}^{n}(a_k-\ell)
    =\frac{1}{n}\sum_{k=1}^{N-1}(a_k-\ell)+\frac{1}{n}\sum_{k=N}^{n}(a_k-\ell).
    \]

    On passe à la valeur absolue, alors d'après l'inégalité triangulaire
    {: .fr-exo }

    取绝对值，由三角不等式得
    {: .zh }

    \[
    |b_n-\ell|\leqslant\frac{1}{n}\sum_{k=1}^{N-1}|a_k-\ell|
    +\frac{1}{n}\sum_{k=N}^{n}|a_k-\ell|.
    \]

    Le premier terme tend vers \(0\) quand \(n\to+\infty\) car \(N\) est fixé. Donc il existe \(N'\geqslant N\) tel que pour tout \(n\geqslant N'\),
    {: .fr-exo }

    由于 \(N\) 固定，第一项当 \(n\to+\infty\) 时趋于 \(0\)。因此存在 \(N'\geqslant N\)，使得对任意 \(n\geqslant N'\) 有
    {: .zh }

    \[
    \frac{1}{n}\sum_{k=1}^{N-1}|a_k-\ell|<\frac{\varepsilon}{2}.
    \]

    Ainsi, pour \(n\geqslant N'\),
    {: .fr-exo }

    于是当 \(n\geqslant N'\) 时，
    {: .zh }

    \[
    |b_n-\ell|<\frac{\varepsilon}{2}+\frac{n-N+1}{n}\cdot\frac{\varepsilon}{2}\leqslant\varepsilon
    \]

    Comme \(\varepsilon>0\) est arbitraire,
    {: .fr-exo }

    由于 \(\varepsilon>0\) 任意，
    {: .zh }

    \[
    \boxed{b_n\xrightarrow[n\to\infty]{}\ell}.
    \]

### Exercice 4 <span class="heading-zh">练习 4</span>

<p class="exo-type">Constante d'Euler γ　欧拉常数 Constante d'Euler \(\gamma\)</p>

<strong>1.</strong> Soient les suites
{: .fr-exo }

设数列
{: .zh }

\[
\begin{cases}
a_n=\sum\limits_{k=1}^{n-1}\dfrac{1}{k}-\ln n\\[10pt]
b_n=\sum\limits_{k=1}^{n}\dfrac{1}{k}-\ln n
\end{cases}
\]

Montrer que \((a_n)\) et \((b_n)\) convergent et qu'elles tendent vers la même limite. (C'est la <strong>constante d'Euler</strong> \(\gamma\).)
{: .fr-exo }

证明 \((a_n)\) 与 \((b_n)\) 收敛，且趋于同一极限。（这就是<strong>欧拉常数</strong> （constante d'Euler）\(\gamma\)。）
{: .zh }

!!! sol ""

    <strong>Solution.</strong> On a pour tout \(n\in\mathbb{N}^*\),
    {: .fr-exo }

    <strong>解.</strong> 对任意 \(n\in\mathbb{N}^*\)，有
    {: .zh }

    \[
    b_n-a_n=\frac{1}{n}\xrightarrow[n\to\infty]{}0.
    \]

    D'une part,
    {: .fr-exo }

    一方面，
    {: .zh }

    \[
    a_{n+1}-a_n=\frac{1}{n}-\ln\left(1+\frac{1}{n}\right).
    \]

    Or, pour tout \(x\in\,]-1,+\infty[\),
    {: .fr-exo }

    而对任意 \(x\in\,]-1,+\infty[\)，
    {: .zh }

    \[
    \ln(1+x)\leqslant x.
    \]

    Donc
    {: .fr-exo }

    因此
    {: .zh }

    \[
    a_{n+1}-a_n\geqslant0.
    \]

    Donc \((a_n)\) est croissante.
    {: .fr-exo }

    故 \((a_n)\) 递增。
    {: .zh }

    D'autre part,
    {: .fr-exo }

    另一方面，
    {: .zh }

    \[
    b_{n+1}-b_n=\frac{1}{n+1}+\ln\left(\frac{n}{1+n}\right)
    =\frac{1}{n+1}+\ln\left(1-\frac{1}{1+n}\right)\leqslant0.
    \]

    Donc
    {: .fr-exo }

    因此
    {: .zh }

    \[
    b_{n+1}\leqslant b_n.
    \]

    Ainsi \((b_n)\) est décroissante.
    {: .fr-exo }

    于是 \((b_n)\) 递减。
    {: .zh }

    Les deux suites \((a_n)\) et \((b_n)\) sont donc adjacentes. Elles convergent et ont la même limite :
    {: .fr-exo }

    因此数列 \((a_n)\) 与 \((b_n)\) 为相邻数列（suites adjacentes）。它们收敛且具有相同的极限：
    {: .zh }

    \[
    \boxed{\gamma=\lim_{n\to+\infty}a_n=\lim_{n\to+\infty}b_n}.
    \]

<strong>2.</strong> En déduire
{: .fr-exo }

由此推出
{: .zh }

\[
\lim_{n\to+\infty}\left(\sin\frac{\pi}{n+1}+\sin\frac{\pi}{n+2}
+\cdots+\sin\frac{\pi}{2n}\right)
\]

!!! sol ""

    <strong>Solution.</strong> Pour tout \(n\in\mathbb{N}^*\), soit
    {: .fr-exo }

    <strong>解.</strong> 对任意 \(n\in\mathbb{N}^*\)，令
    {: .zh }

    \[
    S_n=\sum_{k=1}^{n}\sin\frac{\pi}{n+k}.
    \]

    Comme d'après le TD précédent (voir correction ex 1.4) \(\forall x\geqslant0, x-\frac{x^3}{6}\leqslant\sin x\leqslant x\), on a pour \(1\leqslant k\leqslant n\),
    {: .fr-exo }

    由上节习题课（见习题 1.4 的解答）\(\forall x\geqslant0, x-\frac{x^3}{6}\leqslant\sin x\leqslant x\)，故对 \(1\leqslant k\leqslant n\) 有
    {: .zh }

    \[
    \left|\sin\frac{\pi}{n+k}-\frac{\pi}{n+k}\right|
    \leqslant\frac{\pi^3}{6(n+k)^3}\leqslant\frac{\pi^3}{6n^3}.
    \]

    Donc d'après l'inégalité triangulaire
    {: .fr-exo }

    因此由三角不等式
    {: .zh }

    \[
    \left|S_n-\pi\sum_{k=1}^{n}\frac{1}{n+k}\right|
    \leqslant\sum_{k=1}^{n}\left|\sin\frac{\pi}{n+k}-\frac{\pi}{n+k}\right|
    \leqslant\frac{\pi^3}{6n^2}.
    \]

    Or d'après la question précédente,
    {: .fr-exo }

    而由前一问，
    {: .zh }

    \[
    \sum_{k=1}^{n}\frac{1}{k}=\ln n+\gamma+o(1).
    \]

    Donc
    {: .fr-exo }

    因此
    {: .zh }

    \[
    \sum_{k=1}^{n}\frac{1}{n+k}=\sum_{k=n+1}^{2n}\frac{1}{k}
    =\sum_{k=1}^{2n}\frac{1}{k}-\sum_{k=1}^{n}\frac{1}{k}
    =\ln(2n)+\gamma+o(1)-(\ln n+\gamma+o(1))
    =\ln2+o(1).
    \]

    Ainsi,
    {: .fr-exo }

    于是
    {: .zh }

    \[
    S_n\xrightarrow[n\to\infty]{}\pi\ln2.
    \]

    Finalement,
    {: .fr-exo }

    最终
    {: .zh }

    \[
    \boxed{\lim_{n\to+\infty}\left(\sin\frac{\pi}{n+1}+\sin\frac{\pi}{n+2}
    +\cdots+\sin\frac{\pi}{2n}\right)=\pi\ln2}.
    \]

### Exercice 5 <span class="heading-zh">练习 5</span>

<p class="exo-type">vitesse de convergence　收敛速度</p>

Soit \((u_n)\) la suite telle que \(u_0>0\) et pour tout \(n\in\mathbb{N}\), \(u_{n+1}=\arctan u_n\).
{: .fr-exo }

设 \((u_n)\) 是由 \(u_0>0\) 以及 \(\forall n\in\mathbb{N}\)、 \(u_{n+1}=\arctan u_n\) 确定的数列。
{: .zh }

<strong>1.</strong> Trouver la limite de cette suite.
{: .fr-exo }

求该数列的极限。
{: .zh }

!!! sol ""

    <strong>Solution.</strong> Comme \(u_0>0\) et que \(\arctan x>0\) pour \(x>0\), on montre par récurrence sur \(n\in\mathbb{N}\) que \(u_n>0\) pour tout \(n\in\mathbb{N}\).
    {: .fr-exo }

    <strong>解.</strong> 由于 \(u_0>0\)，且当 \(x>0\) 时 \(\arctan x>0\)，由对 \(n\in\mathbb{N}\) 的归纳法可得：对任意 \(n\in\mathbb{N}\)，\(u_n>0\)。
    {: .zh }

    De plus, si on pose pour tout \(x\in\mathbb{R}\), \(f(x)=\arctan x-x\), on a
    {: .fr-exo }

    此外，若对任意 \(x\in\mathbb{R}\) 令 \(f(x)=\arctan x-x\)，则
    {: .zh }

    \[
    f'(x)=-\frac{x^2}{1+x^2}\leqslant0.
    \]

    Donc pour tout \(x\geqslant0\), \(f(x)\leqslant0\) c'est-à-dire
    {: .fr-exo }

    因此对任意 \(x\geqslant0\)，\(f(x)\leqslant0\)，即
    {: .zh }

    \[
    \arctan x\leqslant x.
    \]

    Donc
    {: .fr-exo }

    因此
    {: .zh }

    \[
    u_{n+1}=\arctan u_n\leqslant u_n.
    \]

    La suite \((u_n)\) est donc décroissante et minorée par \(0\). D'après le théorème de la limite monotone elle converge vers un réel \(\ell\geqslant0\). En passant à la limite dans
    {: .fr-exo }

    因此数列 \((u_n)\) 递减且以 \(0\) 为下界。由单调极限定理，它收敛于某实数 \(\ell\geqslant0\)。在等式
    {: .zh }

    \[
    u_{n+1}=\arctan u_n,
    \]

    on obtient
    {: .fr-exo }

    中取极限，得
    {: .zh }

    \[
    \ell=\arctan\ell.
    \]

    La seule solution réelle de cette équation est \(\ell=0\). Donc
    {: .fr-exo }

    该方程的唯一实解为 \(\ell=0\)。因此
    {: .zh }

    \[
    \boxed{\lim_{n\to+\infty}u_n=0}.
    \]

<strong>2.</strong> Trouver un équivalent de cette suite. (On rappelle : \(\arctan x=x-\frac{x^3}{3}+o(x^3)\).) (On pourra chercher \(\alpha\in\mathbb{R}\) tel que la suite \((u_{n+1}^{\alpha}-u_n^{\alpha})\) ait une limite finie non nulle, puis utiliser une <strong>moyenne de Cesàro</strong>.)
{: .fr-exo }

求该数列的等价量。（回忆：\(\arctan x=x-\frac{x^3}{3}+o(x^3)\)。） （可寻找 \(\alpha\in\mathbb{R}\)，使数列 \((u_{n+1}^{\alpha}-u_n^{\alpha})\) 有有限非零极限，然后利用 <strong>切萨罗平均</strong>（moyenne de Cesàro）。）
{: .zh }

!!! sol ""

    <strong>Solution.</strong> D'après le développement limité de \(\arctan\),
    {: .fr-exo }

    <strong>解.</strong> 由 \(\arctan\) 的渐近展开，
    {: .zh }

    \[
    u_{n+1}=u_n-\frac{u_n^3}{3}+o(u_n^3).
    \]

    On cherche \(\alpha\) tel que \(u_{n+1}^{\alpha}-u_n^{\alpha}\) ait une limite finie non nulle. Pour \(\alpha\in\mathbb{R}\),
    {: .fr-exo }

    寻找 \(\alpha\)，使 \(u_{n+1}^{\alpha}-u_n^{\alpha}\) 有有限非零极限。对 \(\alpha\in\mathbb{R}\)，
    {: .zh }

    \[
    u_{n+1}^{\alpha}=u_n^{\alpha}\left(1-\frac{u_n^2}{3}+o(u_n^2)\right)^{\alpha}
    =u_n^{\alpha}-\frac{\alpha}{3}u_n^{\alpha+2}+o(u_n^{\alpha+2}).
    \]

    Donc
    {: .fr-exo }

    因此
    {: .zh }

    \[
    u_{n+1}^{\alpha}-u_n^{\alpha}\sim-\frac{\alpha}{3}u_n^{\alpha+2}.
    \]

    Pour obtenir une limite finie non nulle, il faut \(\alpha+2=0\), donc
    {: .fr-exo }

    要得到有限非零极限，须 \(\alpha+2=0\)，故
    {: .zh }

    \[
    \boxed{\alpha=-2}.
    \]

    On a alors
    {: .fr-exo }

    此时
    {: .zh }

    \[
    u_{n+1}^{-2}-u_n^{-2}\xrightarrow[n\to\infty]{}\frac{2}{3}.
    \]

    Par le lemme de Cesàro appliqué à la suite \((u_{n+1}^{-2}-u_n^{-2})\),
    {: .fr-exo }

    对数列 \((u_{n+1}^{-2}-u_n^{-2})\) 应用切萨罗引理，
    {: .zh }

    \[
    \frac{u_n^{-2}-u_0^{-2}}{n}\xrightarrow[n\to\infty]{}\frac{2}{3}.
    \]

    Donc
    {: .fr-exo }

    因此
    {: .zh }

    \[
    u_n^{-2}\sim\frac{2n}{3},
    \]

    et par conséquent
    {: .fr-exo }

    从而
    {: .zh }

    \[
    \boxed{u_n\sim\sqrt{\frac{3}{2n}}}.
    \]

!!! warning "Vocabulaire clé&nbsp;&nbsp;重点词汇<br><span class='zh-title'>第一部分（Exercices à préparer）核心术语</span>"

    - <strong>suite équivalente</strong>：等价数列
    - <strong>équivalent à</strong>：与……等价（记作 \(\sim\)）
    - <strong>quantité conjuguée</strong>：共轭量（有理化因子）
    - <strong>quotient d'équivalents</strong>：等价量的商
    - <strong>produit d'équivalents</strong>：等价量的积
    - <strong>développement limité (DL)</strong>：渐近展开
    - <strong>au voisinage de \(0\)</strong>：在 \(0\) 附近
    - <strong>\(o(x^n)\)</strong>：\(x^n\) 的高阶无穷小
    - <strong>théorème des croissances comparées</strong>：增长比较定理
    - <strong>théorème de limite par encadrement</strong>：夹逼定理
    - <strong>moyenne de Cesàro</strong>：切萨罗平均
    - <strong>théorème de la limite monotone</strong>：单调极限定理
    - <strong>suite adjacente</strong>：相邻数列
    - <strong>constante d'Euler \(\gamma\)</strong>：欧拉常数 \(\gamma\)
    - <strong>série harmonique</strong>：调和级数
    - <strong>suite croissante / décroissante</strong>：递增 / 递减数列
    - <strong>suite majorée / minorée</strong>：有上界 / 有下界的数列
    - <strong>suite complexe</strong>：复数列
    - <strong>inégalité triangulaire</strong>：三角不等式
    - <strong>on pose</strong>：令
    - <strong>d'une part … d'autre part</strong>：一方面……另一方面
    - <strong>en déduire</strong>：由此推出
    - <strong>passer à la limite</strong>：取极限
    - <strong>par continuité de</strong>：由……的连续性
    - <strong>par conséquent</strong>：因此
    - <strong>finalement</strong>：最终

## Exercices supplémentaires <span class="heading-zh">补充练习</span>

### Exercice 6 <span class="heading-zh">练习 6</span>

<p class="exo-type">inverses de binômes de Newton　牛顿二项式系数的倒数</p>

Soit pour \(n\geqslant1\), \(a_n=\displaystyle\sum_{k=0}^{n}\binom{n}{k}^{-1}\). Montrer que \(\lim\limits_{n\to+\infty}a_n=2\). (On pourra commencer par montrer que \(k\mapsto\binom{n}{k}\) est croissante pour \(k\leqslant n/2\).)
{: .fr-exo }

设 \(n\geqslant1\) 时 \(\displaystyle a_n=\sum_{k=0}^{n}\binom{n}{k}^{-1}\)。 证明 \(\lim\limits_{n\to+\infty}a_n=2\)。（可先证明 \(k\mapsto\binom{n}{k}\) 在 \(k\leqslant n/2\) 时递增。）
{: .zh }

!!! sol ""

    <strong>Solution.</strong> On isole les termes extrêmes :
    {: .fr-exo }

    <strong>解.</strong> 分离出首末两项：
    {: .zh }

    \[
    a_n=\binom{n}{0}^{-1}+\binom{n}{n}^{-1}+\sum_{k=1}^{n-1}\binom{n}{k}^{-1}
    =2+\sum_{k=1}^{n-1}\binom{n}{k}^{-1}.
    \]

    Donc pour \(n\geqslant4\),
    {: .fr-exo }

    因此当 \(n\geqslant4\) 时，
    {: .zh }

    \[
    2\leqslant a_n\leqslant2+2\binom{n}{1}^{-1}+\sum_{k=2}^{n-2}\binom{n}{k}^{-1}.
    \]

    Or pour \(0\leqslant k\leqslant n\) on a
    {: .fr-exo }

    而对 \(0\leqslant k\leqslant n\)，有
    {: .zh }

    \[
    \binom{n}{k+1}\geqslant\binom{n}{k}
    \iff\frac{n!}{(k+1)!(n-k-1)!}\geqslant\frac{n!}{k!(n-k)!}
    \iff n-k\geqslant k+1\iff2k\leqslant n-1
    \]

    en d'autres termes, \(k\mapsto\binom{n}{k}\) est croissante pour \(k\leqslant n/2\) et par symétrie par rapport à \(n/2\), on a, pour tout \(2\leqslant k\leqslant n-2\),
    {: .fr-exo }

    换言之，\(k\mapsto\binom{n}{k}\) 在 \(k\leqslant n/2\) 时递增；又由关于 \(n/2\) 的对称性，对任意 \(2\leqslant k\leqslant n-2\) 有
    {: .zh }

    \[
    \binom{n}{k}\geqslant\binom{n}{2}=\frac{n(n-1)}{2}.
    \]

    Donc
    {: .fr-exo }

    因此
    {: .zh }

    \[
    0\leqslant\sum_{k=2}^{n-2}\binom{n}{k}^{-1}
    \leqslant(n-3)\frac{2}{n(n-1)}\xrightarrow[n\to\infty]{}0.
    \]

    Par conséquent, d'après le théorème de limite par encadrement
    {: .fr-exo }

    于是由夹逼定理
    {: .zh }

    \[
    \boxed{\lim_{n\to+\infty}a_n=2}.
    \]

### Exercice 7 <span class="heading-zh">练习 7</span>

<p class="exo-type">suite majorée　有上界的数列</p>

Soit \((a_n)\) une suite majorée telle que pour tout \(n\in\mathbb{N}^*\), \(a_{n+1}-a_n>-\frac{1}{n^2}\). Montrer que \((a_n)\) converge. (On pourra utiliser le fait que la suite \(\left(\sum\limits_{k=1}^{n}\frac{1}{k^2}\right)\) est convergente.)
{: .fr-exo }

设 \((a_n)\) 为有上界的数列，且对任意 \(n\in\mathbb{N}^*\)， \(a_{n+1}-a_n>-\frac{1}{n^2}\)。证明 \((a_n)\) 收敛。（可利用数列 \(\left(\sum\limits_{k=1}^{n}\frac{1}{k^2}\right)\) 收敛这一事实。）
{: .zh }

!!! sol ""

    <strong>Solution.</strong> Soit
    {: .fr-exo }

    <strong>解.</strong> 令
    {: .zh }

    \[
    S_n=\sum_{k=1}^{n}\frac{1}{k^2},\qquad S_0=0.
    \]

    La suite \((S_n)\) est croissante et convergente; on note \(S\) sa limite.
    {: .fr-exo }

    数列 \((S_n)\) 递增且收敛；记其极限为 \(S\)。
    {: .zh }

    Définissons
    {: .fr-exo }

    定义
    {: .zh }

    \[
    c_n=a_n+S_{n-1}\qquad(n\geqslant1).
    \]

    Alors
    {: .fr-exo }

    则
    {: .zh }

    \[
    c_{n+1}-c_n=a_{n+1}-a_n+\frac{1}{n^2}>0.
    \]

    Donc \((c_n)\) est croissante.
    {: .fr-exo }

    因此 \((c_n)\) 递增。
    {: .zh }

    Comme \((a_n)\) est majorée par un réel \(M\) et que \(S_{n-1}\leqslant S\), on a pour tout \(n\in\mathbb{N}^*\)
    {: .fr-exo }

    由于 \((a_n)\) 以实数 \(M\) 为上界，且 \(S_{n-1}\leqslant S\)，故对任意 \(n\in\mathbb{N}^*\) 有
    {: .zh }

    \[
    c_n=a_n+S_{n-1}\leqslant M+S.
    \]

    Ainsi \((c_n)\) croissante et majorée converge d'après le théorème de limite monotone.
    {: .fr-exo }

    于是 \((c_n)\) 递增且有上界，由单调极限定理收敛。
    {: .zh }

    Or
    {: .fr-exo }

    而
    {: .zh }

    \[
    a_n=c_n-S_{n-1}.
    \]

    Comme \((c_n)\) et \((S_{n-1})\) convergent, on en déduit que \((a_n)\) converge.
    {: .fr-exo }

    由于 \((c_n)\) 与 \((S_{n-1})\) 收敛，推出 \((a_n)\) 收敛。
    {: .zh }

### Exercice 8 <span class="heading-zh">练习 8</span>

<p class="exo-type">limites de produits　乘积的极限</p>

Trouver
{: .fr-exo }

求
{: .zh }

\[
\textbf{1.}\quad \lim_{n\to+\infty}\prod_{k=1}^{n}\left(1+\frac{k^2}{cn^3}\right)
\quad\text{où }c>0.
\]

\[
\textbf{2.}\quad \lim_{n\to+\infty}\prod_{k=1}^{n}\left(1-\frac{k^2}{cn^3}\right)
\quad\text{où }c>1.
\]

!!! sol ""

    <strong>Solution.</strong> Posons pour tout \(n\in\mathbb{N}^*\)
    {: .fr-exo }

    <strong>解.</strong> 对任意 \(n\in\mathbb{N}^*\)，令
    {: .zh }

    \[
    u_n=\prod_{k=1}^{n}\left(1+\frac{k^2}{cn^3}\right).
    \]

    Alors \(u_n>0\) pour tout \(n\in\mathbb{N}^*\) et
    {: .fr-exo }

    则对任意 \(n\in\mathbb{N}^*\) 有 \(u_n>0\)，且
    {: .zh }

    \[
    \ln u_n=\sum_{k=1}^{n}\ln\left(1+\frac{k^2}{cn^3}\right).
    \]

    Comme
    {: .fr-exo }

    由于
    {: .zh }

    \[
    0\leqslant\frac{k^2}{cn^3}\leqslant\frac{1}{cn}\xrightarrow[n\to\infty]{}0,
    \]

    d'après le théorème de limite par encadrement on peut utiliser
    {: .fr-exo }

    由夹逼定理，可以使用
    {: .zh }

    \[
    \ln(1+x)=x+o(x).
    \]

    Donc
    {: .fr-exo }

    因此
    {: .zh }

    \[
    \ln u_n=\sum_{k=1}^{n}\frac{k^2}{cn^3}
    +o\left(\sum_{k=1}^{n}\frac{k^2}{cn^3}\right).
    \]

    Or
    {: .fr-exo }

    而
    {: .zh }

    \[
    \sum_{k=1}^{n}k^2=\frac{n(n+1)(2n+1)}{6}\sim\frac{n^3}{3}.
    \]

    Donc
    {: .fr-exo }

    因此
    {: .zh }

    \[
    \ln u_n=\frac{1}{3c}+o(1).
    \]

    Par continuité de l'exponentielle,
    {: .fr-exo }

    由指数函数的连续性，
    {: .zh }

    \[
    \boxed{\lim_{n\to+\infty}\prod_{k=1}^{n}\left(1+\frac{k^2}{cn^3}\right)
    =e^{\frac{1}{3c}}}.
    \]

!!! sol ""

    <strong>Solution.</strong> Posons pour tout \(n\in\mathbb{N}^*\)
    {: .fr-exo }

    <strong>解.</strong> 对任意 \(n\in\mathbb{N}^*\)，令
    {: .zh }

    \[
    v_n=\prod_{k=1}^{n}\left(1-\frac{k^2}{cn^3}\right).
    \]

    Pour \(n\in\mathbb{N}^*\) comme \(k\leqslant n\) et \(c>1\), on a \(\frac{k^2}{n^3}\leqslant1\) et \(\frac{1}{c}<1\), donc
    {: .fr-exo }

    对 \(n\in\mathbb{N}^*\)，由于 \(k\leqslant n\) 且 \(c>1\)，有 \(\frac{k^2}{n^3}\leqslant1\) 且 \(\frac{1}{c}<1\)，故
    {: .zh }

    \[
    0<\frac{k^2}{cn^3}\leqslant\frac{1}{c}<1,
    \]

    donc les logarithmes sont bien définis. On a
    {: .fr-exo }

    因此对数有良好定义。有
    {: .zh }

    \[
    \ln v_n=\sum_{k=1}^{n}\ln\left(1-\frac{k^2}{cn^3}\right).
    \]

    Comme, de plus \(\frac{k^2}{cn^3}\leqslant\frac{1}{cn}\xrightarrow[n\to\infty]{}0\), d'après le théorème de limite par encadrement on peut utiliser
    {: .fr-exo }

    此外，由于 \(\frac{k^2}{cn^3}\leqslant\frac{1}{cn}\xrightarrow[n\to\infty]{}0\)， 由夹逼定理可以使用
    {: .zh }

    \[
    \ln(1-x)=-x+o(x)\qquad(x\to0),
    \]

    et on obtient
    {: .fr-exo }

    于是得到
    {: .zh }

    \[
    \ln v_n=-\sum_{k=1}^{n}\frac{k^2}{cn^3}
    +o\left(\sum_{k=1}^{n}\frac{k^2}{cn^3}\right).
    \]

    Comme
    {: .fr-exo }

    由于
    {: .zh }

    \[
    \sum_{k=1}^{n}k^2\sim\frac{n^3}{3}
    \]

    on a
    {: .fr-exo }

    有
    {: .zh }

    \[
    \sum_{k=1}^{n}\frac{k^2}{cn^3}\xrightarrow[n\to\infty]{}\frac{1}{3c}.
    \]

    Donc
    {: .fr-exo }

    因此
    {: .zh }

    \[
    \ln v_n\xrightarrow[n\to\infty]{}-\frac{1}{3c}.
    \]

    Par continuité de l'exponentielle,
    {: .fr-exo }

    由指数函数的连续性，
    {: .zh }

    \[
    \boxed{\lim_{n\to+\infty}\prod_{k=1}^{n}\left(1-\frac{k^2}{cn^3}\right)
    =e^{-\frac{1}{3c}}}.
    \]

!!! warning "Vocabulaire clé&nbsp;&nbsp;重点词汇<br><span class='zh-title'>第二部分（Exercices supplémentaires）核心术语</span>"

    - <strong>vitesse de convergence</strong>：收敛速度
    - <strong>suite définie par récurrence</strong>：递推定义的数列
    - <strong>inverse</strong>：倒数
    - <strong>coefficient binomial</strong>：二项式系数
    - <strong>binôme de Newton</strong>：牛顿二项式
    - <strong>par symétrie</strong>：由对称性
    - <strong>terme extrême</strong>：首末项
    - <strong>on isole</strong>：分离出
    - <strong>produit</strong>：乘积
    - <strong>facteur</strong>：因子
    - <strong>bien défini</strong>：有良好定义的
    - <strong>logarithme</strong>：对数
    - <strong>suite majorée</strong>：有上界的数列
    - <strong>on minore / on majore</strong>：给出下界 / 上界
    - <strong>par suite</strong>：从而
    - <strong>en déduire</strong>：由此推出
