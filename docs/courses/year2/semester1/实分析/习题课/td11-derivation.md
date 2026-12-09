---
title: TD11 求导解答
comments: true
---

# 第 11 次习题课　求导

<div class="lecture-hero">
<p class="lecture-hero__fr">TD n°11 — Dérivation</p>
<p class="lecture-badge">ÉNONCÉ &amp; CORRIGÉ · 题目与参考解答</p>
<p class="lecture-hero__meta">中法对照讲义 · 由 LaTeX 源文件渲染</p>
</div>

!!! info "阅读说明"

    每段先列法语原文；其下缩进、带深蓝竖条的小字号段落为中文翻译。<strong>加粗</strong>为关键词，括号内为中文释义。方框内为按法国习题课标准方式撰写的参考解答：先引用定理，再逐步推导，最后框出结论。

    本页为第 11 次习题课的题目与参考解答，与第 5 章「求导」配套。

## Exercices à préparer <span class="heading-zh">课前准备练习</span>

### Exercice 1 <span class="heading-zh">练习 1</span>

<p class="exo-type">Dérivabilité　可导性</p>

Étudier la dérivabilité en \(0\) des fonctions suivantes :
{: .fr-exo }

研究下列函数在 \(0\) 处的可导性：
{: .zh }

<strong>(a)</strong> \(f:x\mapsto\sqrt{x^{n+1}+x^n}\) où on discutera en fonction de \(n\in\mathbb N^*\)
{: .fr-exo }

<strong>(a)</strong> \(f:x\mapsto\sqrt{x^{n+1}+x^n}\)，其中按 \(n\in\mathbb N^*\) 的取值分类讨论。
{: .zh }

<strong>(b)</strong> \(f:x\mapsto\)
{: .fr-exo }

<strong>(b)</strong> 由下式分段定义的函数 \(f:x\mapsto\)（\(x\neq0\) 时取分式，\(x=0\) 时取 \(1\)）。
{: .zh }

\[
f(x)=
\begin{cases}
\dfrac{\sqrt{1+x}-\sqrt{1-x}}{x} & \text{si } x\neq0,\\[2ex]
1 & \text{si } x=0.
\end{cases}
\]

<strong>(c\)</strong> \(f:x\mapsto\)
{: .fr-exo }

<strong>(c\)</strong> 由下式分段定义的函数 \(f:x\mapsto\)（\(x\neq0\) 时取第一式，\(x=0\) 时取 \(0\)）。
{: .zh }

\[
f(x)=
\begin{cases}
\dfrac{x}{\ln|x|}\cos\dfrac1x & \text{si } x\neq0,\\[2ex]
0 & \text{si } x=0.
\end{cases}
\]

