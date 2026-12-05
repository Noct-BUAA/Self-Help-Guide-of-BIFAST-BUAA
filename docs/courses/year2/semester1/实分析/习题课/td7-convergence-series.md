---
title: TD7 级数收敛解答
comments: true
---

# 第 7 次习题课　级数收敛

<div class="lecture-hero">
<p class="lecture-hero__fr">TD n°7 — Convergence de séries</p>
<p class="lecture-badge">ÉNONCÉ &amp; CORRIGÉ · 题目与参考解答</p>
<p class="lecture-hero__meta">中法对照讲义 · 由 LaTeX 源文件渲染</p>
</div>

!!! info "阅读说明"

    每段先列法语原文；其下缩进、带深蓝竖条的小字号段落为中文翻译。<strong>加粗</strong>为关键词，括号内为中文释义。

## Exercices à préparer <span class="heading-zh">课前准备练习</span>

### Exercice 1 <span class="heading-zh">练习 1</span>

<p class="exo-type">Critère de Riemann　黎曼判别法</p>

Soit \(\beta>1\). Montrer que \(\sum\frac{\ln n}{n^{\beta}}\) converge. On pourra utiliser le critère de Riemann.
{: .fr-exo }

设 \(\beta>1\)。证明 \(\sum\frac{\ln n}{n^{\beta}}\) 收敛。可借助黎曼判别法。
{: .zh }

!!! sol ""

    <strong>Solution.</strong> Soit \(\gamma\) tel que \(1<\gamma<\beta\). Alors
    {: .fr-exo }

    <strong>解.</strong> 取 \(\gamma\) 使 \(1<\gamma<\beta\)。则
    {: .zh }

    \[
    \frac{\ln n}{n^{\beta}}=\frac{1}{n^{\gamma}}\cdot\frac{\ln n}{n^{\beta-\gamma}}
    =o\left(\frac{1}{n^{\gamma}}\right),
    \]

    car \(\frac{\ln n}{n^{\beta-\gamma}}\to0\) par croissances comparées, puisque \(\beta-\gamma>0\).
    {: .fr-exo }

    因为由增长比较 \(\frac{\ln n}{n^{\beta-\gamma}}\to0\)，其中 \(\beta-\gamma>0\)。
    {: .zh }

    Or la série de Riemann \(\sum\frac{1}{n^{\gamma}}\) converge car \(\gamma>1\). Par comparaison de séries à termes positifs, la série
    {: .fr-exo }

    而黎曼级数 \(\sum\frac{1}{n^{\gamma}}\) 因 \(\gamma>1\) 而收敛。由正项级数的比较， 级数
    {: .zh }

    \[
    \boxed{\sum\frac{\ln n}{n^{\beta}}\ \text{converge}}.
    \]

### Exercice 2 <span class="heading-zh">练习 2</span>

<p class="exo-type">Équivalents　等价量</p>

<strong>1.</strong> Pour les séries suivantes, donner un équivalent du reste si elle converge, de la somme partielle si elle diverge.
{: .fr-exo }

对下列级数，若收敛给出余项的等价量，若发散给出部分和的等价量。
{: .zh }

\[
\text{(a)}\ \sum\frac{1}{n},\quad
\text{(b)}\ \sum\frac{1}{n^2},\quad
\text{(c)}\ \sum\frac{1}{n^3},\quad
\text{(d)}\ \sum\frac{1}{\sqrt n},\quad
\text{(e)}\ \sum\frac{1}{2^n},\quad
\text{(f)}\ \sum\frac{1}{n\ln n}.
\]

