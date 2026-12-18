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

<strong>(a)</strong> \(f:x\mapsto\sqrt{x^{n+1}+x^n}\) où on discutera en fonction de \(n\in\mathbb{N}^*\)
{: .fr-exo }

<strong>(a)</strong> \(f:x\mapsto\sqrt{x^{n+1}+x^n}\)，其中按 \(n\in\mathbb{N}^*\) 的取值分类讨论
{: .zh }

!!! sol ""

    <strong>Solution.</strong> Le domaine de définition de \(f\) au voisinage de \(0\) dépend de la parité de \(n\). On écrit
    {: .fr-exo }

    <strong>解.</strong> \(f\) 在 \(0\) 附近的定义域取决于 \(n\) 的奇偶性。写成
    {: .zh }

    \[
    f(x)=\sqrt{x^n(x+1)}.
    \]

    <strong>Si \(n\) est impair.</strong> Alors \(x^n\) a le signe de \(x\). Pour \(x<0\) assez proche de \(0\), \(x^n(x+1)<0\), donc \(f\) n'est pas définie à gauche de \(0\). On étudie la dérivabilité en prenant la limite à droite seulement.
    {: .fr-exo }

    <strong>若 \(n\) 为奇数。</strong> 则 \(x^n\) 与 \(x\) 同号。当 \(x<0\) 且充分接近 \(0\) 时，\(x^n(x+1)<0\)，故 \(f\) 在 \(0\) 的左侧无定义。此时只取右极限来研究可导性。
    {: .zh }

    Pour \(x>0\),
    {: .fr-exo }

    对 \(x>0\)，
    {: .zh }

    \[
    \frac{f(x)-f(0)}{x}=\frac{\sqrt{x^n(x+1)}}{x}=x^{\frac n2-1}\sqrt{x+1}.
    \]

    — Si \(n=1\), cette quantité tend vers \(+\infty\) quand \(x\to0^+\). La fonction n'est pas dérivable en \(0\).
    {: .fr-exo }

    — 若 \(n=1\)，当 \(x\to0^+\) 时此量趋于 \(+\infty\)。函数在 \(0\) 处不可导。
    {: .zh }

    — Si \(n\geqslant3\), alors \(\frac n2-1>0\), donc
    {: .fr-exo }

    — 若 \(n\geqslant3\)，则 \(\frac n2-1>0\)，故
    {: .zh }

    \[
    \frac{f(x)-f(0)}{x}\longrightarrow0.
    \]

    La fonction est dérivable en \(0\) et \(f'(0)=0\).
    {: .fr-exo }

    函数在 \(0\) 处可导，且 \(f'(0)=0\)。
    {: .zh }

    <strong>Si \(n\) est pair.</strong> Alors \(x^n\geqslant0\) et \(x+1>0\) au voisinage de \(0\), donc \(f\) est définie des deux côtés de \(0\).
    {: .fr-exo }

    <strong>若 \(n\) 为偶数。</strong> 则 \(x^n\geqslant0\)，且在 \(0\) 附近 \(x+1>0\)，故 \(f\) 在 \(0\) 的两侧都有定义。
    {: .zh }

    Pour \(x>0\),
    {: .fr-exo }

    对 \(x>0\)，
    {: .zh }

    \[
    \frac{f(x)-f(0)}{x}=x^{\frac n2-1}\sqrt{x+1}.
    \]

    Pour \(x<0\), en écrivant \(x=-|x|\),
    {: .fr-exo }

    对 \(x<0\)，写 \(x=-|x|\)，
    {: .zh }

    \[
    \frac{f(x)-f(0)}{x}=-\frac{|x|^{\frac n2}\sqrt{x+1}}{|x|}=-|x|^{\frac n2-1}\sqrt{x+1}.
    \]

    — Si \(n=2\), les limites à droite et à gauche valent respectivement \(1\) et \(-1\). La fonction n'est pas dérivable en \(0\).
    {: .fr-exo }

    — 若 \(n=2\)，右极限与左极限分别为 \(1\) 和 \(-1\)。函数在 \(0\) 处不可导。
    {: .zh }

    — Si \(n\geqslant4\), alors \(\frac n2-1>0\), donc les deux limites valent \(0\). La fonction est dérivable en \(0\), et \(f'(0)=0\).
    {: .fr-exo }

    — 若 \(n\geqslant4\)，则 \(\frac n2-1>0\)，故两个极限均为 \(0\)。函数在 \(0\) 处可导，且 \(f'(0)=0\)。
    {: .zh }

    En résumé :
    {: .fr-exo }

    综上：
    {: .zh }

    \[
    \boxed{\begin{cases}
    n\leqslant2, & f\ \text{n'est pas dérivable en }0;\\[2pt]
    n\geqslant3, & f\ \text{est dérivable en }0,\ f'(0)=0.
    \end{cases}}
    \]

<strong>(b)</strong> \(f:x\mapsto\begin{cases}\dfrac{\sqrt{1+x}-\sqrt{1-x}}{x} & \text{si } x\neq0\\[6pt] 1 & \text{si } x=0\end{cases}\)
{: .fr-exo }

<strong>(b)</strong> \(f:x\mapsto\begin{cases}\dfrac{\sqrt{1+x}-\sqrt{1-x}}{x} & \text{若 } x\neq0\\[6pt] 1 & \text{若 } x=0\end{cases}\)
{: .zh }

!!! sol ""

    <strong>Solution.</strong> Pour \(x\neq0\), on rationalise :
    {: .fr-exo }

    <strong>解.</strong> 对 \(x\neq0\)，有理化：
    {: .zh }

    \[
    \begin{aligned}
    f(x)&=\frac{(\sqrt{1+x}-\sqrt{1-x})(\sqrt{1+x}+\sqrt{1-x})}{x(\sqrt{1+x}+\sqrt{1-x})}\\
    &=\frac{2x}{x(\sqrt{1+x}+\sqrt{1-x})}
    =\frac{2}{\sqrt{1+x}+\sqrt{1-x}}.
    \end{aligned}
    \]

    Donc
    {: .fr-exo }

    故
    {: .zh }

    \[
    \lim_{x\to0}f(x)=\frac{2}{1+1}=1=f(0).
    \]

    La fonction est continue en \(0\).
    {: .fr-exo }

    函数在 \(0\) 处连续。
    {: .zh }

    Pour la dérivabilité, on utilise le développement limité
    {: .fr-exo }

    为研究可导性，利用渐近展开
    {: .zh }

    \[
    \sqrt{1+x}=1+\frac x2+o(x),\qquad\sqrt{1-x}=1-\frac x2+o(x).
    \]

    Donc
    {: .fr-exo }

    故
    {: .zh }

    \[
    \sqrt{1+x}+\sqrt{1-x}=2+o(x).
    \]

    Ainsi,
    {: .fr-exo }

    于是，
    {: .zh }

    \[
    f(x)=\frac{2}{2+o(x)}=\frac{1}{1+o(x)}=1+o(x).
    \]

    Par conséquent,
    {: .fr-exo }

    因此，
    {: .zh }

    \[
    \frac{f(x)-f(0)}{x}=o(1)\longrightarrow0.
    \]

    Donc
    {: .fr-exo }

    故
    {: .zh }

    \[
    \boxed{f\ \text{est dérivable en }0,\qquad f'(0)=0.}
    \]

<strong>(c\)</strong> \(f:x\mapsto\begin{cases}\dfrac{x}{\ln|x|}\cos\dfrac1x & \text{si } x\neq0\\[6pt] 0 & \text{si } x=0\end{cases}\)
{: .fr-exo }

<strong>(c\)</strong> \(f:x\mapsto\begin{cases}\dfrac{x}{\ln|x|}\cos\dfrac1x & \text{若 } x\neq0\\[6pt] 0 & \text{若 } x=0\end{cases}\)
{: .zh }

!!! sol ""

    <strong>Solution.</strong> Pour \(x\neq0\),
    {: .fr-exo }

    <strong>解.</strong> 对 \(x\neq0\)，
    {: .zh }

    \[
    \frac{f(x)-f(0)}{x}=\frac{1}{\ln|x|}\cos\frac1x.
    \]

    Or, quand \(x\to0\), \(|\ln|x||\to+\infty\), donc, comme \(x\mapsto\cos\frac1x\) est bornée,
    {: .fr-exo }

    而当 \(x\to0\) 时 \(|\ln|x||\to+\infty\)，又 \(x\mapsto\cos\frac1x\) 有界，故
    {: .zh }

    \[
    0\leqslant\left|\frac{1}{\ln|x|}\cos\frac1x\right|\leqslant\frac{1}{|\ln|x||}\longrightarrow0.
    \]

    Ainsi, d'après le théorème de limite par encadrement
    {: .fr-exo }

    于是由夹逼极限定理，
    {: .zh }

    \[
    \frac{f(x)-f(0)}{x}\longrightarrow0.
    \]

    Donc
    {: .fr-exo }

    故
    {: .zh }

    \[
    \boxed{f\ \text{est dérivable en }0,\qquad f'(0)=0.}
    \]

### Exercice 2 <span class="heading-zh">练习 2</span>

<p class="exo-type">Limite de dérivée　导数的极限</p>

Soit \(f:\mathbb{R}\to\mathbb{R}\) définie par \(\forall x\neq0\), \(f(x)=x^2\cos\dfrac1x\) et \(f(0)=0\).
{: .fr-exo }

设 \(f:\mathbb{R}\to\mathbb{R}\) 定义为：\(\forall x\neq0, f(x)=x^2\cos\dfrac1x\)，且 \(f(0)=0\)。
{: .zh }

<strong>1.</strong> Montrer que \(f\) est dérivable en \(0\).
{: .fr-exo }

证明 \(f\) 在 \(0\) 处可导。
{: .zh }

!!! sol ""

    <strong>Solution.</strong> Pour \(x\neq0\),
    {: .fr-exo }

    <strong>解.</strong> 对 \(x\neq0\)，
    {: .zh }

    \[
    \frac{f(x)-f(0)}{x}=\frac{x^2\cos(1/x)}{x}=x\cos\frac1x.
    \]

    Comme \(\cos(1/x)\) est bornée, on a
    {: .fr-exo }

    由于 \(\cos(1/x)\) 有界，有
    {: .zh }

    \[
    \left|x\cos\frac1x\right|\leqslant|x|\longrightarrow0.
    \]

    Donc
    {: .fr-exo }

    故
    {: .zh }

    \[
    \boxed{f\ \text{est dérivable en }0,\qquad f'(0)=0.}
    \]

<strong>2.</strong> Montrer que \(f\) est dérivable sur \(\mathbb{R}\), mais que \(f'\) n'admet pas de limite en \(0\).
{: .fr-exo }

证明 \(f\) 在 \(\mathbb{R}\) 上可导，但 \(f'\) 在 \(0\) 处没有极限。
{: .zh }

!!! sol ""

    <strong>Solution.</strong> Sur \(\mathbb{R}^*\), la fonction \(f\) est dérivable comme produit et composée de fonctions dérivables. Pour \(x\neq0\),
    {: .fr-exo }

    <strong>解.</strong> 在 \(\mathbb{R}^*\) 上，\(f\) 作为可导函数的乘积与复合而可导。对 \(x\neq0\)，
    {: .zh }

    \[
    f'(x)=2x\cos\frac1x+x^2\cdot\frac{\sin(1/x)}{x^2}=2x\cos\frac1x+\sin\frac1x.
    \]

    On a bien \(f'(0)=0\) d'après la question précédente. Donc \(f\) est dérivable sur \(\mathbb{R}\).
    {: .fr-exo }

    由上一问确有 \(f'(0)=0\)。因此 \(f\) 在 \(\mathbb{R}\) 上可导。
    {: .zh }

    Cependant, quand \(x\to0\), \(2x\cos(1/x)\to0\), mais \(\sin(1/x)\) n'a pas de limite. Par conséquent, \(f'(x)\) n'admet pas de limite en \(0\). Autrement dit, \(f'\) n'est pas continue en \(0\).
    {: .fr-exo }

    然而当 \(x\to0\) 时，\(2x\cos(1/x)\to0\)，而 \(\sin(1/x)\) 没有极限。因此 \(f'(x)\) 在 \(0\) 处无极限。换言之，\(f'\) 在 \(0\) 处不连续。
    {: .zh }

    \[
    \boxed{f\ \text{est dérivable sur}\ \mathbb{R},\ \text{mais } f'\ \text{n'a pas de limite en }0.}
    \]

### Exercice 3 <span class="heading-zh">练习 3</span>

<p class="exo-type">Approximation et dérivée　近似与导数</p>

<strong>1.</strong> Dans cette question, on souhaite étudier l'erreur de l'approximation \(\sqrt{10001}\approx100\).
{: .fr-exo }

本问研究近似 \(\sqrt{10001}\approx100\) 的误差。
{: .zh }

<strong>(a)</strong> À l'aide d'un développement limité à l'ordre 1, donner une valeur approchée de l'erreur \(\sqrt{10001}-100\).
{: .fr-exo }

<strong>(a)</strong> 利用一阶渐近展开，给出误差 \(\sqrt{10001}-100\) 的近似值。
{: .zh }

!!! sol ""

    <strong>Solution.</strong> On écrit
    {: .fr-exo }

    <strong>解.</strong> 写成
    {: .zh }

    \[
    \sqrt{10001}=100\sqrt{1+\frac{1}{10000}}.
    \]

    Or
    {: .fr-exo }

    而
    {: .zh }

    \[
    \sqrt{1+u}=1+\frac u2+o(u).
    \]

    Avec \(u=\frac{1}{10000}\),
    {: .fr-exo }

    取 \(u=\frac{1}{10000}\)，
    {: .zh }

    \[
    \sqrt{10001}=100\left(1+\frac{1}{20000}+\varepsilon\right)=100+\frac{1}{200}+\varepsilon
    \]

    avec \(\varepsilon\) très petit devant \(\frac{1}{100}\). Donc
    {: .fr-exo }

    其中 \(\varepsilon\) 远小于 \(\frac{1}{100}\)。故
    {: .zh }

    \[
    \boxed{\sqrt{10001}-100\approx\frac{1}{200}=0.005.}
    \]

<strong>(b)</strong> En utilisant l'inégalité des accroissements finis, déterminer une majoration de l'erreur \(\sqrt{10001}-100\).
{: .fr-exo }

<strong>(b)</strong> 利用有限增量不等式，给出误差 \(\sqrt{10001}-100\) 的一个上界。
{: .zh }

!!! sol ""

    <strong>Solution.</strong> Soit \(g:x\mapsto\sqrt x\). La fonction \(g\) est continue sur \(\mathbb{R}_+\), dérivable sur \(\mathbb{R}^*\) et pour tout \(x>0\),
    {: .fr-exo }

    <strong>解.</strong> 令 \(g:x\mapsto\sqrt x\)。函数 \(g\) 在 \(\mathbb{R}_+\) 上连续，在 \(\mathbb{R}^*\) 上可导，且对任意 \(x>0\)，
    {: .zh }

    \[
    g'(x)=\frac{1}{2\sqrt x},
    \]

    fonction décroissante. Donc pour tout \(x\in]10000,10001[\),
    {: .fr-exo }

    它是递减函数。因此对任意 \(x\in]10000,10001[\)，
    {: .zh }

    \[
    |g'(x)|\leqslant\frac{1}{2\sqrt{10000}}=\frac{1}{200}.
    \]

    On applique l'inégalité des accroissements finis à \(g\) continue sur \([10000,10001]\) et dérivable sur \(]10000,10001[\)
    {: .fr-exo }

    对在 \([10000,10001]\) 上连续、在 \(]10000,10001[\) 上可导的 \(g\) 应用有限增量不等式：
    {: .zh }

    \[
    |\sqrt{10001}-100|\leqslant\frac{1}{200}\times1=\frac{1}{200}.
    \]

    Ainsi,
    {: .fr-exo }

    因此，
    {: .zh }

    \[
    \boxed{0\leqslant\sqrt{10001}-100\leqslant\frac{1}{200}=0.005.}
    \]

<strong>2.</strong> Répondre aux mêmes questions pour les approximations \(\dfrac{1}{0.999^2}\approx1\) et \(\cos1\approx\dfrac12\).
{: .fr-exo }

对近似 \(\dfrac{1}{0.999^2}\approx1\) 与 \(\cos1\approx\dfrac12\) 回答同样的问题。
{: .zh }

!!! sol ""

    <strong>Solution.</strong>
    {: .fr-exo }

    <strong>解.</strong>
    {: .zh }

    <strong>Approximation \(\dfrac{1}{0.999^2}\approx1\).</strong> On pose \(g:x\mapsto x^{-2}\). Au voisinage de \(1\),
    {: .fr-exo }

    <strong>近似 \(\dfrac{1}{0.999^2}\approx1\)。</strong> 令 \(g:x\mapsto x^{-2}\)。在 \(1\) 附近，
    {: .zh }

    \[
    g(1+h)=g(1)+g'(1)h+o(h)=1-2h+o(h).
    \]

    Donc avec \(h=-0,001\)
    {: .fr-exo }

    故取 \(h=-0,001\)，
    {: .zh }

    \[
    \boxed{\frac{1}{0.999^2}-1\approx0.002.}
    \]

    Pour la majoration, on applique l'inégalité des accroissements finis sur \([0,999,1]\). On a
    {: .fr-exo }

    对上界，在 \([0,999,1]\) 上应用有限增量不等式。有
    {: .zh }

    \[
    g'(x)=-\frac{2}{x^3},\qquad|g'(x)|\leqslant\frac{2}{0.999^3}.
    \]

    Donc
    {: .fr-exo }

    故
    {: .zh }

    \[
    \left|\frac{1}{0.999^2}-1\right|\leqslant\frac{2}{0.999^3}\times0.001.
    \]

    \[
    \boxed{\left|\frac{1}{0.999^2}-1\right|\leqslant\frac{2}{0.999^3}\times10^{-3}.}
    \]

    <strong>Approximation \(\cos1\approx\dfrac12\).</strong> On se place autour de \(\frac{\pi}{3}\), car \(\cos\frac{\pi}{3}=\frac12\). Posons
    {: .fr-exo }

    <strong>近似 \(\cos1\approx\dfrac12\)。</strong> 在 \(\frac{\pi}{3}\) 附近展开，因为 \(\cos\frac{\pi}{3}=\frac12\)。令
    {: .zh }

    \[
    h=1-\frac{\pi}{3}\approx5\cdot10^{-2}.
    \]

    Alors
    {: .fr-exo }

    则
    {: .zh }

    \[
    \cos1=\cos\left(\frac{\pi}{3}+h\right)=\cos\frac{\pi}{3}-\sin\frac{\pi}{3}\,h+o(h)
    =\frac12-\frac{\sqrt3}{2}\left(1-\frac{\pi}{3}\right)+o\left(1-\frac{\pi}{3}\right).
    \]

    Donc
    {: .fr-exo }

    故
    {: .zh }

    \[
    \boxed{\cos1-\frac12\approx-\frac{\sqrt3}{2}\left(1-\frac{\pi}{3}\right)=\frac{\sqrt3}{2}\left(\frac{\pi}{3}-1\right)\approx4\cdot10^{-2}.}
    \]

    Pour la majoration, l'inégalité des accroissements finis sur l'intervalle \(\left[1,\frac{\pi}{3}\right]\) donne
    {: .fr-exo }

    对上界，在区间 \(\left[1,\frac{\pi}{3}\right]\) 上应用有限增量不等式得
    {: .zh }

    \[
    \left|\cos1-\cos\frac{\pi}{3}\right|\leqslant\sup_{[1,\pi/3]}|\sin x|\times\left|1-\frac{\pi}{3}\right|.
    \]

    Sur \(\left[1,\frac{\pi}{3}\right]\), \(\sin\) est croissante et positive, donc son maximum vaut \(\sin\frac{\pi}{3}=\frac{\sqrt3}{2}\). Ainsi,
    {: .fr-exo }

    在 \(\left[1,\frac{\pi}{3}\right]\) 上，\(\sin\) 递增且为正，故其最大值为 \(\sin\frac{\pi}{3}=\frac{\sqrt3}{2}\)。因此，
    {: .zh }

    \[
    \boxed{\left|\cos1-\frac12\right|\leqslant\frac{\sqrt3}{2}\left(\frac{\pi}{3}-1\right).}
    \]

### Exercice 4 <span class="heading-zh">练习 4</span>

<p class="exo-type">Accroissements finis　有限增量</p>

Soit \(a<b\) et \(f:[a,b]\to\mathbb{R}\) continue sur \([a,b]\) et deux fois dérivable sur \(]a,b[\) telle que \(\forall x\in]a,b[\), \(f''(x)>0\).
{: .fr-exo }

设 \(a<b\)，\(f:[a,b]\to\mathbb{R}\) 在 \([a,b]\) 上连续、在 \(]a,b[\) 上二阶可导，且 \(\forall x\in]a,b[\)，\(f''(x)>0\)。
{: .zh }

<strong>1.</strong> Soit \(c=\dfrac{a+b}{2}\).
{: .fr-exo }

令 \(c=\dfrac{a+b}{2}\)。
{: .zh }

<strong>(a)</strong> Montrer qu'il existe \(\alpha\in]a,c[\) tel que \(f'(\alpha)=\dfrac{f(c)-f(a)}{c-a}\), et \(\beta\in]c,b[\) tel que \(f'(\beta)=\dfrac{f(b)-f(c)}{b-c}\).
{: .fr-exo }

<strong>(a)</strong> 证明存在 \(\alpha\in]a,c[\) 使 \(f'(\alpha)=\dfrac{f(c)-f(a)}{c-a}\)，以及 \(\beta\in]c,b[\) 使 \(f'(\beta)=\dfrac{f(b)-f(c)}{b-c}\)。
{: .zh }

!!! sol ""

    <strong>Solution.</strong> La fonction \(f\) est continue sur \([a,c]\) et dérivable sur \(]a,c[\). Par le théorème des accroissements finis, il existe \(\alpha\in]a,c[\) tel que
    {: .fr-exo }

    <strong>解.</strong> 函数 \(f\) 在 \([a,c]\) 上连续、在 \(]a,c[\) 上可导。由有限增量定理（拉格朗日中值定理），存在 \(\alpha\in]a,c[\) 使
    {: .zh }

    \[
    f'(\alpha)=\frac{f(c)-f(a)}{c-a}.
    \]

    De même, sur \([c,b]\), il existe \(\beta\in]c,b[\) tel que
    {: .fr-exo }

    同理，在 \([c,b]\) 上存在 \(\beta\in]c,b[\) 使
    {: .zh }

    \[
    f'(\beta)=\frac{f(b)-f(c)}{b-c}.
    \]

<strong>(b)</strong> En déduire que \(f\left(\dfrac{a+b}{2}\right)<\dfrac{f(a)+f(b)}{2}\).
{: .fr-exo }

<strong>(b)</strong> 由此推出 \(f\left(\dfrac{a+b}{2}\right)<\dfrac{f(a)+f(b)}{2}\)。
{: .zh }

!!! sol ""

    <strong>Solution.</strong> Comme \(f''>0\), la fonction \(f'\) est strictement croissante sur \(]a,b[\). Or \(\alpha<c<\beta\), donc
    {: .fr-exo }

    <strong>解.</strong> 由于 \(f''>0\)，函数 \(f'\) 在 \(]a,b[\) 上严格递增。又 \(\alpha<c<\beta\)，故
    {: .zh }

    \[
    f'(\alpha)<f'(\beta).
    \]

    En utilisant les expressions de la question précédente,
    {: .fr-exo }

    利用上一问的表达式，
    {: .zh }

    \[
    \frac{f(c)-f(a)}{c-a}<\frac{f(b)-f(c)}{b-c}.
    \]

    Or \(c-a=b-c=\frac{b-a}{2}\). Donc
    {: .fr-exo }

    而 \(c-a=b-c=\frac{b-a}{2}\)。故
    {: .zh }

    \[
    f(c)-f(a)<f(b)-f(c),
    \]

    c'est-à-dire
    {: .fr-exo }

    即
    {: .zh }

    \[
    2f(c)<f(a)+f(b).
    \]

    Comme \(c=\frac{a+b}{2}\), on obtient
    {: .fr-exo }

    由于 \(c=\frac{a+b}{2}\)，得
    {: .zh }

    \[
    \boxed{f\left(\frac{a+b}{2}\right)<\frac{f(a)+f(b)}{2}.}
    \]

<strong>2.</strong> Soit \(\lambda\in]0,1[\). En raisonnant comme à la question 1, montrer que
{: .fr-exo }

设 \(\lambda\in]0,1[\)。仿照第 1 问，证明
{: .zh }

\[
f(\lambda a+(1-\lambda)b)<\lambda f(a)+(1-\lambda)f(b).
\]

!!! sol ""

    <strong>Solution.</strong> Posons
    {: .fr-exo }

    <strong>解.</strong> 令
    {: .zh }

    \[
    c=\lambda a+(1-\lambda)b.
    \]

    Alors \(a<c<b\). Par le théorème des accroissements finis, il existe \(\alpha\in]a,c[\) et \(\beta\in]c,b[\) tels que
    {: .fr-exo }

    则 \(a<c<b\)。由有限增量定理，存在 \(\alpha\in]a,c[\) 与 \(\beta\in]c,b[\) 使
    {: .zh }

    \[
    f'(\alpha)=\frac{f(c)-f(a)}{c-a},\qquad f'(\beta)=\frac{f(b)-f(c)}{b-c}.
    \]

    Comme \(f'\) est strictement croissante et \(\alpha<c<\beta\), on a \(f'(\alpha)<f'(\beta)\). Donc
    {: .fr-exo }

    由于 \(f'\) 严格递增且 \(\alpha<c<\beta\)，有 \(f'(\alpha)<f'(\beta)\)。故
    {: .zh }

    \[
    \frac{f(c)-f(a)}{c-a}<\frac{f(b)-f(c)}{b-c}.
    \]

    Or
    {: .fr-exo }

    而
    {: .zh }

    \[
    c-a=(1-\lambda)(b-a),\qquad b-c=\lambda(b-a).
    \]

    En multipliant par les dénominateurs positifs, on obtient
    {: .fr-exo }

    乘以正的分母，得
    {: .zh }

    \[
    \lambda(f(c)-f(a))<(1-\lambda)(f(b)-f(c)).
    \]

    En développant,
    {: .fr-exo }

    展开得
    {: .zh }

    \[
    \lambda f(c)-\lambda f(a)<(1-\lambda)f(b)-(1-\lambda)f(c).
    \]

    En regroupant les termes en \(f(c)\),
    {: .fr-exo }

    合并含 \(f(c)\) 的项，
    {: .zh }

    \[
    (\lambda+(1-\lambda))f(c)<\lambda f(a)+(1-\lambda)f(b).
    \]

    Ainsi,
    {: .fr-exo }

    因此，
    {: .zh }

    \[
    \boxed{f(\lambda a+(1-\lambda)b)<\lambda f(a)+(1-\lambda)f(b).}
    \]

### Exercice 5 <span class="heading-zh">练习 5</span>

<p class="exo-type">Racines de dérivée de polynôme　多项式导数的根</p>

Soit \(n\in\mathbb{N}^*\). Soit \(P\in\mathbb{R}_n[X]\) avec \(n\) racines réelles distinctes deux à deux.
{: .fr-exo }

设 \(n\in\mathbb{N}^*\)，\(P\in\mathbb{R}_n[X]\) 有 \(n\) 个两两互异的实根。
{: .zh }

<strong>1.</strong> Montrer que \(P'\) possède \((n-1)\) racines réelles distinctes.
{: .fr-exo }

证明 \(P'\) 有 \((n-1)\) 个互异的实根。
{: .zh }

!!! sol ""

    <strong>Solution.</strong> Notons
    {: .fr-exo }

    <strong>解.</strong> 记
    {: .zh }

    \[
    x_1<x_2<\dots<x_n
    \]

    les \(n\) racines réelles distinctes de \(P\). Sur chaque intervalle \([x_k,x_{k+1}]\), la fonction \(P\) est continue, dérivable sur \(]x_k,x_{k+1}[\), et vérifie
    {: .fr-exo }

    为 \(P\) 的 \(n\) 个互异实根。在每个区间 \([x_k,x_{k+1}]\) 上，函数 \(P\) 连续、在 \(]x_k,x_{k+1}[\) 上可导，且满足
    {: .zh }

    \[
    P(x_k)=P(x_{k+1})=0.
    \]

    D'après le théorème de Rolle, il existe \(c_k\in]x_k,x_{k+1}[\) tel que
    {: .fr-exo }

    由罗尔定理，存在 \(c_k\in]x_k,x_{k+1}[\) 使
    {: .zh }

    \[
    P'(c_k)=0.
    \]

    Les intervalles \(]x_k,x_{k+1}[\) sont disjoints, donc les \(c_k\) sont deux à deux distincts. On obtient ainsi \(n-1\) racines réelles distinctes de \(P'\).
    {: .fr-exo }

    区间 \(]x_k,x_{k+1}[\) 互不相交，故各 \(c_k\) 两两互异。于是得到 \(P'\) 的 \(n-1\) 个互异实根。
    {: .zh }

    Comme \(\deg P=n\), on a \(\deg P'=n-1\). Le polynôme \(P'\) possède donc exactement \(n-1\) racines réelles distinctes, et toutes ses racines sont réelles.
    {: .fr-exo }

    由于 \(\deg P=n\)，有 \(\deg P'=n-1\)。因此多项式 \(P'\) 恰有 \(n-1\) 个互异实根，且它的全部根都是实数。
    {: .zh }

    \[
    \boxed{P'\ \text{possède } n-1\ \text{racines réelles distinctes.}}
    \]

<strong>2.</strong> En déduire que \(P^2+1\) n'a que des racines simples dans \(\mathbb{C}\).
{: .fr-exo }

由此推出 \(P^2+1\) 在 \(\mathbb{C}\) 中只有单根。
{: .zh }

!!! sol ""

    <strong>Solution.</strong> Supposons que \(z\in\mathbb{C}\) soit une racine multiple de \(P^2+1\). Alors
    {: .fr-exo }

    <strong>解.</strong> 假设 \(z\in\mathbb{C}\) 是 \(P^2+1\) 的重根。则
    {: .zh }

    \[
    (P^2+1)(z)=0\qquad\text{et}\qquad(P^2+1)'(z)=0.
    \]

    La première égalité donne
    {: .fr-exo }

    第一个等式给出
    {: .zh }

    \[
    P(z)^2+1=0,
    \]

    donc \(P(z)=\pm i\), et en particulier \(P(z)\neq0\). La seconde égalité donne
    {: .fr-exo }

    故 \(P(z)=\pm i\)，特别地 \(P(z)\neq0\)。第二个等式给出
    {: .zh }

    \[
    2P(z)P'(z)=0.
    \]

    Comme \(P(z)\neq0\), on en déduit \(P'(z)=0\).
    {: .fr-exo }

    由于 \(P(z)\neq0\)，推出 \(P'(z)=0\)。
    {: .zh }

    Or, d'après la question précédente, \(P'\) est de degré \(n-1\) et possède \(n-1\) racines réelles distinctes. Toutes ses racines sont donc réelles. Ainsi \(z\in\mathbb{R}\).
    {: .fr-exo }

    而由上一问，\(P'\) 的次数为 \(n-1\) 且有 \(n-1\) 个互异实根，故它的全部根都是实数。于是 \(z\in\mathbb{R}\)。
    {: .zh }

    Mais si \(z\in\mathbb{R}\), alors \(P(z)\in\mathbb{R}\), ce qui contredit \(P(z)=\pm i\). Il n'existe donc pas de racine multiple. Toutes les racines de \(P^2+1\) dans \(\mathbb{C}\) sont simples.
    {: .fr-exo }

    但若 \(z\in\mathbb{R}\)，则 \(P(z)\in\mathbb{R}\)，这与 \(P(z)=\pm i\) 矛盾。因此不存在重根，\(P^2+1\) 在 \(\mathbb{C}\) 中的所有根都是单根。
    {: .zh }

    \[
    \boxed{P^2+1\ \text{n'a que des racines simples dans}\ \mathbb{C}.}
    \]

!!! warning "Vocabulaire clé&nbsp;&nbsp;重点词汇<br><span class='zh-title'>第一部分（Exercices à préparer）核心术语</span>"

    - <strong>dérivabilité en \(0\)</strong>：在 \(0\) 处的可导性
    - <strong>taux d'accroissement</strong>：差商（增量比）
    - <strong>limite à droite / à gauche</strong>：右极限 / 左极限
    - <strong>développement limité (DL)</strong>：渐近展开
    - <strong>rationaliser</strong>：有理化
    - <strong>parité de \(n\)</strong>：\(n\) 的奇偶性
    - <strong>fonction bornée</strong>：有界函数
    - <strong>théorème de limite par encadrement</strong>：夹逼极限定理
    - <strong>inégalité des accroissements finis (IAF)</strong>：有限增量不等式
    - <strong>majoration</strong>：上界估计
    - <strong>valeur approchée</strong>：近似值
    - <strong>théorème des accroissements finis (TAF)</strong>：有限增量定理（拉格朗日中值定理）
    - <strong>strictement croissante</strong>：严格递增
    - <strong>deux fois dérivable</strong>：二阶可导
    - <strong>théorème de Rolle</strong>：罗尔定理
    - <strong>racine multiple / racine simple</strong>：重根 / 单根
    - <strong>degré d'un polynôme</strong>：多项式的次数
    - <strong>on en déduit</strong>：由此推出

## Exercices supplémentaires <span class="heading-zh">补充练习</span>

### Exercice 6 <span class="heading-zh">练习 6</span>

<p class="exo-type">Convergence de suite　数列的收敛</p>

On considère la suite \((u_n)\) définie par \(u_0=0\) et la relation de récurrence \(\forall n\in\mathbb{N}\), \(u_{n+1}=\cos(u_n)\).
{: .fr-exo }

考虑由 \(u_0=0\) 及递推关系 \(\forall n\in\mathbb{N}, u_{n+1}=\cos(u_n)\) 定义的数列 \((u_n)\)。
{: .zh }

<strong>1.</strong> Montrer que \(\forall n\in\mathbb{N}\), \(u_n\in[0,1]\).
{: .fr-exo }

证明 \(\forall n\in\mathbb{N}, u_n\in[0,1]\)。
{: .zh }

!!! sol ""

    <strong>Solution.</strong> On procède par récurrence.
    {: .fr-exo }

    <strong>解.</strong> 用数学归纳法。
    {: .zh }

    <strong>Initialisation :</strong> On a \(u_0=0\in[0,1]\).
    {: .fr-exo }

    <strong>初始：</strong> \(u_0=0\in[0,1]\)。
    {: .zh }

    <strong>Hérédité :</strong> Supposons \(u_n\in[0,1]\). La fonction \(\cos\) est décroissante sur \([0,1]\). Donc
    {: .fr-exo }

    <strong>归纳：</strong> 设 \(u_n\in[0,1]\)。函数 \(\cos\) 在 \([0,1]\) 上递减。故
    {: .zh }

    \[
    \cos(1)\leqslant\cos(u_n)\leqslant\cos(0)=1.
    \]

    Comme \(\cos(1)>0\), on a bien
    {: .fr-exo }

    由于 \(\cos(1)>0\)，确有
    {: .zh }

    \[
    u_{n+1}=\cos(u_n)\in[0,1].
    \]

    <strong>Conclusion :</strong> Ainsi,
    {: .fr-exo }

    <strong>结论：</strong> 因此，
    {: .zh }

    \[
    \boxed{\forall n\in\mathbb{N},\qquad u_n\in[0,1].}
    \]

<strong>2.</strong> Montrer que l'équation \(\cos x=x\) d'inconnue \(x\in\mathbb{R}\) admet une unique solution notée \(\alpha\) et que \(\alpha\in[0,1]\).
{: .fr-exo }

证明方程 \(\cos x=x\)（未知量 \(x\in\mathbb{R}\)）有唯一解，记为 \(\alpha\)，且 \(\alpha\in[0,1]\)。
{: .zh }

!!! sol ""

    <strong>Solution.</strong> Posons
    {: .fr-exo }

    <strong>解.</strong> 令
    {: .zh }

    \[
    g(x)=\cos x-x.
    \]

    La fonction \(g\) est continue sur \(\mathbb{R}\), et
    {: .fr-exo }

    函数 \(g\) 在 \(\mathbb{R}\) 上连续，且
    {: .zh }

    \[
    g(0)=1>0,\qquad g(1)=\cos1-1<0.
    \]

    Par le théorème des valeurs intermédiaires, il existe \(\alpha\in]0,1[\) tel que \(g(\alpha)=0\), c'est-à-dire \(\cos\alpha=\alpha\).
    {: .fr-exo }

    由介值定理，存在 \(\alpha\in]0,1[\) 使 \(g(\alpha)=0\)，即 \(\cos\alpha=\alpha\)。
    {: .zh }

    De plus, pour tout \(x\in\mathbb{R}\setminus\left\{-\frac\pi2+2k\pi,\,k\in\mathbb{Z}\right\}\),
    {: .fr-exo }

    此外，对任意 \(x\in\mathbb{R}\setminus\left\{-\frac\pi2+2k\pi,\,k\in\mathbb{Z}\right\}\)，
    {: .zh }

    \[
    g'(x)=-\sin x-1<0.
    \]

    La fonction \(g\) est donc strictement décroissante sur \(\mathbb{R}\). L'équation \(g(x)=0\) admet donc au plus une solution sur \([0,1]\). Comme elle en admet une, celle-ci est unique.
    {: .fr-exo }

    故函数 \(g\) 在 \(\mathbb{R}\) 上严格递减。方程 \(g(x)=0\) 在 \([0,1]\) 上至多有一个解；又已知它有一个解，故解唯一。
    {: .zh }

    \[
    \boxed{\text{L'équation }\cos x=x\text{ admet une unique solution }\alpha\in]0,1[.}
    \]

<strong>3.</strong> Montrer que \(\forall n\in\mathbb{N}\), \(|u_{n+1}-\alpha|\leqslant\sin(1)|u_n-\alpha|\).
{: .fr-exo }

证明 \(\forall n\in\mathbb{N}, |u_{n+1}-\alpha|\leqslant\sin(1)|u_n-\alpha|\)。
{: .zh }

!!! sol ""

    <strong>Solution.</strong> Soit \(n\in\mathbb{N}\). On a
    {: .fr-exo }

    <strong>解.</strong> 设 \(n\in\mathbb{N}\)。有
    {: .zh }

    \[
    u_{n+1}-\alpha=\cos(u_n)-\cos(\alpha).
    \]

    Si \(u_n=\alpha\) alors \(u_{n+1}-\alpha=0=\sin(1)|u_n-\alpha|\).
    {: .fr-exo }

    若 \(u_n=\alpha\)，则 \(u_{n+1}-\alpha=0=\sin(1)|u_n-\alpha|\)。
    {: .zh }

    Sinon on applique l'inégalité des accroissements finis à \(\cos\) sur l'intervalle \([u_n,\alpha]\) si \(u_n<\alpha\), ou l'intervalle \([\alpha,u_n]\) si \(u_n>\alpha\), tous deux contenus dans \([0,1]\),
    {: .fr-exo }

    否则，当 \(u_n<\alpha\) 时对区间 \([u_n,\alpha]\)、当 \(u_n>\alpha\) 时对区间 \([\alpha,u_n]\)（两者都包含于 \([0,1]\)）上的 \(\cos\) 应用有限增量不等式：
    {: .zh }

    \[
    |\cos(u_n)-\cos(\alpha)|\leqslant\sup_{x\in[0,1]}|\sin x|\,|u_n-\alpha|.
    \]

    Or \(\sin\) est croissante sur \([0,1]\), donc
    {: .fr-exo }

    又 \(\sin\) 在 \([0,1]\) 上递增，故
    {: .zh }

    \[
    \sup_{x\in[0,1]}|\sin x|=\sin(1).
    \]

    Ainsi,
    {: .fr-exo }

    因此，
    {: .zh }

    \[
    \boxed{\forall n\in\mathbb{N},\qquad |u_{n+1}-\alpha|\leqslant\sin(1)|u_n-\alpha|.}
    \]

<strong>4.</strong> En déduire que \((u_n)\) converge au moins exponentiellement vers \(\alpha\).
{: .fr-exo }

由此推出 \((u_n)\) 至少以指数速度收敛于 \(\alpha\)。
{: .zh }

!!! sol ""

    <strong>Solution.</strong> Par récurrence, la question précédente donne
    {: .fr-exo }

    <strong>解.</strong> 由归纳法，上一问给出
    {: .zh }

    \[
    |u_n-\alpha|\leqslant(\sin1)^n|u_0-\alpha|=\alpha(\sin1)^n.
    \]

    Comme \(0<\sin1<1\), on a \((\sin1)^n\to0\). Donc
    {: .fr-exo }

    由于 \(0<\sin1<1\)，有 \((\sin1)^n\to0\)。故
    {: .zh }

    \[
    |u_n-\alpha|\longrightarrow0,
    \]

    c'est-à-dire
    {: .fr-exo }

    即
    {: .zh }

    \[
    \boxed{u_n\longrightarrow\alpha.}
    \]

    La convergence est au moins exponentielle avec un facteur inférieur à \(\sin1<1\).
    {: .fr-exo }

    收敛至少是指数级的，公比小于 \(\sin1<1\)。
    {: .zh }

### Exercice 7 <span class="heading-zh">练习 7</span>

<p class="exo-type">Étude de fonction　函数研究</p>

Soit \(f:\mathbb{R}_+^*\to\mathbb{R}\) définie par \(\forall x>0\), \(f(x)=x^{1+\frac1x}\).
{: .fr-exo }

设 \(f:\mathbb{R}_+^*\to\mathbb{R}\) 定义为 \(\forall x>0, f(x)=x^{1+\frac1x}\)。
{: .zh }

<strong>1.</strong> Montrer que \(f\) se prolonge par continuité en \(0\). On note encore \(f:\mathbb{R}_+\to\mathbb{R}\) ce prolongement. Étudier la dérivabilité de \(f\) en \(0\).
{: .fr-exo }

证明 \(f\) 可连续延拓到 \(0\)。仍用 \(f:\mathbb{R}_+\to\mathbb{R}\) 记此延拓。研究 \(f\) 在 \(0\) 处的可导性。
{: .zh }

!!! sol ""

    <strong>Solution.</strong> Pour \(x>0\),
    {: .fr-exo }

    <strong>解.</strong> 对 \(x>0\)，
    {: .zh }

    \[
    f(x)=x^{1+1/x}=\exp\left(\left(1+\frac1x\right)\ln x\right).
    \]

    Or quand \(x\to0^+\)
    {: .fr-exo }

    而当 \(x\to0^+\) 时
    {: .zh }

    \[
    \left(1+\frac1x\right)\ln x=\ln x+\frac{\ln x}{x}\longrightarrow-\infty.
    \]

    Donc
    {: .fr-exo }

    故
    {: .zh }

    \[
    f(x)\longrightarrow0.
    \]

    On prolonge \(f\) en \(0\) en posant \(f(0)=0\). La fonction prolongée est continue en \(0\).
    {: .fr-exo }

    令 \(f(0)=0\) 将 \(f\) 延拓到 \(0\)。延拓后的函数在 \(0\) 处连续。
    {: .zh }

    Pour la dérivabilité en \(0\), on étudie
    {: .fr-exo }

    为研究在 \(0\) 处的可导性，考察
    {: .zh }

    \[
    \frac{f(x)-f(0)}{x}=\frac{x^{1+1/x}}{x}=x^{1/x}=\exp\left(\frac{\ln x}{x}\right).
    \]

    Quand \(x\to0^+\), \(\frac{\ln x}{x}\to-\infty\), donc
    {: .fr-exo }

    当 \(x\to0^+\) 时，\(\frac{\ln x}{x}\to-\infty\)，故
    {: .zh }

    \[
    \exp\left(\frac{\ln x}{x}\right)\longrightarrow0.
    \]

    Ainsi,
    {: .fr-exo }

    于是，
    {: .zh }

    \[
    \boxed{f\ \text{est dérivable en }0,\ \text{et } f'(0)=0.}
    \]

<strong>2.</strong> Calculer la dérivée de \(f\) sur \(\mathbb{R}_+^*\).
{: .fr-exo }

计算 \(f\) 在 \(\mathbb{R}_+^*\) 上的导数。
{: .zh }

!!! sol ""

    <strong>Solution.</strong> On écrit quand \(x>0\)
    {: .fr-exo }

    <strong>解.</strong> 当 \(x>0\) 时写成
    {: .zh }

    \[
    \ln f(x)=\left(1+\frac1x\right)\ln x.
    \]

    En dérivant,
    {: .fr-exo }

    求导得
    {: .zh }

    \[
    \frac{f'(x)}{f(x)}=\frac1x+\frac{1-\ln x}{x^2}=\frac{x+1-\ln x}{x^2}.
    \]

    Donc
    {: .fr-exo }

    故
    {: .zh }

    \[
    \boxed{f'(x)=x^{1+1/x}\frac{x+1-\ln x}{x^2}.}
    \]

<strong>3.</strong> (a) Montrer que \(\forall x\in\mathbb{R}_+^*\), \(\ln x\leqslant x-1\).
{: .fr-exo }

(a) 证明 \(\forall x\in\mathbb{R}_+^*, \ln x\leqslant x-1\)。
{: .zh }

!!! sol ""

    <strong>Solution.</strong> Soit
    {: .fr-exo }

    <strong>解.</strong> 令
    {: .zh }

    \[
    h(x)=x-1-\ln x.
    \]

    Alors
    {: .fr-exo }

    则
    {: .zh }

    \[
    h'(x)=1-\frac1x=\frac{x-1}{x}.
    \]

    Sur \(]0,1[\), \(h'\) est strictement négative ; sur \(]1,+\infty[\), \(h'(x)>0\). La fonction \(h\) admet donc un minimum en \(1\), et
    {: .fr-exo }

    在 \(]0,1[\) 上 \(h'\) 严格为负；在 \(]1,+\infty[\) 上 \(h'(x)>0\)。故函数 \(h\) 在 \(1\) 处取得最小值，且
    {: .zh }

    \[
    h(1)=0.
    \]

    Ainsi, pour tout \(x>0\), \(h(x)\geqslant0\), c'est-à-dire
    {: .fr-exo }

    因此对任意 \(x>0\)，\(h(x)\geqslant0\)，即
    {: .zh }

    \[
    \boxed{\ln x\leqslant x-1.}
    \]

<strong>(b)</strong> En déduire le tableau de variation de \(f\).
{: .fr-exo }

<strong>(b)</strong> 由此推出 \(f\) 的变化表。
{: .zh }

!!! sol ""

    <strong>Solution.</strong> D'après la question précédente,
    {: .fr-exo }

    <strong>解.</strong> 由上一问，
    {: .zh }

    \[
    x+1-\ln x=x+1-\ln x\geqslant x+1-(x-1)=2>0.
    \]

    Donc, pour tout \(x>0\), \(f'(x)>0\). La fonction \(f\) est strictement croissante sur \(]0,+\infty[\).
    {: .fr-exo }

    故对任意 \(x>0\)，\(f'(x)>0\)。函数 \(f\) 在 \(]0,+\infty[\) 上严格递增。
    {: .zh }

    \[
    \begin{array}{c|cc}
    x & 0 & \hspace{2em}+\infty \\ \hline
    f'(x) & & \hspace{1em}+ \\ \hline
    f(x) & 0 & \quad\nearrow\ \ +\infty
    \end{array}
    \]

<strong>4.</strong> Calculer les limites \(\displaystyle\lim_{x\to+\infty}f(x)\), \(\displaystyle\lim_{x\to+\infty}\frac{f(x)}{x}\) puis \(\displaystyle\lim_{x\to+\infty}f(x)-x\).
{: .fr-exo }

计算极限 \(\displaystyle\lim_{x\to+\infty}f(x)\)、\(\displaystyle\lim_{x\to+\infty}\frac{f(x)}{x}\)，以及 \(\displaystyle\lim_{x\to+\infty}f(x)-x\)。
{: .zh }

!!! sol ""

    <strong>Solution.</strong> On a
    {: .fr-exo }

    <strong>解.</strong> 有
    {: .zh }

    \[
    f(x)=x^{1+1/x}=x\,x^{1/x}.
    \]

    Or, d'après le théorème des croissances comparées,
    {: .fr-exo }

    而由增长比较定理，
    {: .zh }

    \[
    x^{1/x}=e^{\ln x/x}\longrightarrow e^0=1.
    \]

    Donc
    {: .fr-exo }

    故
    {: .zh }

    \[
    f(x)\sim x\longrightarrow+\infty.
    \]

    Ainsi,
    {: .fr-exo }

    因此，
    {: .zh }

    \[
    \boxed{\lim_{x\to+\infty}f(x)=+\infty.}
    \]

    De plus,
    {: .fr-exo }

    此外，
    {: .zh }

    \[
    \frac{f(x)}{x}=x^{1/x}\longrightarrow1.
    \]

    Donc
    {: .fr-exo }

    故
    {: .zh }

    \[
    \boxed{\lim_{x\to+\infty}\frac{f(x)}{x}=1.}
    \]

    Enfin,
    {: .fr-exo }

    最后，
    {: .zh }

    \[
    f(x)-x=x\left(x^{1/x}-1\right).
    \]

    Or
    {: .fr-exo }

    而
    {: .zh }

    \[
    x^{1/x}=e^{\ln x/x}=1+\frac{\ln x}{x}+o\left(\frac{\ln x}{x}\right).
    \]

    Donc
    {: .fr-exo }

    故
    {: .zh }

    \[
    f(x)-x=x\left(\frac{\ln x}{x}+o\left(\frac{\ln x}{x}\right)\right)=\ln x+o(\ln x)\longrightarrow+\infty.
    \]

    Ainsi,
    {: .fr-exo }

    因此，
    {: .zh }

    \[
    \boxed{\lim_{x\to+\infty}(f(x)-x)=+\infty.}
    \]

!!! warning "Vocabulaire clé&nbsp;&nbsp;重点词汇<br><span class='zh-title'>第二部分（Exercices supplémentaires）核心术语</span>"

    - <strong>par récurrence : initialisation / hérédité</strong>：数学归纳法：初始 / 归纳
    - <strong>solution unique</strong>：唯一解
    - <strong>croissante / décroissante</strong>：递增 / 递减
    - <strong>au moins exponentiellement</strong>：至少以指数速度
    - <strong>prolongement par continuité</strong>：连续延拓
    - <strong>tableau de variation</strong>：变化表
    - <strong>croissances comparées</strong>：增长比较
    - <strong>logarithme népérien</strong>：自然对数
    - <strong>on pose</strong>：令；设
    - <strong>c'est-à-dire</strong>：即
    - <strong>on conclut que</strong>：可得（结论）
    - <strong>étudier la dérivabilité</strong>：研究可导性
    - <strong>d'après la question précédente</strong>：由上一问
    - <strong>en déduire</strong>：由此推出
    - <strong>au voisinage de</strong>：在……附近
    - <strong>quand \(x\to+\infty\)</strong>：当 \(x\to+\infty\) 时