!!! sol ""

    <strong>Solution.</strong> (a) Pour que \(f\) soit définie au voisinage de \(0\), il faut \(x^n(x+1)\geqslant0\). Si \(n\) est pair, \(x^n\geqslant0\) et \(f\) est définie sur \([-1,+\infty[\) ; si \(n\) est impair, \(x^n\) a le signe de \(x\) et \(f\) n'est définie, au voisinage de \(0\), que sur \([0,+\infty[\).
    {: .fr-exo }

    <strong>解.</strong> (a) 为使 \(f\) 在 \(0\) 的邻域内有定义，需要 \(x^n(x+1)\geqslant0\)。若 \(n\) 为偶数，\(x^n\geqslant0\)，\(f\) 定义在 \([-1,+\infty[\) 上；若 \(n\) 为奇数，\(x^n\) 与 \(x\) 同号，\(f\) 在 \(0\) 的邻域内只在 \([0,+\infty[\) 上有定义。
    {: .zh }

    Pour \(n\in\mathbb N^*\) et \(x\neq0\), le taux d'accroissement s'écrit
    {: .fr-exo }

    对 \(n\in\mathbb N^*\) 与 \(x\neq0\)，差商（taux d'accroissement）可写成
    {: .zh }

    \[
    \frac{f(x)-f(0)}{x}=\frac{\sqrt{x^{n+1}+x^n}}{x}
    =\frac{\sqrt{x^n(x+1)}}{x}.
    \]

    <strong>Cas \(n=1\).</strong> \(f(x)=\sqrt{x(x+1)}\) n'est définie, au voisinage de \(0\), que sur \([0,+\infty[\), et
    {: .fr-exo }

    <strong>情形 \(n=1\)。</strong>\(f(x)=\sqrt{x(x+1)}\) 在 \(0\) 的邻域内只在 \([0,+\infty[\) 上有定义，且
    {: .zh }

    \[
    \frac{f(x)-f(0)}{x}=\frac{\sqrt{x(x+1)}}{x}
    =\frac{\sqrt{x+1}}{\sqrt{x}}
    \xrightarrow[x\to0^+]{} +\infty.
    \]

    Le taux d'accroissement n'admet pas de limite finie : \(f\) n'est pas dérivable en \(0\) (la dérivée à droite est infinie).
    {: .fr-exo }

    差商没有有限极限：\(f\) 在 \(0\) 处不可导（右导数为无穷大）。
    {: .zh }

    <strong>Cas \(n=2\).</strong> Au voisinage de \(0\), \(x+1>0\) et \(\sqrt{x^2(x+1)}=|x|\sqrt{x+1}\), donc
    {: .fr-exo }

    <strong>情形 \(n=2\)。</strong>在 \(0\) 的邻域内 \(x+1>0\)，且 \(\sqrt{x^2(x+1)}=|x|\sqrt{x+1}\)，故
    {: .zh }

    \[
    \begin{align*}
    \frac{f(x)-f(0)}{x}&=\frac{|x|\sqrt{x+1}}{x}
    =\operatorname{sgn}(x)\sqrt{x+1},\\
    \lim_{x\to0^+}\frac{f(x)-f(0)}{x}&=1,
    \qquad
    \lim_{x\to0^-}\frac{f(x)-f(0)}{x}=-1 .
    \end{align*}
    \]

    Les dérivées à droite et à gauche existent mais sont différentes : \(f\) n'est pas dérivable en \(0\) (elle y est seulement continue).
    {: .fr-exo }

    左右导数都存在但不相等：\(f\) 在 \(0\) 处不可导（在 \(0\) 处仅连续）。
    {: .zh }

    <strong>Cas \(n\geqslant3\).</strong> Pour \(x>0\),
    {: .fr-exo }

    <strong>情形 \(n\geqslant3\)。</strong>对 \(x>0\)，
    {: .zh }

    \[
    \frac{f(x)-f(0)}{x}=\frac{\sqrt{x^n(x+1)}}{x}
    =x^{\frac{n-2}{2}}\sqrt{x+1}\xrightarrow[x\to0^+]{}0 .
    \]

    Si \(n\) est pair (donc \(n\geqslant4\)), pour \(x<0\) le taux vaut \(-\lvert x\rvert^{\frac{n-2}{2}}\sqrt{x+1}\), qui tend encore vers \(0\) ; si \(n\) est impair, \(f\) n'est définie que pour \(x\geqslant0\) au voisinage de \(0\) et le calcul ci-dessus donne la dérivée à droite. Dans tous les cas le taux d'accroissement admet la limite finie \(0\).
    {: .fr-exo }

    若 \(n\) 为偶数（从而 \(n\geqslant4\)），对 \(x<0\) 差商等于 \(-\lvert x\rvert^{\frac{n-2}{2}}\sqrt{x+1}\)，仍趋于 \(0\)；若 \(n\) 为奇数，\(f\) 在 \(0\) 的邻域内只在 \(x\geqslant0\) 上有定义，上面的计算给出右导数。总之差商有有限极限 \(0\)。
    {: .zh }

    \[
    \boxed{\begin{array}{l}
    f \text{ est dérivable en } 0 \text{ (à droite si } n \text{ est impair)}\\[2pt]
    \iff n\geqslant 3,\ \text{et alors } f'(0)=0.
    \end{array}}
    \]

    Pour \(n=2\), \(f\) n'est pas dérivable en \(0\) car \(f'(0^+)=1\neq-1=f'(0^-)\) ; pour \(n=1\), le taux d'accroissement diverge en \(0^+\).
    {: .fr-exo }

    对 \(n=2\)，因 \(f'(0^+)=1\neq-1=f'(0^-)\)，\(f\) 在 \(0\) 处不可导；对 \(n=1\)，差商在 \(0^+\) 处发散。
    {: .zh }

    <strong>(b)</strong> Pour \(x\neq0\), le taux d'accroissement vaut
    {: .fr-exo }

    <strong>(b)</strong> 对 \(x\neq0\)，差商为
    {: .zh }

    \[
    \tau(x)=\frac{f(x)-f(0)}{x}
    =\frac{1}{x}\left(\frac{\sqrt{1+x}-\sqrt{1-x}}{x}-1\right)
    =\frac{\sqrt{1+x}-\sqrt{1-x}-x}{x^2}.
    \]

    Le développement limité à l'ordre \(2\) en \(0\) donne
    {: .fr-exo }

    在 \(0\) 处作二阶局部展开（développement limité）得到
    {: .zh }

    \[
    \sqrt{1+x}=1+\frac{x}{2}-\frac{x^2}{8}+o(x^2),
    \qquad
    \sqrt{1-x}=1-\frac{x}{2}-\frac{x^2}{8}+o(x^2),
    \]

    d'où, en soustrayant,
    {: .fr-exo }

    两式相减得
    {: .zh }

    \[
    \sqrt{1+x}-\sqrt{1-x}=x+o(x^2).
    \]

    Par suite \(\tau(x)=\dfrac{o(x^2)}{x^2}=o(1)\longrightarrow0\). Donc
    {: .fr-exo }

    于是 \(\tau(x)=\dfrac{o(x^2)}{x^2}=o(1)\longrightarrow0\)。因此
    {: .zh }

    \[
    \boxed{\ f \text{ est dérivable en } 0\ \text{et}\ f'(0)=0.\ }
    \]

    <strong>(c\)</strong> Pour \(x\neq0\), le taux d'accroissement vaut
    {: .fr-exo }

    <strong>(c\)</strong> 对 \(x\neq0\)，差商为
    {: .zh }

    \[
    \tau(x)=\frac{f(x)-f(0)}{x}=\frac{\cos(1/x)}{\ln|x|}.
    \]

    Comme \(\left|\cos(1/x)\right|\leqslant1\) et \(\ln|x|\longrightarrow-\infty\) lorsque \(x\to0\), on a \(\tau(x)\to0\). Donc
    {: .fr-exo }

    由于 \(\left|\cos(1/x)\right|\leqslant1\)，且当 \(x\to0\) 时 \(\ln|x|\longrightarrow-\infty\)，故 \(\tau(x)\to0\)。因此
    {: .zh }

    \[
    \boxed{\ f \text{ est dérivable en } 0\ \text{et}\ f'(0)=0.\ }
    \]

    <p class="cqfd">∎</p>

### Exercice 2 <span class="heading-zh">练习 2</span>

<p class="exo-type">Limite de dérivée　导数的极限</p>

Soit \(f:\mathbb R\to\mathbb R\) définie par \(\forall x\neq0\), \(f(x)=x^2\cos\frac1x\) et \(f(0)=0\).
{: .fr-exo }

设 \(f:\mathbb R\to\mathbb R\) 定义为：\(\forall x\neq0\)，\(f(x)=x^2\cos\frac1x\)，且 \(f(0)=0\)。
{: .zh }

<strong>1.</strong> Montrer que \(f\) est dérivable en \(0\).
{: .fr-exo }

<strong>1.</strong> 证明 \(f\) 在 \(0\) 处可导。
{: .zh }

<strong>2.</strong> Montrer que \(f\) est dérivable sur \(\mathbb R\), mais que \(f'\) n'admet pas de limite en \(0\).
{: .fr-exo }

<strong>2.</strong> 证明 \(f\) 在 \(\mathbb R\) 上可导，但 \(f'\) 在 \(0\) 处没有极限。
{: .zh }

!!! sol ""

    <strong>Solution.</strong> <strong>1.</strong> Pour \(x\neq0\), le taux d'accroissement vaut
    {: .fr-exo }

    <strong>解.</strong> <strong>1.</strong> 对 \(x\neq0\)，差商为
    {: .zh }

    \[
    \frac{f(x)-f(0)}{x}=\frac{x^2\cos(1/x)}{x}=x\cos\frac1x .
    \]

    Comme \(\left|\cos(1/x)\right|\leqslant1\), on a \(\left|x\cos\frac1x\right|\leqslant|x|\longrightarrow0\) quand \(x\to0\). Par conséquent
    {: .fr-exo }

    由于 \(\left|\cos(1/x)\right|\leqslant1\)，当 \(x\to0\) 时 \(\left|x\cos\frac1x\right|\leqslant|x|\longrightarrow0\)。因此
    {: .zh }

    \[
    \boxed{\ f \text{ est dérivable en } 0\ \text{et}\ f'(0)=0.\ }
    \]

    <strong>2.</strong> Sur \(\mathbb R^*\), \(f\) est dérivable comme produit et composée de fonctions dérivables, et, en utilisant \(\left(\cos\frac1x\right)'=\frac{1}{x^2}\sin\frac1x\),
    {: .fr-exo }

    <strong>2.</strong> 在 \(\mathbb R^*\) 上，\(f\) 作为可导函数的乘积与复合是可导的；利用 \(\left(\cos\frac1x\right)'=\frac{1}{x^2}\sin\frac1x\) 得
    {: .zh }

    \[
    f'(x)=2x\cos\frac1x+x^2\cdot\frac{1}{x^2}\sin\frac1x
    =2x\cos\frac1x+\sin\frac1x .
    \]

    Or \(2x\cos\frac1x\longrightarrow0\) tandis que \(\sin\frac1x\) n'a pas de limite en \(0\) : en effet, pour \(x_n=\frac{1}{n\pi}\to0\) on a \(\sin\frac1{x_n}=0\), et pour \(y_n=\frac{1}{\pi/2+2n\pi}\to0\) on a \(\sin\frac1{y_n}=1\). Ainsi \(f'\) n'admet pas de limite en \(0\).
    {: .fr-exo }

    而 \(2x\cos\frac1x\longrightarrow0\)，但 \(\sin\frac1x\) 在 \(0\) 处没有极限：事实上，取 \(x_n=\frac{1}{n\pi}\to0\) 有 \(\sin\frac1{x_n}=0\)，取 \(y_n=\frac{1}{\pi/2+2n\pi}\to0\) 有 \(\sin\frac1{y_n}=1\)。因此 \(f'\) 在 \(0\) 处没有极限。
    {: .zh }

    Conclusion : \(f\) est dérivable sur \(\mathbb R\), mais \(f'\) n'a pas de limite en \(0\).
    {: .fr-exo }

    结论：\(f\) 在 \(\mathbb R\) 上可导，但 \(f'\) 在 \(0\) 处没有极限。
    {: .zh }

    <p class="cqfd">∎</p>

### Exercice 3 <span class="heading-zh">练习 3</span>

<p class="exo-type">Approximation et dérivée　近似与导数</p>

<strong>1.</strong> Dans cette question, on souhaite étudier l'erreur de l'approximation \(\sqrt{10001}\approx100\).
{: .fr-exo }

<strong>1.</strong> 本题研究近似 \(\sqrt{10001}\approx100\) 的误差。
{: .zh }

<strong>(a)</strong> À l'aide d'un développement limité à l'ordre \(1\), donner une valeur approchée de l'erreur \(\sqrt{10001}-100\).
{: .fr-exo }

<strong>(a)</strong> 利用一阶局部展开，给出误差 \(\sqrt{10001}-100\) 的近似值。
{: .zh }

<strong>(b)</strong> En utilisant l'inégalité des accroissements finis, déterminer une majoration de l'erreur \(\sqrt{10001}-100\).
{: .fr-exo }

<strong>(b)</strong> 利用有限增量不等式，给出误差 \(\sqrt{10001}-100\) 的一个上界。
{: .zh }

<strong>2.</strong> Répondre aux mêmes questions pour les approximations \(\dfrac{1}{0{,}999^2}\approx1\) et \(\cos1\approx\dfrac12\).
{: .fr-exo }

<strong>2.</strong> 对近似 \(\dfrac{1}{0{,}999^2}\approx1\) 与 \(\cos1\approx\dfrac12\) 回答同样的问题。
{: .zh }

!!! sol ""

    <strong>Solution.</strong> <strong>1.</strong> (a) Posons \(f(x)=\sqrt x\) et \(a=10^4\), \(h=1\). Pour \(x>0\), \(f'(x)=\dfrac{1}{2\sqrt x}\), et le développement limité à l'ordre \(1\) en \(a\) s'écrit
    {: .fr-exo }

    <strong>解.</strong> <strong>1.</strong> (a) 令 \(f(x)=\sqrt x\)，\(a=10^4\)，\(h=1\)。对 \(x>0\) 有 \(f'(x)=\dfrac{1}{2\sqrt x}\)，在 \(a\) 处的一阶局部展开为
    {: .zh }

    \[
    f(a+h)=f(a)+f'(a)h+o(h).
    \]

    Donc, avec \(a+h=10001\) et \(h=1\),
    {: .fr-exo }

    故取 \(a+h=10001\)、\(h=1\) 得
    {: .zh }

    \[
    \sqrt{10001}=100+\frac{1}{2\sqrt{10000}}+o(1)
    =100+\frac{1}{200}+o(1).
    \]

    L'erreur vaut donc approximativement
    {: .fr-exo }

    于是误差的近似值为
    {: .zh }

    \[
    \boxed{\ \sqrt{10001}-100\approx\frac{1}{200}=5\cdot10^{-3}=0{,}005.\ }
    \]

    <strong>(b)</strong> La fonction \(f\) est continue sur \([10000,10001]\) et dérivable sur \(]10000,10001[\). De plus \(f''(x)=-\dfrac{1}{4x^{3/2}}<0\), donc \(f'\) est décroissante. L'inégalité des accroissements finis donne
    {: .fr-exo }

    <strong>(b)</strong> \(f\) 在 \([10000,10001]\) 上连续、在 \(]10000,10001[\) 上可导。又 \(f''(x)=-\dfrac{1}{4x^{3/2}}<0\)，故 \(f'\) 递减。由有限增量不等式（inégalité des accroissements finis）得
    {: .zh }

    \[
    \left|\sqrt{10001}-100\right|
    =\left|f(10001)-f(10000)\right|
    \leqslant\sup_{[10000,10001]}|f'|\cdot1
    =f'(10000)=\frac{1}{200}.
    \]

    Ainsi l'erreur est majorée par \(0{,}005\).
    {: .fr-exo }

    因此误差不超过 \(0{,}005\)。
    {: .zh }

    <strong>2.</strong> <em>Pour \(\dfrac{1}{0{,}999^2}\approx1\).</em> Posons \(f(x)=x^{-2}\), \(a=1\), \(h=-10^{-3}\). Alors \(f'(x)=-2x^{-3}\) et \(f'(1)=-2\).
    {: .fr-exo }

    <strong>2.</strong> <em>对 \(\dfrac{1}{0{,}999^2}\approx1\)。</em> 令 \(f(x)=x^{-2}\)，\(a=1\)，\(h=-10^{-3}\)，则 \(f'(x)=-2x^{-3}\)，\(f'(1)=-2\)。
    {: .zh }

    (a) Le développement limité à l'ordre \(1\) donne
    {: .fr-exo }

    (a) 一阶局部展开给出
    {: .zh }

    \[
    f(1+h)=f(1)+f'(1)h+o(h)=1+2\cdot10^{-3}+o(10^{-3}),
    \]

    d'où l'erreur approchée
    {: .fr-exo }

    由此得到误差近似值
    {: .zh }

    \[
    \boxed{\ \frac{1}{0{,}999^2}-1\approx2\cdot10^{-3}=0{,}002.\ }
    \]

    <strong>(b)</strong> Sur \([0{,}999,1]\), on a \(|f'(x)|=\dfrac{2}{x^3}\leqslant\dfrac{2}{0{,}999^3}\). L'inégalité des accroissements finis donne donc
    {: .fr-exo }

    <strong>(b)</strong> 在 \([0{,}999,1]\) 上，\(|f'(x)|=\dfrac{2}{x^3}\leqslant\dfrac{2}{0{,}999^3}\)。由有限增量不等式得
    {: .zh }

    \[
    \left|\frac{1}{0{,}999^2}-1\right|
    \leqslant\frac{2}{0{,}999^3}\cdot10^{-3}
    \approx2{,}01\cdot10^{-3}.
    \]

    <em>Pour \(\cos1\approx\dfrac12\).</em> Posons \(f(x)=\cos x\) et \(a=\dfrac{\pi}{3}\) (car \(\cos\dfrac{\pi}{3}=\dfrac12\)), de sorte que \(1=a+h\) avec \(h=1-\dfrac{\pi}{3}\).
    {: .fr-exo }

    <em>对 \(\cos1\approx\dfrac12\)。</em> 令 \(f(x)=\cos x\)，\(a=\dfrac{\pi}{3}\)（因 \(\cos\dfrac{\pi}{3}=\dfrac12\)），于是 \(1=a+h\)，其中 \(h=1-\dfrac{\pi}{3}\)。
    {: .zh }

    (a) Le développement limité à l'ordre \(1\) en \(\dfrac{\pi}{3}\) donne
    {: .fr-exo }

    (a) 在 \(\dfrac{\pi}{3}\) 处的一阶局部展开给出
    {: .zh }

    \[
    \cos\left(\frac{\pi}{3}+h\right)
    =\frac12-\sin\frac{\pi}{3}\,h+o(h),
    \]

    d'où l'erreur approchée
    {: .fr-exo }

    由此得到误差近似值
    {: .zh }

    \[
    \boxed{\ \cos1-\frac12\approx
    -\frac{\sqrt3}{2}\left(1-\frac{\pi}{3}\right)
    =\frac{\sqrt3}{2}\left(\frac{\pi}{3}-1\right)
    \approx4{,}09\cdot10^{-2}.\ }
    \]

    <strong>(b)</strong> L'intervalle d'extrémités \(1\) et \(\dfrac{\pi}{3}\) est contenu dans \([0,\dfrac{\pi}{2}]\), où \(|\sin x|\leqslant\sin\dfrac{\pi}{3}=\dfrac{\sqrt3}{2}\) (la fonction sinus est croissante sur cet intervalle). L'inégalité des accroissements finis donne donc
    {: .fr-exo }

    <strong>(b)</strong> 以 \(1\) 与 \(\dfrac{\pi}{3}\) 为端点的区间包含于 \([0,\dfrac{\pi}{2}]\)，在其上 \(|\sin x|\leqslant\sin\dfrac{\pi}{3}=\dfrac{\sqrt3}{2}\)（\(\sin\) 在此区间上递增）。由有限增量不等式得
    {: .zh }

    \[
    \left|\cos1-\frac12\right|
    \leqslant\frac{\sqrt3}{2}\left(\frac{\pi}{3}-1\right)
    \approx4{,}09\cdot10^{-2}.
    \]

    <p class="cqfd">∎</p>

### Exercice 4 <span class="heading-zh">练习 4</span>

<p class="exo-type">Accroissements finis　有限增量</p>

Soit \(a<b\) et \(f:[a,b]\to\mathbb R\) continue sur \([a,b]\) et deux fois dérivable sur \(]a,b[\) telle que \(\forall x\in\,]a,b[\), \(f''(x)>0\).
{: .fr-exo }

设 \(a<b\)，\(f:[a,b]\to\mathbb R\) 在 \([a,b]\) 上连续、在 \(]a,b[\) 上二阶可导，且 \(\forall x\in\,]a,b[\)，\(f''(x)>0\)。
{: .zh }

<strong>1.</strong> Soit \(c=\dfrac{a+b}{2}\).
{: .fr-exo }

<strong>1.</strong> 设 \(c=\dfrac{a+b}{2}\)。
{: .zh }

<strong>(a)</strong> Montrer qu'il existe \(\alpha\in\,]a,c[\) tel que \(f'(\alpha)=\dfrac{f(c)-f(a)}{c-a}\), et \(\beta\in\,]c,b[\) tel que \(f'(\beta)=\dfrac{f(b)-f(c)}{b-c}\).
{: .fr-exo }

<strong>(a)</strong> 证明存在 \(\alpha\in\,]a,c[\) 使 \(f'(\alpha)=\dfrac{f(c)-f(a)}{c-a}\)，并存在 \(\beta\in\,]c,b[\) 使 \(f'(\beta)=\dfrac{f(b)-f(c)}{b-c}\)。
{: .zh }

<strong>(b)</strong> En déduire que \(f\left(\dfrac{a+b}{2}\right)<\dfrac{f(a)+f(b)}{2}\).
{: .fr-exo }

<strong>(b)</strong> 由此推出 \(f\left(\dfrac{a+b}{2}\right)<\dfrac{f(a)+f(b)}{2}\)。
{: .zh }

<strong>2.</strong> Soit \(\lambda\in\,]0,1[\). En raisonnant comme à la question \(1\), montrer que
{: .fr-exo }

<strong>2.</strong> 设 \(\lambda\in\,]0,1[\)。仿照第 1 问的推理，证明
{: .zh }

\[
f(\lambda a+(1-\lambda)b)<\lambda f(a)+(1-\lambda)f(b).
\]

!!! sol ""

    <strong>Solution.</strong> <strong>1.</strong> (a) La fonction \(f\) est continue sur \([a,c]\) et dérivable sur \(]a,c[\). D'après l'égalité des accroissements finis (théorème des accroissements finis sous forme d'égalité), il existe \(\alpha\in\,]a,c[\) tel que \(f'(\alpha)=\dfrac{f(c)-f(a)}{c-a}\).
    {: .fr-exo }

    <strong>解.</strong> <strong>1.</strong> (a) \(f\) 在 \([a,c]\) 上连续、在 \(]a,c[\) 上可导。由有限增量等式（égalité des accroissements finis，即拉格朗日中值定理），存在 \(\alpha\in\,]a,c[\) 使 \(f'(\alpha)=\dfrac{f(c)-f(a)}{c-a}\)。
    {: .zh }

    De même, \(f\) est continue sur \([c,b]\) et dérivable sur \(]c,b[\) : il existe \(\beta\in\,]c,b[\) tel que \(f'(\beta)=\dfrac{f(b)-f(c)}{b-c}\).
    {: .fr-exo }

    同样，\(f\) 在 \([c,b]\) 上连续、在 \(]c,b[\) 上可导：存在 \(\beta\in\,]c,b[\) 使 \(f'(\beta)=\dfrac{f(b)-f(c)}{b-c}\)。
    {: .zh }

    <strong>(b)</strong> Comme \(f''>0\) sur \(]a,b[\), la fonction \(f'\) est <strong>strictement croissante</strong> sur \(]a,b[\). Or \(\alpha<c<\beta\), donc \(\alpha<\beta\) et
    {: .fr-exo }

    <strong>(b)</strong> 由于在 \(]a,b[\) 上 \(f''>0\)，函数 \(f'\) 在 \(]a,b[\) 上<strong>严格递增</strong>。而 \(\alpha<c<\beta\)，故 \(\alpha<\beta\)，从而
    {: .zh }

    \[
    f'(\alpha)<f'(\beta),
    \qquad\text{c'est-à-dire}\qquad
    \frac{f(c)-f(a)}{c-a}<\frac{f(b)-f(c)}{b-c}.
    \]

    Comme \(c-a=b-c=\dfrac{b-a}{2}>0\), on en déduit \(f(c)-f(a)<f(b)-f(c)\), puis \(2f(c)<f(a)+f(b)\), c'est-à-dire
    {: .fr-exo }

    因 \(c-a=b-c=\dfrac{b-a}{2}>0\)，由此推出 \(f(c)-f(a)<f(b)-f(c)\)，进而 \(2f(c)<f(a)+f(b)\)，即
    {: .zh }

    \[
    \boxed{\ f\left(\frac{a+b}{2}\right)<\frac{f(a)+f(b)}{2}.\ }
    \]

    <strong>2.</strong> Soit \(\lambda\in\,]0,1[\) et \(c=\lambda a+(1-\lambda)b\). Alors \(c-a=(1-\lambda)(b-a)>0\) et \(b-c=\lambda(b-a)>0\). L'égalité des accroissements finis sur \([a,c]\) et sur \([c,b]\) fournit \(\alpha\in\,]a,c[\) et \(\beta\in\,]c,b[\) tels que
    {: .fr-exo }

    <strong>2.</strong> 设 \(\lambda\in\,]0,1[\)，\(c=\lambda a+(1-\lambda)b\)。则 \(c-a=(1-\lambda)(b-a)>0\)，\(b-c=\lambda(b-a)>0\)。在 \([a,c]\) 与 \([c,b]\) 上分别使用有限增量等式，得到 \(\alpha\in\,]a,c[\) 与 \(\beta\in\,]c,b[\) 使
    {: .zh }

    \[
    f'(\alpha)=\frac{f(c)-f(a)}{c-a},
    \qquad
    f'(\beta)=\frac{f(b)-f(c)}{b-c}.
    \]

    Comme \(f'\) est strictement croissante et \(\alpha<\beta\), on a \(f'(\alpha)<f'(\beta)\), soit
    {: .fr-exo }

    由于 \(f'\) 严格递增且 \(\alpha<\beta\)，有 \(f'(\alpha)<f'(\beta)\)，即
    {: .zh }

    \[
    \frac{f(c)-f(a)}{(1-\lambda)(b-a)}
    <\frac{f(b)-f(c)}{\lambda(b-a)}.
    \]

    En multipliant par \(\lambda(1-\lambda)(b-a)>0\), il vient \(\lambda\bigl(f(c)-f(a)\bigr)<(1-\lambda)\bigl(f(b)-f(c)\bigr)\). En développant et en regroupant les termes en \(f(c)\), on obtient \([\lambda+(1-\lambda)]f(c)<\lambda f(a)+(1-\lambda)f(b)\), c'est-à-dire
    {: .fr-exo }

    两边乘以 \(\lambda(1-\lambda)(b-a)>0\)，得 \(\lambda\bigl(f(c)-f(a)\bigr)<(1-\lambda)\bigl(f(b)-f(c)\bigr)\)。展开并合并含 \(f(c)\) 的项，得 \([\lambda+(1-\lambda)]f(c)<\lambda f(a)+(1-\lambda)f(b)\)，即
    {: .zh }

    \[
    \boxed{f(\lambda a+(1-\lambda)b)<\lambda f(a)+(1-\lambda)f(b).}
    \]

    On a ainsi démontré que \(f\) est <strong>strictement convexe</strong> sur \([a,b]\).
    {: .fr-exo }

    这样便证明了 \(f\) 在 \([a,b]\) 上<strong>严格凸</strong>。
    {: .zh }

    <p class="cqfd">∎</p>

### Exercice 5 <span class="heading-zh">练习 5</span>

<p class="exo-type">Racines de dérivée de polynôme　多项式导数的根</p>

Soit \(n\in\mathbb N^*\). Soit \(P\in\mathbb R_n[X]\) avec \(n\) racines réelles distinctes deux à deux.
{: .fr-exo }

设 \(n\in\mathbb N^*\)。设 \(P\in\mathbb R_n[X]\) 有 \(n\) 个两两互异的实根。
{: .zh }

<strong>1.</strong> Montrer que \(P'\) possède \((n-1)\) racines réelles distinctes.
{: .fr-exo }

<strong>1.</strong> 证明 \(P'\) 有 \((n-1)\) 个互异实根。
{: .zh }

<strong>2.</strong> En déduire que \(P^2+1\) n'a que des racines simples dans \(\mathbb C\).
{: .fr-exo }

<strong>2.</strong> 由此推出 \(P^2+1\) 在 \(\mathbb C\) 中只有单根。
{: .zh }

!!! sol ""

    <strong>Solution.</strong> <strong>1.</strong> Notons \(r_1<r_2<\cdots<r_n\) les \(n\) racines réelles distinctes de \(P\). Pour chaque \(i\in\{1,\dots,n-1\}\), \(P\) est continue sur \([r_i,r_{i+1}]\), dérivable sur \(]r_i,r_{i+1}[\) et \(P(r_i)=P(r_{i+1})=0\). D'après le <strong>théorème de Rolle</strong>, il existe \(c_i\in\,]r_i,r_{i+1}[\) tel que \(P'(c_i)=0\).
    {: .fr-exo }

    <strong>解.</strong> <strong>1.</strong> 记 \(r_1<r_2<\cdots<r_n\) 为 \(P\) 的 \(n\) 个互异实根。对每个 \(i\in\{1,\dots,n-1\}\)，\(P\) 在 \([r_i,r_{i+1}]\) 上连续、在 \(]r_i,r_{i+1}[\) 上可导，且 \(P(r_i)=P(r_{i+1})=0\)。由<strong>罗尔定理</strong>（théorème de Rolle），存在 \(c_i\in\,]r_i,r_{i+1}[\) 使 \(P'(c_i)=0\)。
    {: .zh }

    Les intervalles \(]r_i,r_{i+1}[\) sont deux à deux disjoints, donc \(c_1<c_2<\cdots<c_{n-1}\) sont distincts. Ainsi \(P'\) possède au moins \(n-1\) racines réelles distinctes. Comme \(\deg P'=n-1\), ce sont exactement ses racines, et elles sont simples.
    {: .fr-exo }

    区间 \(]r_i,r_{i+1}[\) 两两不交，故 \(c_1<c_2<\cdots<c_{n-1}\) 互不相同。于是 \(P'\) 至少有 \(n-1\) 个互异实根。由于 \(\deg P'=n-1\)，这些恰好是 \(P'\) 的全部根，且都是单根。
    {: .zh }

    <strong>2.</strong> Soit \(z\in\mathbb C\) une racine multiple de \(P^2+1\). Alors
    {: .fr-exo }

    <strong>2.</strong> 设 \(z\in\mathbb C\) 是 \(P^2+1\) 的一个重根。则
    {: .zh }

    \[
    (P^2+1)(z)=0
    \qquad\text{et}\qquad
    (P^2+1)'(z)=2P(z)P'(z)=0.
    \]

    La première égalité donne \(P(z)^2=-1\), donc \(P(z)\neq0\) ; par suite \(P'(z)=0\). D'après la question \(1\), les racines de \(P'\) sont exactement les \(n-1\) réels \(c_i\) ; donc \(z\in\mathbb R\). Mais alors \(P(z)\in\mathbb R\) et \(P(z)^2=-1\), ce qui est impossible.
    {: .fr-exo }

    第一式给出 \(P(z)^2=-1\)，故 \(P(z)\neq0\)；从而 \(P'(z)=0\)。由第 1 问，\(P'\) 的根恰好是 \(n-1\) 个实数 \(c_i\)，所以 \(z\in\mathbb R\)。但此时 \(P(z)\in\mathbb R\)，而 \(P(z)^2=-1\)，矛盾。
    {: .zh }

    Ainsi \(P^2+1\) n'a aucune racine multiple : toutes ses racines sont simples dans \(\mathbb C\) (il y en a \(2n\), comptées avec multiplicité, d'après le théorème de d'Alembert-Gauss).
    {: .fr-exo }

    于是 \(P^2+1\) 没有重根：它在 \(\mathbb C\) 中的所有根都是单根（由达朗贝尔–高斯定理，计重数共有 \(2n\) 个根）。
    {: .zh }

    <p class="cqfd">∎</p>

!!! warning "Vocabulaire clé&nbsp;&nbsp;重点词汇<br><span class='zh-title'>第一部分（Exercices à préparer）核心术语</span>"

    - <strong>dérivabilité en un point</strong>：在某点可导
    - <strong>taux d'accroissement</strong>：差商（增量比）
    - <strong>dérivée à droite / à gauche</strong>：右导数 / 左导数
    - <strong>développement limité (DL)</strong>：局部展开式（泰勒展开）
    - <strong>inégalité des accroissements finis (IAF)</strong>：有限增量不等式
    - <strong>égalité des accroissements finis (EAF)</strong>：有限增量等式（拉格朗日中值定理）
    - <strong>théorème de Rolle</strong>：罗尔定理
    - <strong>fonction deux fois dérivable</strong>：二阶可导函数
    - <strong>racine simple / racine multiple</strong>：单根 / 重根
    - <strong>racines réelles distinctes deux à deux</strong>：两两互异的实根
    - <strong>majoration de l'erreur</strong>：误差上界
    - <strong>valeur approchée</strong>：近似值
    - <strong>strictement croissante</strong>：严格递增
    - <strong>strictement convexe</strong>：严格凸
    - <strong>en déduire</strong>：由此推出
    - <strong>conclure</strong>：得出结论

## Exercices supplémentaires <span class="heading-zh">补充练习</span>

### Exercice 6 <span class="heading-zh">练习 6</span>

<p class="exo-type">Convergence de suite　数列的收敛</p>

On considère la suite \((u_n)\) définie par \(u_0=0\) et la relation de récurrence \(\forall n\in\mathbb N\), \(u_{n+1}=\cos(u_n)\).
{: .fr-exo }

考虑由 \(u_0=0\) 及递推关系 \(\forall n\in\mathbb N\)，\(u_{n+1}=\cos(u_n)\) 定义的数列 \((u_n)\)。
{: .zh }

<strong>1.</strong> Montrer que \(\forall n\in\mathbb N\), \(u_n\in[0,1]\).
{: .fr-exo }

<strong>1.</strong> 证明 \(\forall n\in\mathbb N\)，\(u_n\in[0,1]\)。
{: .zh }

<strong>2.</strong> Montrer que l'équation \(\cos x=x\) d'inconnue \(x\in\mathbb R\) admet une unique solution notée \(\alpha\) et que \(\alpha\in[0,1]\).
{: .fr-exo }

<strong>2.</strong> 证明方程 \(\cos x=x\)（未知量 \(x\in\mathbb R\)）有唯一解，记为 \(\alpha\)，且 \(\alpha\in[0,1]\)。
{: .zh }

<strong>3.</strong> Montrer que \(\forall n\in\mathbb N\), \(|u_{n+1}-\alpha|\leqslant\sin(1)|u_n-\alpha|\).
{: .fr-exo }

<strong>3.</strong> 证明 \(\forall n\in\mathbb N\)，\(|u_{n+1}-\alpha|\leqslant\sin(1)|u_n-\alpha|\)。
{: .zh }

<strong>4.</strong> En déduire que \((u_n)\) converge exponentiellement vers \(\alpha\).
{: .fr-exo }

<strong>4.</strong> 由此推出 \((u_n)\) 指数收敛于 \(\alpha\)。
{: .zh }

!!! sol ""

    <strong>Solution.</strong> <strong>1.</strong> Montrons par récurrence que \(u_n\in[0,1]\). <em>Initialisation :</em> \(u_0=0\in[0,1]\). <em>Hérédité :</em> supposons \(u_n\in[0,1]\). La fonction \(\cos\) est décroissante sur \([0,1]\) (car \(1<\frac{\pi}{2}\)), donc
    {: .fr-exo }

    <strong>解.</strong> <strong>1.</strong> 用归纳法证明 \(u_n\in[0,1]\)。<em>初始：</em>\(u_0=0\in[0,1]\)。<em>递推：</em>设 \(u_n\in[0,1]\)。函数 \(\cos\) 在 \([0,1]\) 上递减（因 \(1<\frac{\pi}{2}\)），故
    {: .zh }

    \[
    \cos(1)\leqslant\cos(u_n)\leqslant\cos(0)=1 .
    \]

    Comme \(\cos(1)>0\), on a \(u_{n+1}=\cos(u_n)\in[\cos1,1]\subset[0,1]\). La propriété est donc vraie pour tout \(n\in\mathbb N\).
    {: .fr-exo }

    由于 \(\cos(1)>0\)，有 \(u_{n+1}=\cos(u_n)\in[\cos1,1]\subset[0,1]\)。故该性质对一切 \(n\in\mathbb N\) 成立。
    {: .zh }

    <strong>2.</strong> Posons \(g(x)=\cos x-x\), continue sur \(\mathbb R\). On a \(g(0)=1>0\) et \(g(1)=\cos1-1<0\). Par le <strong>théorème des valeurs intermédiaires</strong>, il existe \(\alpha\in\,]0,1[\) tel que \(g(\alpha)=0\).
    {: .fr-exo }

    <strong>2.</strong> 令 \(g(x)=\cos x-x\)，它在 \(\mathbb R\) 上连续。有 \(g(0)=1>0\)，\(g(1)=\cos1-1<0\)。由<strong>介值定理</strong>（théorème des valeurs intermédiaires），存在 \(\alpha\in\,]0,1[\) 使 \(g(\alpha)=0\)。
    {: .zh }

    <em>Unicité.</em> Pour tout \(x\in\mathbb R\), \(g'(x)=-\sin x-1\leqslant0\), et \(g'\) ne s'annule qu'en des points isolés \(x=-\frac{\pi}{2}+2k\pi\) (\(k\in\mathbb Z\)). La fonction \(g\) est donc strictement décroissante sur \(\mathbb R\) : elle s'annule au plus une fois. La solution \(\alpha\) est donc unique, et \(\alpha\in\,]0,1[\).
    {: .fr-exo }

    <em>唯一性。</em> 对一切 \(x\in\mathbb R\)，\(g'(x)=-\sin x-1\leqslant0\)，且 \(g'\) 只在孤立点 \(x=-\frac{\pi}{2}+2k\pi\)（\(k\in\mathbb Z\)）处为零。因此 \(g\) 在 \(\mathbb R\) 上严格递减：至多有一个零点。故解 \(\alpha\) 唯一，且 \(\alpha\in\,]0,1[\)。
    {: .zh }

    <strong>3.</strong> Soit \(n\in\mathbb N\). Les nombres \(u_n\) et \(\alpha\) appartiennent à \([0,1]\). Par l'inégalité des accroissements finis appliquée à \(\cos\) sur l'intervalle d'extrémités \(u_n\) et \(\alpha\), il existe \(\xi\) entre \(u_n\) et \(\alpha\) tel que
    {: .fr-exo }

    <strong>3.</strong> 设 \(n\in\mathbb N\)。数 \(u_n\) 与 \(\alpha\) 都属于 \([0,1]\)。在以 \(u_n\) 与 \(\alpha\) 为端点的区间上对 \(\cos\) 应用有限增量不等式，存在介于 \(u_n\) 与 \(\alpha\) 之间的 \(\xi\) 使得
    {: .zh }

    \[
    |u_{n+1}-\alpha|
    =|\cos(u_n)-\cos\alpha|
    =|\sin\xi|\,|u_n-\alpha| .
    \]

    Or \(\xi\in[0,1]\) et \(\sin\) est croissante sur \([0,1]\subset[0,\frac{\pi}{2}]\), donc \(|\sin\xi|\leqslant\sin(1)\). D'où
    {: .fr-exo }

    而 \(\xi\in[0,1]\)，且 \(\sin\) 在 \([0,1]\subset[0,\frac{\pi}{2}]\) 上递增，故 \(|\sin\xi|\leqslant\sin(1)\)。于是
    {: .zh }

    \[
    \boxed{\ |u_{n+1}-\alpha|\leqslant\sin(1)\,|u_n-\alpha|.\ }
    \]

    <strong>4.</strong> Par récurrence, on en déduit
    {: .fr-exo }

    <strong>4.</strong> 由归纳法可得
    {: .zh }

    \[
    |u_n-\alpha|\leqslant\sin(1)^n\,|u_0-\alpha|
    =\alpha\,\sin(1)^n .
    \]

    Comme \(0<\sin(1)<1\) (car \(1<\frac{\pi}{2}\)), on a \(\sin(1)^n\longrightarrow0\), donc \(u_n\longrightarrow\alpha\). La convergence est <strong>exponentielle</strong> (géométrique de raison \(\sin1<1\)) :
    {: .fr-exo }

    由于 \(0<\sin(1)<1\)（因 \(1<\frac{\pi}{2}\)），有 \(\sin(1)^n\longrightarrow0\)，故 \(u_n\longrightarrow\alpha\)。收敛是<strong>指数式</strong>的（公比为 \(\sin1<1\) 的几何收敛）：
    {: .zh }

    \[
    \boxed{\ |u_n-\alpha|\leqslant\alpha\,(\sin1)^n
    \xrightarrow[n\to+\infty]{}0.\ }
    \]

    <p class="cqfd">∎</p>

### Exercice 7 <span class="heading-zh">练习 7</span>

<p class="exo-type">Étude de fonction　函数研究</p>

Soit \(f:\mathbb R_+^*\to\mathbb R\) définie par \(\forall x>0\), \(f(x)=x^{1+\frac1x}\).
{: .fr-exo }

设 \(f:\mathbb R_+^*\to\mathbb R\) 定义为 \(\forall x>0\)，\(f(x)=x^{1+\frac1x}\)。
{: .zh }

<strong>1.</strong> Montrer que \(f\) se prolonge par continuité en \(0\). On note encore \(f:\mathbb R_+\to\mathbb R\) ce prolongement. Étudier la dérivabilité de \(f\) en \(0\).
{: .fr-exo }

<strong>1.</strong> 证明 \(f\) 可连续延拓到 \(0\)。仍记这一延拓为 \(f:\mathbb R_+\to\mathbb R\)。研究 \(f\) 在 \(0\) 处的可导性。
{: .zh }

<strong>2.</strong> Calculer la dérivée de \(f\) sur \(\mathbb R_+^*\).
{: .fr-exo }

<strong>2.</strong> 计算 \(f\) 在 \(\mathbb R_+^*\) 上的导数。
{: .zh }

<strong>3.</strong> (a) Montrer que \(\forall x\in\mathbb R_+^*\), \(\ln x\leqslant x-1\). (b) En déduire le tableau de variation de \(f\).
{: .fr-exo }

<strong>3.</strong> (a) 证明 \(\forall x\in\mathbb R_+^*\)，\(\ln x\leqslant x-1\)。(b) 由此推出 \(f\) 的变化表。
{: .zh }

<strong>4.</strong> Calculer les limites \(\lim\limits_{x\to+\infty}f(x)\), \(\lim\limits_{x\to+\infty}\dfrac{f(x)}{x}\) puis \(\lim\limits_{x\to+\infty}f(x)-x\).
{: .fr-exo }

<strong>4.</strong> 计算极限 \(\lim\limits_{x\to+\infty}f(x)\)、\(\lim\limits_{x\to+\infty}\dfrac{f(x)}{x}\) 以及 \(\lim\limits_{x\to+\infty}f(x)-x\)。
{: .zh }

!!! sol ""

    <strong>Solution.</strong> <strong>1.</strong> Pour \(x>0\), on écrit
    {: .fr-exo }

    <strong>解.</strong> <strong>1.</strong> 对 \(x>0\)，可写
    {: .zh }

    \[
    f(x)=x^{1+\frac1x}
    =\exp\left[\left(1+\frac1x\right)\ln x\right],
    \qquad
    \left(1+\frac1x\right)\ln x=\ln x+\frac{\ln x}{x}.
    \]

    Or \(\dfrac{\ln x}{x}\longrightarrow-\infty\) quand \(x\to0^+\), donc \(\left(1+\frac1x\right)\ln x\longrightarrow-\infty\) et, par continuité de l'exponentielle, \(f(x)\longrightarrow0\). Ainsi \(f\) se prolonge par continuité en \(0\) en posant \(f(0)=0\).
    {: .fr-exo }

    而当 \(x\to0^+\) 时 \(\dfrac{\ln x}{x}\longrightarrow-\infty\)，故 \(\left(1+\frac1x\right)\ln x\longrightarrow-\infty\)；由指数函数的连续性，\(f(x)\longrightarrow0\)。因此令 \(f(0)=0\) 即得 \(f\) 在 \(0\) 处的连续延拓。
    {: .zh }

    Dérivabilité en \(0\) : le taux d'accroissement vaut
    {: .fr-exo }

    在 \(0\) 处的可导性：差商为
    {: .zh }

    \[
    \frac{f(x)-f(0)}{x}=\frac{f(x)}{x}
    =\exp\left(\frac{\ln x}{x}\right)
    \xrightarrow[x\to0^+]{}0,
    \]

    car \(\dfrac{\ln x}{x}\longrightarrow-\infty\). Donc \(f\) est dérivable à droite en \(0\), avec \(f'(0)=0\).
    {: .fr-exo }

    因为 \(\dfrac{\ln x}{x}\longrightarrow-\infty\)。因此 \(f\) 在 \(0\) 处右可导，且 \(f'(0)=0\)。
    {: .zh }

    <strong>2.</strong> Sur \(\mathbb R_+^*\), \(\ln f(x)=\left(1+\dfrac1x\right)\ln x\) est dérivable et
    {: .fr-exo }

    <strong>2.</strong> 在 \(\mathbb R_+^*\) 上，\(\ln f(x)=\left(1+\dfrac1x\right)\ln x\) 可导，且
    {: .zh }

    \[
    \frac{f'(x)}{f(x)}
    =\left(-\frac{1}{x^2}\right)\ln x+\left(1+\frac1x\right)\frac1x
    =\frac{x+1-\ln x}{x^2},
    \]

    d'où
    {: .fr-exo }

    于是
    {: .zh }

    \[
    \boxed{\ f'(x)=x^{1+\frac1x}\,\frac{x+1-\ln x}{x^2}.\ }
    \]

    <strong>3.</strong> (a) Posons \(\varphi(x)=x-1-\ln x\) sur \(\mathbb R_+^*\). Alors \(\varphi'(x)=1-\dfrac1x\), donc \(\varphi\) est décroissante sur \(]0,1]\) et croissante sur \([1,+\infty[\). Son minimum est \(\varphi(1)=0\). Ainsi \(\varphi(x)\geqslant0\), c'est-à-dire \(\ln x\leqslant x-1\), avec égalité si et seulement si \(x=1\).
    {: .fr-exo }

    <strong>3.</strong> (a) 令 \(\varphi(x)=x-1-\ln x\)（\(x\in\mathbb R_+^*\)）。则 \(\varphi'(x)=1-\dfrac1x\)，故 \(\varphi\) 在 \(]0,1]\) 上递减、在 \([1,+\infty[\) 上递增。其最小值为 \(\varphi(1)=0\)。因此 \(\varphi(x)\geqslant0\)，即 \(\ln x\leqslant x-1\)，且等号当且仅当 \(x=1\) 时成立。
    {: .zh }

    (b) Pour \(x>0\), \(x+1-\ln x\geqslant x+1-(x-1)=2>0\). Comme \(f(x)>0\), il en résulte \(f'(x)>0\) sur \(\mathbb R_+^*\) : la fonction \(f\) est <strong>strictement croissante</strong>. Son tableau de variation est
    {: .fr-exo }

    (b) 对 \(x>0\)，\(x+1-\ln x\geqslant x+1-(x-1)=2>0\)。又 \(f(x)>0\)，故 \(f'(x)>0\) 在 \(\mathbb R_+^*\) 上成立：函数 \(f\) <strong>严格递增</strong>。其变化表为
    {: .zh }

    \[
    \begin{array}{c|ccccc}
    x & 0 & & & & +\infty\\ \hline
    f'(x) & & & + & & \\ \hline
    f(x) & 0 & & \nearrow & & +\infty
    \end{array}
    \]

    <strong>4.</strong> En \(+\infty\), \(\left(1+\dfrac1x\right)\ln x=\ln x+\dfrac{\ln x}{x}\longrightarrow+\infty\), donc
    {: .fr-exo }

    <strong>4.</strong> 当 \(x\to+\infty\) 时，\(\left(1+\dfrac1x\right)\ln x=\ln x+\dfrac{\ln x}{x}\longrightarrow+\infty\)，因此
    {: .zh }

    \[
    \lim_{x\to+\infty}f(x)=+\infty .
    \]

    De plus,
    {: .fr-exo }

    此外，
    {: .zh }

    \[
    \frac{f(x)}{x}=x^{\frac1x}
    =\exp\left(\frac{\ln x}{x}\right)
    \xrightarrow[x\to+\infty]{}e^0=1 .
    \]

    Enfin, en posant \(v=\dfrac{\ln x}{x}\longrightarrow0^+\),
    {: .fr-exo }

    最后，令 \(v=\dfrac{\ln x}{x}\longrightarrow0^+\)，则
    {: .zh }

    \[
    f(x)-x=x\left(e^{\frac{\ln x}{x}}-1\right)
    \sim x\cdot\frac{\ln x}{x}=\ln x
    \xrightarrow[x\to+\infty]{}+\infty .
    \]

    Comme \(\dfrac{f(x)}{x}\longrightarrow1\) et \(f(x)-x\longrightarrow+\infty\), la courbe présente une <strong>branche parabolique</strong> de direction la droite \(y=x\).
    {: .fr-exo }

    由于 \(\dfrac{f(x)}{x}\longrightarrow1\) 且 \(f(x)-x\longrightarrow+\infty\)，曲线有以直线 \(y=x\) 为渐近方向的<strong>抛物分支</strong>（branche parabolique）。
    {: .zh }

    <p class="cqfd">∎</p>

!!! warning "Vocabulaire clé&nbsp;&nbsp;重点词汇<br><span class='zh-title'>第二部分（Exercices supplémentaires）核心术语</span>"

    - <strong>suite récurrente</strong>：递推数列
    - <strong>convergence exponentielle</strong>：指数收敛
    - <strong>point fixe</strong>：不动点
    - <strong>théorème des valeurs intermédiaires (TVI)</strong>：介值定理
    - <strong>unicité de la solution</strong>：解的唯一性
    - <strong>fonction strictement décroissante</strong>：严格递减函数
    - <strong>prolongement par continuité</strong>：连续延拓
    - <strong>dérivabilité à droite</strong>：右可导
    - <strong>branche parabolique</strong>：抛物分支
    - <strong>direction asymptotique</strong>：渐近方向
    - <strong>tableau de variation</strong>：变化表
    - <strong>équivalent</strong>：等价量
    - <strong>limite en \(+\infty\)</strong>：无穷远处极限
    - <strong>encadrement</strong>：夹逼（区间估计）
    - <strong>par récurrence</strong>：用归纳法
    - <strong>en déduire</strong>：由此推出