!!! sol ""

    <strong>Solution.</strong> On note \(S_n\) la somme partielle et \(R_n\) le reste lorsque la série converge.
    {: .fr-exo }

    <strong>解.</strong> 记 \(S_n\) 为部分和；当级数收敛时，记 \(R_n\) 为余项。
    {: .zh }

    <strong>(a)</strong> \(\displaystyle\sum_{n\geqslant1}\frac{1}{n}\)
    {: .fr-exo }

    <strong>(a)</strong> \(\displaystyle\sum_{n\geqslant1}\frac{1}{n}\)
    {: .zh }

    Puisque la fonction \(x\mapsto\frac{1}{x}\) est continue et décroissante sur \(]0,+\infty[\), on sait que la série \(\sum_{n\geqslant1}\frac{1}{n}\) a même nature que la suite \(\left(\int_1^n\frac{dt}{t}\right)_{n\geqslant1}\) par comparaison série-intégrale. Or :
    {: .fr-exo }

    由于函数 \(x\mapsto\frac{1}{x}\) 在 \(]0,+\infty[\) 上连续且递减，由级数–积分比较， 级数 \(\sum_{n\geqslant1}\frac{1}{n}\) 与数列 \(\left(\int_1^n\frac{dt}{t}\right)_{n\geqslant1}\) 同性质。而
    {: .zh }

    \[
    \lim_{n\to+\infty}\int_1^n\frac{dt}{t}=\lim_{n\to+\infty}[\ln(t)]_1^n
    =\lim_{n\to+\infty}\ln(n)=+\infty.
    \]

    Par conséquent, \(\sum_{n\geqslant1}\frac{1}{n}\) diverge vers \(+\infty\). Plus précisément, on a :
    {: .fr-exo }

    因此 \(\sum_{n\geqslant1}\frac{1}{n}\) 发散到 \(+\infty\)。更精确地，有
    {: .zh }

    \[
    \forall k\geqslant1,\qquad
    \frac{1}{k+1}=\int_k^{k+1}\frac{dt}{k+1}\leqslant\int_k^{k+1}\frac{dt}{t}
    \leqslant\int_k^{k+1}\frac{dt}{k}=\frac{1}{k}.
    \]

    Donc, pour tout \(n\) suffisamment grand :
    {: .fr-exo }

    因此，对一切充分大的 \(n\)：
    {: .zh }

    \[
    \sum_{k=1}^{n}\frac{1}{k}\geqslant\sum_{k=1}^{n}\int_k^{k+1}\frac{dt}{t}
    =\int_1^{n+1}\frac{dt}{t}=[\ln(t)]_1^{n+1}=\ln(n+1)
    \]

    et
    {: .fr-exo }

    且
    {: .zh }

    \[
    \sum_{k=1}^{n}\frac{1}{k}=1+\sum_{k=1}^{n-1}\frac{1}{k+1}
    \leqslant1+\sum_{k=1}^{n-1}\int_k^{k+1}\frac{dt}{t}
    =1+\int_1^n\frac{dt}{t}=1+[\ln(t)]_1^n=1+\ln(n).
    \]

    Donc :
    {: .fr-exo }

    因此：
    {: .zh }

    \[
    1+\frac{\ln\left(1+\frac{1}{n}\right)}{\ln(n)}
    =\frac{\ln(n+1)}{\ln(n)}
    \leqslant\frac{\sum_{k=1}^{n}\frac{1}{k}}{\ln(n)}
    \leqslant\frac{1+\ln(n)}{\ln(n)}
    =\frac{1}{\ln(n)}+1.
    \]

    D'après le théorème de limite par encadrement, on en déduit que :
    {: .fr-exo }

    由夹逼定理，推出：
    {: .zh }

    \[
    \lim_{n\to+\infty}\frac{\sum_{k=1}^{n}\frac{1}{k}}{\ln(n)}=1
    \qquad\text{donc}\qquad
    \boxed{S_n=\sum_{k=1}^{n}\frac{1}{k}\sim_{n\to+\infty}\ln(n)}.
    \]

    On a trouvé un équivalent de la somme partielle de la série divergente \(\sum_{n\geqslant1}\frac{1}{n}\) par comparaison série-intégrale. En particulier, la vitesse de divergence de \(\sum_{n\geqslant1}\frac{1}{n}\) quand \(n\to+\infty\) est de l'ordre de \(\ln(n)\).
    {: .fr-exo }

    我们通过级数–积分比较，得到了发散级数 \(\sum_{n\geqslant1}\frac{1}{n}\) 部分和的等价量。特别地，\(\sum_{n\geqslant1}\frac{1}{n}\) 当 \(n\to+\infty\) 时的发散速度是 \(\ln(n)\) 量级。
    {: .zh }

    <strong>(b)</strong> \(\displaystyle\sum_{n\geqslant1}\frac{1}{n^2}\)
    {: .fr-exo }

    <strong>(b)</strong> \(\displaystyle\sum_{n\geqslant1}\frac{1}{n^2}\)
    {: .zh }

    Puisque la fonction \(x\mapsto\frac{1}{x^2}\) est continue et décroissante sur \(]0,+\infty[\), on sait que la série \(\sum_{n\geqslant1}\frac{1}{n^2}\) a même nature que la suite \(\left(\int_1^n\frac{dt}{t^2}\right)_{n\geqslant1}\) par comparaison série-intégrale. Or :
    {: .fr-exo }

    由于函数 \(x\mapsto\frac{1}{x^2}\) 在 \(]0,+\infty[\) 上连续且递减，由级数–积分比较， 级数 \(\sum_{n\geqslant1}\frac{1}{n^2}\) 与数列 \(\left(\int_1^n\frac{dt}{t^2}\right)_{n\geqslant1}\) 同性质。而
    {: .zh }

    \[
    \lim_{n\to+\infty}\int_1^n\frac{dt}{t^2}
    =\lim_{n\to+\infty}\left[-\frac{1}{t}\right]_1^n
    =\lim_{n\to+\infty}1-\frac{1}{n}=1.
    \]

    Par conséquent, \(\sum_{n\geqslant1}\frac{1}{n^2}\) est convergente. Plus précisément, on a :
    {: .fr-exo }

    因此 \(\sum_{n\geqslant1}\frac{1}{n^2}\) 收敛。更精确地，有
    {: .zh }

    \[
    \forall k\geqslant1,\qquad
    \frac{1}{(k+1)^2}=\int_k^{k+1}\frac{dt}{(k+1)^2}\leqslant\int_k^{k+1}\frac{dt}{t^2}
    \leqslant\int_k^{k+1}\frac{dt}{k^2}=\frac{1}{k^2}.
    \]

    Donc, pour tout \(n\) suffisamment grand et tout \(N\geqslant n+1\) :
    {: .fr-exo }

    因此，对一切充分大的 \(n\) 与一切 \(N\geqslant n+1\)：
    {: .zh }

    \[
    \sum_{k=n+1}^{N}\frac{1}{k^2}\geqslant\sum_{k=n+1}^{N}\int_k^{k+1}\frac{dt}{t^2}
    =\int_{n+1}^{N+1}\frac{dt}{t^2}
    =\left[-\frac{1}{t}\right]_{n+1}^{N+1}
    =\frac{1}{n+1}-\frac{1}{N+1}
    \]

    et
    {: .fr-exo }

    且
    {: .zh }

    \[
    \sum_{k=n+1}^{N}\frac{1}{k^2}=\sum_{k=n}^{N-1}\frac{1}{(k+1)^2}
    \leqslant\sum_{k=n}^{N-1}\int_k^{k+1}\frac{dt}{t^2}
    =\int_n^{N}\frac{dt}{t^2}
    =\left[-\frac{1}{t}\right]_n^{N}
    =\frac{1}{n}-\frac{1}{N}.
    \]

    Pour \(N\to+\infty\), on obtient :
    {: .fr-exo }

    令 \(N\to+\infty\)，得到：
    {: .zh }

    \[
    \frac{1}{n+1}\leqslant\sum_{k=n+1}^{+\infty}\frac{1}{k^2}\leqslant\frac{1}{n}
    \]

    donc
    {: .fr-exo }

    因此
    {: .zh }

    \[
    \frac{1}{1+\frac{1}{n}}=\frac{n}{n+1}
    \leqslant n\sum_{k=n+1}^{+\infty}\frac{1}{k^2}\leqslant1.
    \]

    D'après le théorème de limite par encadrement, on en déduit que :
    {: .fr-exo }

    由夹逼定理，推出：
    {: .zh }

    \[
    \lim_{n\to+\infty}n\sum_{k=n+1}^{+\infty}\frac{1}{k^2}=1
    \qquad\text{donc}\qquad
    \boxed{R_n=\sum_{k=n+1}^{+\infty}\frac{1}{k^2}\sim_{n\to+\infty}\frac{1}{n}}.
    \]

    On a trouvé un équivalent du reste de la série convergente \(\sum_{n\geqslant1}\frac{1}{n^2}\) par comparaison série-intégrale. En particulier, la vitesse de convergence de \(\sum_{n\geqslant1}\frac{1}{n^2}\) quand \(n\to+\infty\) est de l'ordre de \(\frac{1}{n}\).
    {: .fr-exo }

    我们通过级数–积分比较，得到了收敛级数 \(\sum_{n\geqslant1}\frac{1}{n^2}\) 余项的等价量。特别地，\(\sum_{n\geqslant1}\frac{1}{n^2}\) 当 \(n\to+\infty\) 时的收敛速度是 \(\frac{1}{n}\) 量级。
    {: .zh }

    <strong>(c\)</strong> \(\displaystyle\sum_{n\geqslant1}\frac{1}{n^3}\)
    {: .fr-exo }

    <strong>(c\)</strong> \(\displaystyle\sum_{n\geqslant1}\frac{1}{n^3}\)
    {: .zh }

    La série de Riemann \(\sum1/n^3\) converge et si \(n\in\mathbb{N}^*\),
    {: .fr-exo }

    黎曼级数 \(\sum1/n^3\) 收敛，且若 \(n\in\mathbb{N}^*\)，
    {: .zh }

    \[
    \frac{1}{(n+1)^3}\leqslant\int_n^{n+1}\frac{dx}{x^3}\leqslant\frac{1}{n^3}.
    \]

    D'où, si \(N\in\mathbb{N}^*\),
    {: .fr-exo }

    于是，若 \(N\in\mathbb{N}^*\)，
    {: .zh }

    \[
    \sum_{n=N+1}^{+\infty}\frac{1}{n^3}\leqslant\int_N^{+\infty}\frac{dx}{x^3}
    =\left[-\frac{1}{2x^2}\right]_N^{+\infty}\leqslant\sum_{n=N}^{+\infty}\frac{1}{n^3}
    \]

    c'est-à-dire
    {: .fr-exo }

    即
    {: .zh }

    \[
    R_N\leqslant\frac{1}{2N^2}\leqslant R_{N-1}
    \]

    ou encore
    {: .fr-exo }

    或写成
    {: .zh }

    \[
    \frac{1}{2(N+1)^2}\leqslant R_N\leqslant\frac{1}{2N^2}.
    \]

    Par encadrement, on a donc
    {: .fr-exo }

    由夹逼得
    {: .zh }

    \[
    \boxed{R_n\sim\frac{1}{2n^2}}.
    \]

    <strong>(d)</strong> \(\displaystyle\sum_{n\geqslant1}\frac{1}{\sqrt n}\)
    {: .fr-exo }

    <strong>(d)</strong> \(\displaystyle\sum_{n\geqslant1}\frac{1}{\sqrt n}\)
    {: .zh }

    Si \(n\in\mathbb{N}^*\), on a \(\forall x\in[n,n+1]\), \(\frac{1}{\sqrt{n+1}}\leqslant\frac{1}{\sqrt x}\leqslant\frac{1}{\sqrt n}\), donc
    {: .fr-exo }

    若 \(n\in\mathbb{N}^*\)，则 \(\forall x\in[n,n+1]\)， \(\frac{1}{\sqrt{n+1}}\leqslant\frac{1}{\sqrt x}\leqslant\frac{1}{\sqrt n}\)，故
    {: .zh }

    \[
    \frac{1}{\sqrt{n+1}}\leqslant\int_n^{n+1}\frac{dx}{\sqrt x}\leqslant\frac{1}{\sqrt n}.
    \]

    D'où, si \(N\in\mathbb{N}^*\),
    {: .fr-exo }

    于是，若 \(N\in\mathbb{N}^*\)，
    {: .zh }

    \[
    \sum_{n=2}^{N+1}\frac{1}{\sqrt n}\leqslant\sum_{n=1}^{N}\int_n^{n+1}\frac{dx}{\sqrt x}
    \leqslant\sum_{n=1}^{N}\frac{1}{\sqrt n}
    \]

    c'est-à-dire
    {: .fr-exo }

    即
    {: .zh }

    \[
    S_{N+1}-1\leqslant\int_1^{N+1}\frac{dx}{\sqrt x}
    =[2\sqrt x]_1^{N+1}=2\sqrt{N+1}-2\leqslant S_N
    \]

    ou encore
    {: .fr-exo }

    或写成
    {: .zh }

    \[
    2\sqrt{N+1}-2\leqslant S_N\leqslant2\sqrt N-1.
    \]

    Par encadrement, on a donc
    {: .fr-exo }

    由夹逼得
    {: .zh }

    \[
    \boxed{S_n\sim2\sqrt n}.
    \]

    <strong>(e)</strong> \(\displaystyle\sum_{n\geqslant1}\frac{1}{2^n}\)
    {: .fr-exo }

    <strong>(e)</strong> \(\displaystyle\sum_{n\geqslant1}\frac{1}{2^n}\)
    {: .zh }

    La série \(\sum1/2^n\) converge et
    {: .fr-exo }

    级数 \(\sum1/2^n\) 收敛，且
    {: .zh }

    \[
    \boxed{R_n=\sum_{k=n+1}^{+\infty}\frac{1}{2^k}
    =\frac{1}{2^n}\sum_{k=1}^{+\infty}\frac{1}{2^k}=\frac{1}{2^n}}.
    \]

    <strong>(f)</strong> \(\displaystyle\sum_{n\geqslant1}\frac{1}{n\ln n}\)
    {: .fr-exo }

    <strong>(f)</strong> \(\displaystyle\sum_{n\geqslant1}\frac{1}{n\ln n}\)
    {: .zh }

    Si \(n\geqslant2\), on a \(\forall x\in[n,n+1]\), \(\frac{1}{(n+1)\ln(n+1)}\leqslant\frac{1}{x\ln x}\leqslant\frac{1}{n\ln n}\), donc
    {: .fr-exo }

    若 \(n\geqslant2\)，则 \(\forall x\in[n,n+1]\)， \(\frac{1}{(n+1)\ln(n+1)}\leqslant\frac{1}{x\ln x}\leqslant\frac{1}{n\ln n}\)，故
    {: .zh }

    \[
    \frac{1}{(n+1)\ln(n+1)}\leqslant\int_n^{n+1}\frac{dx}{x\ln x}
    \leqslant\frac{1}{n\ln n}.
    \]

    D'où, si \(N\geqslant2\),
    {: .fr-exo }

    于是，若 \(N\geqslant2\)，
    {: .zh }

    \[
    \sum_{n=3}^{N+1}\frac{1}{n\ln n}\leqslant\sum_{n=2}^{N}\int_n^{n+1}\frac{dx}{x\ln x}
    \leqslant\sum_{n=2}^{N}\frac{1}{n\ln n}
    \]

    c'est-à-dire
    {: .fr-exo }

    即
    {: .zh }

    \[
    S_{N+1}-\frac{1}{2\ln2}\leqslant\int_2^{N+1}\frac{dx}{x\ln x}
    =[\ln(\ln x)]_2^{N+1}
    =\ln(\ln(N+1))-\ln(\ln2)\leqslant S_N
    \]

    ou encore
    {: .fr-exo }

    或写成
    {: .zh }

    \[
    \ln(\ln(N+1))-\ln(\ln2)\leqslant S_N
    \leqslant\ln(\ln N)-\ln(\ln2)+\frac{1}{2\ln2}.
    \]

    On remarque que
    {: .fr-exo }

    注意到
    {: .zh }

    \[
    \ln(\ln(N+1))=\ln\left(\ln N+\ln\left(1+\frac{1}{N}\right)\right)
    =\ln(\ln N)+\ln\left(1+\frac{\ln\left(1+\frac{1}{N}\right)}{\ln N}\right).
    \]

    Par encadrement, on a donc
    {: .fr-exo }

    由夹逼得
    {: .zh }

    \[
    \boxed{S_n\sim\ln(\ln n)}.
    \]

Pour la suite de l'exercice, on fixe \(N\in\mathbb{N}\) suffisamment grand pour que les questions suivantes aient un sens.
{: .fr-exo }

练习后续部分固定充分大的 \(N\in\mathbb{N}\)，使以下问题有意义。
{: .zh }

<strong>2.</strong> Pour chacune des trois séries convergentes, on note \(R_n\) le reste. Pour chacune, estimer à partir de quel entier \(n\) on a \(R_n\leqslant10^{-N}\) puis classer ces trois séries par vitesse de convergence croissante.
{: .fr-exo }

对三个收敛级数分别记 \(R_n\) 为余项。估计各自从哪个整数 \(n\) 起有 \(R_n\leqslant10^{-N}\)，再按收敛速度递增的顺序给这三个级数排序。
{: .zh }

!!! sol ""

    <strong>Solution.</strong> Les trois séries convergentes sont \(\sum1/n^2\), \(\sum1/n^3\) et \(\sum1/2^n\).
    {: .fr-exo }

    <strong>解.</strong> 三个收敛级数为 \(\sum1/n^2\)、\(\sum1/n^3\) 与 \(\sum1/2^n\)。
    {: .zh }

    Pour \(\sum1/n^2\),
    {: .fr-exo }

    对 \(\sum1/n^2\)，
    {: .zh }

    \[
    R_n\sim\frac{1}{n},
    \]

    donc \(R_n\leqslant10^{-N}\) dès que
    {: .fr-exo }

    故只要
    {: .zh }

    \[
    n\gtrsim10^{N}.
    \]

    Pour \(\sum1/n^3\),
    {: .fr-exo }

    对 \(\sum1/n^3\)，
    {: .zh }

    \[
    R_n\sim\frac{1}{2n^2},
    \]

    donc \(R_n\leqslant10^{-N}\) dès que
    {: .fr-exo }

    故只要
    {: .zh }

    \[
    n\gtrsim\frac{10^{N/2}}{\sqrt2}.
    \]

    Pour \(\sum1/2^n\),
    {: .fr-exo }

    对 \(\sum1/2^n\)，
    {: .zh }

    \[
    R_n=2^{-n},
    \]

    donc \(R_n\leqslant10^{-N}\) dès que
    {: .fr-exo }

    故只要
    {: .zh }

    \[
    n\geqslant\frac{N\ln10}{\ln2}.
    \]

    Pour \(N\) grand,
    {: .fr-exo }

    当 \(N\) 很大时，
    {: .zh }

    \[
    \frac{N\ln10}{\ln2}\ll\frac{10^{N/2}}{\sqrt2}\ll10^{N}.
    \]

    Ainsi, par vitesse de convergence croissante, on classe :
    {: .fr-exo }

    因此按收敛速度递增的顺序为：
    {: .zh }

    \[
    \boxed{\sum\frac{1}{n^2}\ (\text{lente}),\qquad
    \sum\frac{1}{n^3},\qquad
    \sum\frac{1}{2^n}\ (\text{rapide}).}
    \]

<strong>3.</strong> Pour chacune des trois séries divergentes, on note \(S_n\) la somme partielle. Pour chacune, estimer à partir de quel entier \(n\) on a \(S_n\geqslant N\) puis classer ces trois séries par vitesse de divergence croissante.
{: .fr-exo }

对三个发散级数分别记 \(S_n\) 为部分和。估计各自从哪个整数 \(n\) 起有 \(S_n\geqslant N\)，再按发散速度递增的顺序给这三个级数排序。
{: .zh }

!!! sol ""

    <strong>Solution.</strong> Les trois séries divergentes sont \(\sum1/n\), \(\sum1/\sqrt n\) et \(\sum1/(n\ln n)\).
    {: .fr-exo }

    <strong>解.</strong> 三个发散级数为 \(\sum1/n\)、\(\sum1/\sqrt n\) 与 \(\sum1/(n\ln n)\)。
    {: .zh }

    Pour \(\sum1/n\),
    {: .fr-exo }

    对 \(\sum1/n\)，
    {: .zh }

    \[
    S_n\sim\ln n,
    \]

    donc \(S_n\geqslant N\) dès que
    {: .fr-exo }

    故只要
    {: .zh }

    \[
    n\gtrsim e^{N}.
    \]

    Pour \(\sum1/\sqrt n\),
    {: .fr-exo }

    对 \(\sum1/\sqrt n\)，
    {: .zh }

    \[
    S_n\sim2\sqrt n,
    \]

    donc \(S_n\geqslant N\) dès que
    {: .fr-exo }

    故只要
    {: .zh }

    \[
    n\gtrsim\frac{N^2}{4}.
    \]

    Pour \(\sum1/(n\ln n)\),
    {: .fr-exo }

    对 \(\sum1/(n\ln n)\)，
    {: .zh }

    \[
    S_n\sim\ln\ln n,
    \]

    donc \(S_n\geqslant N\) dès que
    {: .fr-exo }

    故只要
    {: .zh }

    \[
    n\gtrsim e^{e^N}.
    \]

    Pour \(N\) grand,
    {: .fr-exo }

    当 \(N\) 很大时，
    {: .zh }

    \[
    \frac{N^2}{4}\ll e^{N}\ll e^{e^N}.
    \]

    Ainsi, par vitesse de divergence croissante, on classe :
    {: .fr-exo }

    因此按发散速度递增的顺序为：
    {: .zh }

    \[
    \boxed{\sum\frac{1}{n\ln n}\ (\text{lente}),\qquad
    \sum\frac{1}{n},\qquad
    \sum\frac{1}{\sqrt n}\ (\text{rapide}).}
    \]

### Exercice 3 <span class="heading-zh">练习 3</span>

<p class="exo-type">Série à paramètre　含参级数</p>

Soit \(\alpha\in\mathbb{R}\). On considère la suite de terme général \(u_n=e^{-n^{\alpha}}\) définie pour \(n\geqslant1\).
{: .fr-exo }

设 \(\alpha\in\mathbb{R}\)，考虑对 \(n\geqslant1\) 定义的通项为 \(u_n=e^{-n^{\alpha}}\) 的数列。
{: .zh }

<strong>1.</strong> Montrer que si \(\alpha\leqslant0\) alors \(\sum u_n\) diverge.
{: .fr-exo }

证明：若 \(\alpha\leqslant0\)，则 \(\sum u_n\) 发散。
{: .zh }

!!! sol ""

    <strong>Solution.</strong> Si \(\alpha=0\), alors \(u_n=e^{-1}\) pour tout \(n\), donc \(u_n\not\to0\) et la série diverge.
    {: .fr-exo }

    <strong>解.</strong> 若 \(\alpha=0\)，则对任意 \(n\) 有 \(u_n=e^{-1}\)，故 \(u_n\not\to0\)， 级数发散。
    {: .zh }

    Si \(\alpha<0\), alors \(n^{\alpha}\to0\), donc
    {: .fr-exo }

    若 \(\alpha<0\)，则 \(n^{\alpha}\to0\)，故
    {: .zh }

    \[
    u_n=e^{-n^{\alpha}}\longrightarrow e^0=1.
    \]

    Le terme général ne tend pas vers \(0\). La série diverge.
    {: .fr-exo }

    通项不趋于 \(0\)。级数发散。
    {: .zh }

    Ainsi,
    {: .fr-exo }

    于是
    {: .zh }

    \[
    \boxed{\text{si }\alpha\leqslant0,\quad \sum u_n\ \text{diverge}}.
    \]

<strong>2.</strong> On suppose \(\alpha>0\). Montrer que \(u_n=o\left(\frac{1}{n^2}\right)\) et en déduire la nature de \(\sum u_n\).
{: .fr-exo }

设 \(\alpha>0\)。证明 \(u_n=o\left(\frac{1}{n^2}\right)\)，并由此推出 \(\sum u_n\) 的性质。
{: .zh }

!!! sol ""

    <strong>Solution.</strong> Pour \(\alpha>0\),
    {: .fr-exo }

    <strong>解.</strong> 当 \(\alpha>0\) 时，
    {: .zh }

    \[
    n^2u_n=n^2e^{-n^{\alpha}}=\exp\left(2\ln n-n^{\alpha}\right).
    \]

    Or \(n^{\alpha}\) domine \(2\ln n\) quand \(n\to+\infty\), donc
    {: .fr-exo }

    而 \(n^{\alpha}\) 当 \(n\to+\infty\) 时支配 \(2\ln n\)，故
    {: .zh }

    \[
    2\ln n-n^{\alpha}\longrightarrow-\infty.
    \]

    Ainsi,
    {: .fr-exo }

    于是
    {: .zh }

    \[
    n^2u_n\longrightarrow0,
    \]

    c'est-à-dire
    {: .fr-exo }

    即
    {: .zh }

    \[
    \boxed{u_n=o\left(\frac{1}{n^2}\right)}.
    \]

    Comme la série \(\sum1/n^2\) converge et que \(u_n\geqslant0\), la série \(\sum u_n\) converge par comparaison. Donc
    {: .fr-exo }

    由于级数 \(\sum1/n^2\) 收敛且 \(u_n\geqslant0\)，由比较判别法， 级数 \(\sum u_n\) 收敛。因此
    {: .zh }

    \[
    \boxed{\text{pour }\alpha>0,\quad \sum u_n\ \text{converge}}.
    \]

### Exercice 4 <span class="heading-zh">练习 4</span>

<p class="exo-type">Comparaison avec le carré　与平方比较</p>

Soit \(\sum u_n\) une série à termes positifs convergente. Montrer alors que \(\sum u_n^2\) est convergente.
{: .fr-exo }

设 \(\sum u_n\) 是收敛的正项级数。证明 \(\sum u_n^2\) 也收敛。
{: .zh }

!!! sol ""

    <strong>Solution.</strong> Comme la série \(\sum u_n\) converge, son terme général tend vers \(0\) :
    {: .fr-exo }

    <strong>解.</strong> 由于级数 \(\sum u_n\) 收敛，其通项趋于 \(0\)：
    {: .zh }

    \[
    u_n\longrightarrow0.
    \]

    Il existe donc \(N\in\mathbb{N}\) tel que, pour tout \(n\geqslant N\),
    {: .fr-exo }

    因此存在 \(N\in\mathbb{N}\)，使得对任意 \(n\geqslant N\) 有
    {: .zh }

    \[
    0\leqslant u_n\leqslant1.
    \]

    Pour \(n\geqslant N\), on a alors
    {: .fr-exo }

    当 \(n\geqslant N\) 时，便有
    {: .zh }

    \[
    0\leqslant u_n^2\leqslant u_n.
    \]

    La série \(\sum u_n\) converge, donc par comparaison de séries à termes positifs, la série \(\sum u_n^2\) converge.
    {: .fr-exo }

    级数 \(\sum u_n\) 收敛，故由正项级数的比较判别法，级数 \(\sum u_n^2\) 收敛。
    {: .zh }

    \[
    \boxed{\sum u_n^2\ \text{converge}}.
    \]

### Exercice 5 <span class="heading-zh">练习 5</span>

<p class="exo-type">Convergence de séries avec le critère de Riemann　用黎曼判别法判断级数收敛</p>

Déterminer si les séries suivantes convergent ou divergent :
{: .fr-exo }

判断下列级数收敛还是发散：
{: .zh }

1. \(\displaystyle\sum_{n=1}^{+\infty}\Bigl(\sqrt{n^2+1}-\sqrt[3]{n^3+1}\Bigr)\)

2. \(\displaystyle\sum_{n=1}^{+\infty}\left(\frac{n^2+1}{n^2+n+1}\right)^{n^2}\)

3. \(\displaystyle\sum_{n=1}^{+\infty}\left(1-\cos\frac1n\right)\)

4. \(\displaystyle\sum_{n=1}^{+\infty}\left(\sqrt[n]{a}-1\right)^{\alpha}\) où \(a>1\) et \(\alpha\in\mathbb{R}\)

5. \(\displaystyle\sum_{n=2}^{+\infty}\left(\sqrt[n]{n}-1\right)^{\alpha}\) où \(\alpha\in\mathbb{R}\)

!!! sol ""

    <strong>1.</strong> <strong>Solution.</strong> On a
    {: .fr-exo }

    <strong>解.</strong> 有
    {: .zh }

    \[
    \sqrt{n^2+1}=n\left(1+\frac{1}{n^2}\right)^{1/2}
    =n+\frac{1}{2n}+o\left(\frac{1}{n}\right),
    \]

    et
    {: .fr-exo }

    且
    {: .zh }

    \[
    \sqrt[3]{n^3+1}=n\left(1+\frac{1}{n^3}\right)^{1/3}
    =n+\frac{1}{3n^2}+o\left(\frac{1}{n^2}\right).
    \]

    Donc
    {: .fr-exo }

    因此
    {: .zh }

    \[
    \sqrt{n^2+1}-\sqrt[3]{n^3+1}
    =\frac{1}{2n}+o\left(\frac{1}{n}\right)\sim\frac{1}{2n}.
    \]

    La série se comporte comme la série harmonique, donc elle diverge.
    {: .fr-exo }

    级数与调和级数同性质，因此发散。
    {: .zh }

    \[
    \boxed{\text{La série diverge.}}
    \]

!!! sol ""

    <strong>2.</strong> <strong>Solution.</strong> On écrit
    {: .fr-exo }

    <strong>解.</strong> 写成
    {: .zh }

    \[
    \frac{n^2+1}{n^2+n+1}=1-\frac{n}{n^2+n+1}=1-\frac{1}{n}+o\left(\frac{1}{n}\right).
    \]

    Donc
    {: .fr-exo }

    因此
    {: .zh }

    \[
    \ln\left[\left(\frac{n^2+1}{n^2+n+1}\right)^{n^2}\right]
    =n^2\ln\left(1-\frac{1}{n}+o\left(\frac{1}{n}\right)\right)
    =-n+o(n).
    \]

    Ainsi, il existe \(N\in\mathbb{N}\) tel que \(\forall n\geqslant N\), \(\ln\left[\left(\frac{n^2+1}{n^2+n+1}\right)^{n^2}\right]<-\frac{n}{2}\).
    {: .fr-exo }

    于是存在 \(N\in\mathbb{N}\)，使得 \(\forall n\geqslant N\)， \(\ln\left[\left(\frac{n^2+1}{n^2+n+1}\right)^{n^2}\right]<-\frac{n}{2}\)。
    {: .zh }

    La série \(\sum e^{-n/2}\) converge donc, par comparaison de séries à termes positifs, la série \(\sum\left(\frac{n^2+1}{n^2+n+1}\right)^{n^2}\) converge aussi.
    {: .fr-exo }

    级数 \(\sum e^{-n/2}\) 收敛，故由正项级数的比较判别法，级数 \(\sum\left(\frac{n^2+1}{n^2+n+1}\right)^{n^2}\) 也收敛。
    {: .zh }

    \[
    \boxed{\text{La série converge.}}
    \]

!!! sol ""

    <strong>3.</strong> <strong>Solution.</strong> Au voisinage de \(0\),
    {: .fr-exo }

    <strong>解.</strong> 在 \(0\) 附近，
    {: .zh }

    \[
    1-\cos x\sim\frac{x^2}{2}.
    \]

    Donc
    {: .fr-exo }

    因此
    {: .zh }

    \[
    1-\cos\frac{1}{n}\sim\frac{1}{2n^2}.
    \]

    La série converge par comparaison avec \(\sum1/n^2\).
    {: .fr-exo }

    由与 \(\sum1/n^2\) 的比较，级数收敛。
    {: .zh }

    \[
    \boxed{\text{La série converge.}}
    \]

!!! sol ""

    <strong>4.</strong> <strong>Solution.</strong> On a
    {: .fr-exo }

    <strong>解.</strong> 有
    {: .zh }

    \[
    \sqrt[n]{a}-1=e^{\frac{\ln a}{n}}-1\sim\frac{\ln a}{n}.
    \]

    Donc
    {: .fr-exo }

    因此
    {: .zh }

    \[
    \left(\sqrt[n]{a}-1\right)^{\alpha}\sim\frac{(\ln a)^{\alpha}}{n^{\alpha}}.
    \]

    La série converge si et seulement si \(\alpha>1\). Si \(\alpha\leqslant1\), elle diverge (pour \(\alpha\leqslant0\), le terme général ne tend même pas vers \(0\)).
    {: .fr-exo }

    级数收敛当且仅当 \(\alpha>1\)。若 \(\alpha\leqslant1\)，级数发散（当 \(\alpha\leqslant0\) 时，通项甚至不趋于 \(0\)）。
    {: .zh }

    \[
    \boxed{\text{Convergence si et seulement si }\alpha>1.}
    \]

!!! sol ""

    <strong>5.</strong> <strong>Solution.</strong> On a
    {: .fr-exo }

    <strong>解.</strong> 有
    {: .zh }

    \[
    \sqrt[n]{n}-1=e^{\frac{\ln n}{n}}-1\sim\frac{\ln n}{n}.
    \]

    Donc
    {: .fr-exo }

    因此
    {: .zh }

    \[
    \left(\sqrt[n]{n}-1\right)^{\alpha}\sim\frac{(\ln n)^{\alpha}}{n^{\alpha}}.
    \]

    La série converge si et seulement si \(\alpha>1\). Si \(\alpha\leqslant1\), elle diverge (pour \(\alpha\leqslant0\), le terme général ne tend pas vers \(0\)).
    {: .fr-exo }

    级数收敛当且仅当 \(\alpha>1\)。若 \(\alpha\leqslant1\)，级数发散（当 \(\alpha\leqslant0\) 时，通项不趋于 \(0\)）。
    {: .zh }

    \[
    \boxed{\text{Convergence si et seulement si }\alpha>1.}
    \]

!!! warning "Vocabulaire clé&nbsp;&nbsp;重点词汇<br><span class='zh-title'>第一部分（Exercices à préparer）核心术语</span>"

    - <strong>critère de Riemann</strong>：黎曼判别法
    - <strong>série de Riemann</strong>：黎曼级数
    - <strong>série harmonique</strong>：调和级数
    - <strong>série à termes positifs</strong>：正项级数
    - <strong>équivalent</strong>：等价量
    - <strong>reste</strong>：余项
    - <strong>somme partielle</strong>：部分和
    - <strong>vitesse de convergence</strong>：收敛速度
    - <strong>vitesse de divergence</strong>：发散速度
    - <strong>comparaison série--intégrale</strong>：级数–积分比较
    - <strong>croissances comparées</strong>：增长比较
    - <strong>développement asymptotique</strong>：渐近展开
    - <strong>par encadrement</strong>：由夹逼
    - <strong>classer par</strong>：按……排序
    - <strong>à partir de quel entier</strong>：从哪个整数起
    - <strong>en déduire</strong>：由此推出

## Exercices supplémentaires <span class="heading-zh">补充练习</span>

### Exercice 6 <span class="heading-zh">练习 6</span>

<p class="exo-type">Approximation avec l'intégrale　用积分逼近</p>

<strong>1.</strong> Soit \(f\) une fonction définie sur \([1,+\infty[\), positive et décroissante. On pose
{: .fr-exo }

设 \(f\) 是定义在 \([1,+\infty[\) 上的正递减函数。令
{: .zh }

\[
S_N=\sum_{n=1}^{N}f(n)\qquad\text{et}\qquad I_N=\int_1^N f(x)\,dx.
\]

Prouver que la suite \((S_N-I_N)\) est décroissante et que sa limite appartient à l'intervalle \([0,f(1)]\).
{: .fr-exo }

证明数列 \((S_N-I_N)\) 递减，且其极限属于区间 \([0,f(1)]\)。
{: .zh }

!!! sol ""

    <strong>Solution.</strong> Posons \(D_N=S_N-I_N\). Pour \(N\geqslant1\),
    {: .fr-exo }

    <strong>解.</strong> 令 \(D_N=S_N-I_N\)。当 \(N\geqslant1\) 时，
    {: .zh }

    \[
    D_{N+1}-D_N=f(N+1)-\int_N^{N+1}f(x)\,dx.
    \]

    Comme \(f\) est décroissante, pour \(x\in[N,N+1]\),
    {: .fr-exo }

    由于 \(f\) 递减，对 \(x\in[N,N+1]\) 有
    {: .zh }

    \[
    f(x)\geqslant f(N+1).
    \]

    Donc
    {: .fr-exo }

    因此
    {: .zh }

    \[
    \int_N^{N+1}f(x)\,dx\geqslant f(N+1),
    \]

    d'où
    {: .fr-exo }

    从而
    {: .zh }

    \[
    D_{N+1}-D_N\leqslant0.
    \]

    La suite \((D_N)\) est donc décroissante.
    {: .fr-exo }

    因此数列 \((D_N)\) 递减。
    {: .zh }

    D'autre part, pour \(x\in[n,n+1]\),
    {: .fr-exo }

    另一方面，对 \(x\in[n,n+1]\)，
    {: .zh }

    \[
    f(x)\leqslant f(n),
    \]

    donc
    {: .fr-exo }

    因此
    {: .zh }

    \[
    \int_n^{n+1}f(x)\,dx\leqslant f(n).
    \]

    En sommant pour \(n=1,\dots,N-1\),
    {: .fr-exo }

    对 \(n=1,\dots,N-1\) 求和，得
    {: .zh }

    \[
    \int_1^N f(x)\,dx\leqslant\sum_{n=1}^{N-1}f(n)\leqslant S_N.
    \]

    Ainsi \(D_N\geqslant0\).
    {: .fr-exo }

    于是 \(D_N\geqslant0\)。
    {: .zh }

    De même, pour \(x\in[n,n+1]\),
    {: .fr-exo }

    同理，对 \(x\in[n,n+1]\)，
    {: .zh }

    \[
    f(x)\geqslant f(n+1),
    \]

    donc
    {: .fr-exo }

    因此
    {: .zh }

    \[
    \int_n^{n+1}f(x)\,dx\geqslant f(n+1).
    \]

    En sommant pour \(n=1,\dots,N-1\),
    {: .fr-exo }

    对 \(n=1,\dots,N-1\) 求和，得
    {: .zh }

    \[
    \int_1^N f(x)\,dx\geqslant\sum_{n=2}^{N}f(n)=S_N-f(1),
    \]

    d'où
    {: .fr-exo }

    从而
    {: .zh }

    \[
    D_N\leqslant f(1).
    \]

    La suite \((D_N)\) est décroissante et minorée par \(0\), donc elle converge, et sa limite appartient à \([0,f(1)]\).
    {: .fr-exo }

    数列 \((D_N)\) 递减且以 \(0\) 为下界，故收敛，其极限属于 \([0,f(1)]\)。
    {: .zh }

    \[
    \boxed{0\leqslant\lim_{N\to+\infty}(S_N-I_N)\leqslant f(1)}.
    \]

<strong>2.</strong> Prouver que la limite de la suite
{: .fr-exo }

证明数列
{: .zh }

\[
1+\frac{1}{2^{\alpha}}+\cdots+\frac{1}{n^{\alpha}}-\int_1^{n}\frac{dx}{x^{\alpha}},
\qquad 0<\alpha<1,
\]

appartient à l'intervalle \(]0,1[\).
{: .fr-exo }

的极限属于区间 \(]0,1[\)。
{: .zh }

!!! sol ""

    <strong>Solution.</strong> On applique la question précédente à
    {: .fr-exo }

    <strong>解.</strong> 对
    {: .zh }

    \[
    f(x)=\frac{1}{x^{\alpha}},
    \]

    qui est positive et décroissante sur \([1,+\infty[\). La suite
    {: .fr-exo }

    应用前一问；它在 \([1,+\infty[\) 上为正且递减。数列
    {: .zh }

    \[
    D_n=\sum_{k=1}^{n}\frac{1}{k^{\alpha}}-\int_1^{n}\frac{dx}{x^{\alpha}}
    \]

    est donc décroissante et sa limite \(L\) vérifie
    {: .fr-exo }

    因此递减，其极限 \(L\) 满足
    {: .zh }

    \[
    0\leqslant L\leqslant f(1)=1.
    \]

    De plus, \(D_1=1\) et la suite est strictement décroissante car \(f\) est strictement décroissante. Donc \(L<1\).
    {: .fr-exo }

    此外，\(D_1=1\)，且由于 \(f\) 严格递减，数列严格递减。故 \(L<1\)。
    {: .zh }

    Enfin, en minorant la somme par une intégrale,
    {: .fr-exo }

    最后，用积分给出和的下界，
    {: .zh }

    \[
    \sum_{k=2}^{n}\frac{1}{k^{\alpha}}\geqslant\int_2^{n+1}\frac{dx}{x^{\alpha}}.
    \]

    On en déduit
    {: .fr-exo }

    推出
    {: .zh }

    \[
    D_n\geqslant1+\int_2^{n+1}\frac{dx}{x^{\alpha}}-\int_1^{n}\frac{dx}{x^{\alpha}}.
    \]

    En passant à la limite,
    {: .fr-exo }

    取极限得
    {: .zh }

    \[
    L\geqslant1+\frac{1-2^{1-\alpha}}{1-\alpha}.
    \]

    Comme \(0<\alpha<1\), on a \(2^{1-\alpha}<1+(1-\alpha)\) par convexité de \(\exp\), donc
    {: .fr-exo }

    由于 \(0<\alpha<1\)，由 \(\exp\) 的凸性有 \(2^{1-\alpha}<1+(1-\alpha)\)，故
    {: .zh }

    \[
    \frac{2^{1-\alpha}-1}{1-\alpha}<1,
    \]

    et par suite
    {: .fr-exo }

    从而
    {: .zh }

    \[
    1+\frac{1-2^{1-\alpha}}{1-\alpha}>0.
    \]

    Ainsi,
    {: .fr-exo }

    于是
    {: .zh }

    \[
    \boxed{L\in\,]0,1[}.
    \]

### Exercice 7 <span class="heading-zh">练习 7</span>

<p class="exo-type">Critère par comparaison　比较判别法</p>

Soient \(\sum a_n\) et \(\sum b_n\) deux séries à termes strictement positifs vérifiant
{: .fr-exo }

设 \(\sum a_n\) 与 \(\sum b_n\) 是两个严格正项级数，满足
{: .zh }

\[
{\color{ExoBlue}
\exists n_0\in\mathbb{N},\qquad\forall n\geqslant n_0,\qquad
\frac{a_{n+1}}{a_n}\leqslant\frac{b_{n+1}}{b_n}.}
\]

Prouver que si \(\sum b_n\) converge, alors \(\sum a_n\) converge aussi.
{: .fr-exo }

证明：若 \(\sum b_n\) 收敛，则 \(\sum a_n\) 也收敛。
{: .zh }

!!! sol ""

    <strong>Solution.</strong> Pour \(n\geqslant n_0\), on a
    {: .fr-exo }

    <strong>解.</strong> 当 \(n\geqslant n_0\) 时，有
    {: .zh }

    \[
    \frac{a_{n+1}}{a_n}\leqslant\frac{b_{n+1}}{b_n}.
    \]

    En multipliant ces inégalités pour \(k=n_0,\dots,n-1\), on obtient
    {: .fr-exo }

    对 \(k=n_0,\dots,n-1\) 将这些不等式相乘，得
    {: .zh }

    \[
    \frac{a_n}{a_{n_0}}\leqslant\frac{b_n}{b_{n_0}}.
    \]

    Donc, pour tout \(n\geqslant n_0\),
    {: .fr-exo }

    因此对任意 \(n\geqslant n_0\)，
    {: .zh }

    \[
    a_n\leqslant\frac{a_{n_0}}{b_{n_0}}b_n.
    \]

    Comme la série \(\sum b_n\) converge et que les termes sont positifs, la série \(\sum a_n\) converge par comparaison.
    {: .fr-exo }

    由于级数 \(\sum b_n\) 收敛且各项为正，由比较判别法，级数 \(\sum a_n\) 收敛。
    {: .zh }

    \[
    \boxed{\sum b_n\ \text{converge}\qquad\Longrightarrow\qquad\sum a_n\ \text{converge}}.
    \]

### Exercice 8 <span class="heading-zh">练习 8</span>

<p class="exo-type">Test intégral　积分判别法</p>

Soit \(f:\mathbb{R}_+^*\to\mathbb{R}_+^*\) une fonction dérivable telle que sa dérivée \(f'\) soit décroissante et tende vers \(0\) en \(+\infty\).\\[3pt] Montrer l'équivalence :
{: .fr-exo }

设 \(f:\mathbb{R}_+^*\to\mathbb{R}_+^*\) 是可导函数，其导数 \(f'\) 递减且在 \(+\infty\) 处趋于 \(0\)。\\[3pt] 证明等价关系：
{: .zh }

\[
{\color{ExoBlue}
\sum f'(n)\ \text{converge}\qquad\Longleftrightarrow\qquad
\sum\frac{f'(n)}{f(n)}\ \text{converge}.}
\]

!!! sol ""

    <strong>Solution.</strong> Comme \(f'\) est décroissante et tend vers \(0\) en \(+\infty\), on a \(f'(x)\geqslant0\) pour tout \(x\). Donc \(f\) est croissante et strictement positive. On a donc deux cas
    {: .fr-exo }

    <strong>解.</strong> 由于 \(f'\) 递减且在 \(+\infty\) 处趋于 \(0\)，对一切 \(x\) 有 \(f'(x)\geqslant0\)。因此 \(f\) 递增且严格为正。于是有两种情形
    {: .zh }

    \[
    \begin{cases}
    \text{soit } f(n)\longrightarrow\ell\in\mathbb{R}_+^*\\
    \text{soit } f(n)\longrightarrow+\infty
    \end{cases}
    \]

    Comme \(\forall n\geqslant2\), \(\forall x\in[n-1,n]\), \(f'(n)\leqslant f'(x)\), donc \(\forall n\geqslant2\),
    {: .fr-exo }

    由于 \(\forall n\geqslant2\)、\(\forall x\in[n-1,n]\)，\(f'(n)\leqslant f'(x)\)， 故 \(\forall n\geqslant2\)，
    {: .zh }

    \[
    \int_n^{n+1}f'(x)\,dx\leqslant f'(n)\leqslant\int_{n-1}^{n}f'(x)\,dx
    \]

    et si \(N\in\mathbb{N}^*\) la somme partielle
    {: .fr-exo }

    且若 \(N\in\mathbb{N}^*\)，部分和
    {: .zh }

    \[
    S_N=\sum_{n=1}^{N}f'(n)\leqslant f'(1)+\int_1^{N}f'(x)\,dx=f'(1)+f(N)-f(1)
    \]

    et
    {: .fr-exo }

    且
    {: .zh }

    \[
    S_N\geqslant\int_1^{N+1}f'(x)\,dx=f(N+1)-f(1).
    \]

    D'où
    {: .fr-exo }

    从而
    {: .zh }

    \[
    (S_N)\ \text{converge}\qquad\Longleftrightarrow\qquad
    \lim_{N\to+\infty}f(N)<+\infty.
    \]

    De même pour la série \(\sum\frac{f'(n)}{f(n)}\), comme \(x\mapsto\frac{f'(x)}{f(x)}\) est décroissante car produit de deux fonctions décroissantes. On a donc \(\forall n\geqslant2\),
    {: .fr-exo }

    同理，对级数 \(\sum\frac{f'(n)}{f(n)}\)，由于 \(x\mapsto\frac{f'(x)}{f(x)}\) 是两个递减函数之积，故递减。因此 \(\forall n\geqslant2\)，
    {: .zh }

    \[
    \int_n^{n+1}\frac{f'(x)}{f(x)}\,dx\leqslant\frac{f'(n)}{f(n)}
    \leqslant\int_{n-1}^{n}\frac{f'(x)}{f(x)}\,dx.
    \]

    Pour \(N\in\mathbb{N}^*\), on a donc la somme partielle
    {: .fr-exo }

    对 \(N\in\mathbb{N}^*\)，部分和满足
    {: .zh }

    \[
    \ln(f(N+1))-\ln(f(1))\leqslant S'_N=\sum_{n=1}^{N}\frac{f'(n)}{f(n)}
    \leqslant\frac{f'(1)}{f(1)}+\int_1^{N}\frac{f'(x)}{f(x)}\,dx
    \]

    \[
    \leqslant\frac{f'(1)}{f(1)}+\ln(f(N))-\ln(f(1)).
    \]

    D'où
    {: .fr-exo }

    从而
    {: .zh }

    \[
    (S'_N)\ \text{converge}\qquad\Longleftrightarrow\qquad
    \lim_{N\to+\infty}f(N)<+\infty.
    \]

    On a donc bien
    {: .fr-exo }

    于是确有
    {: .zh }

    \[
    \boxed{\sum f'(n)\ \text{converge}\qquad\Longleftrightarrow\qquad
    \sum\frac{f'(n)}{f(n)}\ \text{converge}}.
    \]

!!! warning "Vocabulaire clé&nbsp;&nbsp;重点词汇<br><span class='zh-title'>第二部分（Exercices supplémentaires）核心术语</span>"

    - <strong>approximation avec l'intégrale</strong>：用积分逼近
    - <strong>test intégral</strong>：积分判别法
    - <strong>fonction positive décroissante</strong>：正的递减函数
    - <strong>suite décroissante</strong>：递减数列
    - <strong>encadrement</strong>：夹逼；上下界估计
    - <strong>appartient à l'intervalle</strong>：属于区间
    - <strong>critère par comparaison</strong>：比较判别法
    - <strong>termes strictement positifs</strong>：严格正项
    - <strong>produit télescopique</strong>：裂项乘积
    - <strong>équivalence</strong>：等价（充要）
    - <strong>fonction croissante</strong>：递增函数
    - <strong>la même nature</strong>：同性质（同时收敛/发散）
