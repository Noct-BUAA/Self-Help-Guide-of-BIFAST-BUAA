---
title: TD9 函数的极限解答
comments: true
---

# 第 9 次习题课　函数的极限

<div class="lecture-hero">
<p class="lecture-hero__fr">TD n°9 — Limites de fonctions</p>
<p class="lecture-badge">ÉNONCÉ &amp; CORRIGÉ · 题目与参考解答</p>
<p class="lecture-hero__meta">中法对照讲义 · 由 LaTeX 源文件渲染</p>
</div>

!!! info "阅读说明"

    每段先列法语原文；其下缩进、带深蓝竖条的小字号段落为中文翻译。<strong>加粗</strong>为关键词，括号内为中文释义。

## Exercices à préparer <span class="heading-zh">课前准备练习</span>

### Exercice 1 <span class="heading-zh">练习 1</span>

<p class="exo-type">Limites　极限</p>

Déterminer les limites suivantes :
{: .fr-exo }

求下列极限：
{: .zh }

\[
\text{(a)}\ \lim_{x\to0}\frac{\sqrt{1+x}-\sqrt{1-x}}{x}
\qquad\qquad
\text{(b)}\ \lim_{x\to+\infty}\sqrt{\frac{x^3}{x-1}}-x
\]

\[
\text{(c)}\ \lim_{x\to\frac{\pi}{4}}\frac{\sin x-\cos x}{x-\frac{\pi}{4}}
\qquad\qquad
\text{(d)}\ \lim_{x\to\frac{\pi}{3}}\frac{\sin(3x)}{1-2\cos x}
\]

\[
\text{(e)}\ \lim_{x\to0^+}x^x
\qquad\qquad
\text{(f)}\ \lim_{x\to0}\frac{\sin x}{\sqrt{1-\cos x}}
\quad\text{(distinguer }\lim_{x\to0^+}\text{ et }\lim_{x\to0^-}\text{)}
\]

!!! sol ""

    <strong>Solution.</strong>
    {: .fr-exo }

    <strong>解.</strong>
    {: .zh }

    <strong>(a)</strong> On multiplie par la quantité conjuguée :
    {: .fr-exo }

    <strong>(a)</strong> 乘以共轭量：
    {: .zh }

    \[
    \frac{\sqrt{1+x}-\sqrt{1-x}}{x}
    =\frac{(1+x)-(1-x)}{x\left(\sqrt{1+x}+\sqrt{1-x}\right)}
    =\frac{2}{\sqrt{1+x}+\sqrt{1-x}}.
    \]

    Donc
    {: .fr-exo }

    因此
    {: .zh }

    \[
    \boxed{\lim_{x\to0}\frac{\sqrt{1+x}-\sqrt{1-x}}{x}=1}.
    \]

    <strong>(b)</strong> Pour \(x>1\),
    {: .fr-exo }

    <strong>(b)</strong> 当 \(x>1\) 时，
    {: .zh }

    \[
    \sqrt{\frac{x^3}{x-1}}=x\sqrt{\frac{x}{x-1}}
    =x\left(1-\frac{1}{x}\right)^{-1/2}
    =x\left(1+\frac{1}{2x}+o\left(\frac{1}{x}\right)\right)
    =x+\frac{1}{2}+o(1).
    \]

    Donc
    {: .fr-exo }

    因此
    {: .zh }

    \[
    \boxed{\lim_{x\to+\infty}\left(\sqrt{\frac{x^3}{x-1}}-x\right)=\frac{1}{2}}.
    \]

    <strong>(c\)</strong> On écrit
    {: .fr-exo }

    <strong>(c\)</strong> 写成
    {: .zh }

    \[
    \sin x-\cos x=\sqrt{2}\sin\left(x-\frac{\pi}{4}\right).
    \]

    Puis on pose \(x=\frac{\pi}{4}+h\), alors
    {: .fr-exo }

    再令 \(x=\frac{\pi}{4}+h\)，则
    {: .zh }

    \[
    \frac{\sin x-\cos x}{x-\frac{\pi}{4}}
    =\sqrt{2}\frac{\sin\left(x-\frac{\pi}{4}\right)}{x-\frac{\pi}{4}}
    =\sqrt{2}\frac{\sin(h)}{h}\longrightarrow\sqrt{2}.
    \]

    Ainsi,
    {: .fr-exo }

    于是
    {: .zh }

    \[
    \boxed{\lim_{x\to\frac{\pi}{4}}\frac{\sin x-\cos x}{x-\frac{\pi}{4}}=\sqrt{2}}.
    \]

    <strong>(d)</strong> Posons \(h=x-\frac{\pi}{3}\). Alors \(x=\frac{\pi}{3}+h\) et \(h\to0\). On a
    {: .fr-exo }

    <strong>(d)</strong> 令 \(h=x-\frac{\pi}{3}\)。则 \(x=\frac{\pi}{3}+h\) 且 \(h\to0\)。有
    {: .zh }

    \[
    \sin(3x)=\sin(\pi+3h)=-\sin(3h)\sim-3h,
    \]

    et on a
    {: .fr-exo }

    且
    {: .zh }

    \[
    \cos\left(\frac{\pi}{3}+h\right)=\cos\frac{\pi}{3}\cos h-\sin\frac{\pi}{3}\sin h
    =\frac{1}{2}\cos h-\frac{\sqrt{3}}{2}\sin h
    \]

    avec \(1-\cos h\sim\frac{h^2}{2}\) et \(\sin h\sim h\), donc
    {: .fr-exo }

    其中 \(1-\cos h\sim\frac{h^2}{2}\)、\(\sin h\sim h\)，故
    {: .zh }

    \[
    1-2\cos x\sim\sqrt{3}h
    \]

    et
    {: .fr-exo }

    且
    {: .zh }

    \[
    \frac{\sin(3x)}{1-2\cos x}\sim\frac{-3h}{\sqrt{3}h}=-\sqrt{3}.
    \]

    Ainsi,
    {: .fr-exo }

    于是
    {: .zh }

    \[
    \boxed{\lim_{x\to\frac{\pi}{3}}\frac{\sin(3x)}{1-2\cos x}=-\sqrt{3}}.
    \]

    <strong>(e)</strong> On écrit
    {: .fr-exo }

    <strong>(e)</strong> 写成
    {: .zh }

    \[
    x^x=e^{x\ln x}.
    \]

    Or, d'après le théorème des croissances comparées,
    {: .fr-exo }

    而由增长比较定理，
    {: .zh }

    \[
    x\ln x\longrightarrow0\qquad(x\to0^+).
    \]

    Donc
    {: .fr-exo }

    因此
    {: .zh }

    \[
    \boxed{\lim_{x\to0^+}x^x=1}.
    \]

    <strong>(f)</strong> On sait
    {: .fr-exo }

    <strong>(f)</strong> 已知
    {: .zh }

    \[
    1-\cos x\sim\frac{x^2}{2}
    \qquad\text{et}\qquad
    \sin x\sim x
    \]

    donc
    {: .fr-exo }

    因此
    {: .zh }

    \[
    \sqrt{1-\cos x}\sim\frac{|x|}{\sqrt{2}}.
    \]

    Ainsi,
    {: .fr-exo }

    于是
    {: .zh }

    \[
    \frac{\sin x}{\sqrt{1-\cos x}}\sim\sqrt{2}\,\frac{x}{|x|}.
    \]

    Pour \(x>0\) assez petit,
    {: .fr-exo }

    当 \(x>0\) 足够小时，
    {: .zh }

    \[
    \frac{\sin x}{\sqrt{1-\cos x}}\sim\sqrt{2}.
    \]

    Pour \(x<0\) assez petit,
    {: .fr-exo }

    当 \(x<0\) 足够小时，
    {: .zh }

    \[
    \frac{\sin x}{\sqrt{1-\cos x}}\sim-\sqrt{2}.
    \]

    On obtient donc
    {: .fr-exo }

    因此得到
    {: .zh }

    \[
    \boxed{\lim_{x\to0^+}\frac{\sin x}{\sqrt{1-\cos x}}=\sqrt{2},
    \qquad
    \lim_{x\to0^-}\frac{\sin x}{\sqrt{1-\cos x}}=-\sqrt{2}}.
    \]

### Exercice 2 <span class="heading-zh">练习 2</span>

<p class="exo-type">Fonction implicite　隐函数</p>

Pour tout \(t>0\), on considère l'équation d'inconnue \(x\in\mathbb{R}\) suivante :
{: .fr-exo }

对任意 \(t>0\)，考虑下列关于未知量 \(x\in\mathbb{R}\) 的方程：
{: .zh }

\[
x^2+e^{tx}-2-\frac{1}{t}=0 \qquad (E_t)
\]

On pose la fonction \(g_t:x\mapsto x^2+e^{tx}-2-\frac{1}{t}\)
{: .fr-exo }

并令函数 \(g_t:x\mapsto x^2+e^{tx}-2-\frac{1}{t}\)。
{: .zh }

<strong>1.</strong> On fixe \(t>0\) dans cette question.
{: .fr-exo }

本问中固定 \(t>0\)。
{: .zh }

<strong>(a)</strong> Justifier que \(g_t'\) s'annule en un unique point qu'on notera \(\alpha_t\).
{: .fr-exo }

<strong>(a)</strong> 证明 \(g_t'\) 在唯一一点取零值，记该点为 \(\alpha_t\)。
{: .zh }

!!! sol ""

    <strong>Solution.</strong> La fonction \(g_t\) est définie continue deux fois dérivable sur \(\mathbb{R}\) car composée de fonctions continues deux fois dérivables sur \(\mathbb{R}\) et \(\forall x\in\mathbb{R}\),
    {: .fr-exo }

    <strong>解.</strong> 函数 \(g_t\) 在 \(\mathbb{R}\) 上有定义、连续且二次可导，因为它是 \(\mathbb{R}\) 上连续且二次可导函数的复合；并且 \(\forall x\in\mathbb{R}\)，
    {: .zh }

    \[
    g_t'(x)=2x+te^{tx},
    \qquad
    g_t''(x)=2+t^2e^{tx}>0.
    \]

    La fonction \(g_t'\) est donc strictement croissante sur \(\mathbb{R}\). De plus, d'après les croissances comparées,
    {: .fr-exo }

    因此 \(g_t'\) 在 \(\mathbb{R}\) 上严格递增。此外，由增长比较定理，
    {: .zh }

    \[
    \lim_{x\to-\infty}g_t'(x)=-\infty,
    \qquad
    \lim_{x\to+\infty}g_t'(x)=+\infty.
    \]

    Par le théorème des valeurs intermédiaires, \(g_t'\) s'annule en un unique point, noté \(\alpha_t\).
    {: .fr-exo }

    由介值定理，\(g_t'\) 在唯一一点取零值，记该点为 \(\alpha_t\)。
    {: .zh }

<strong>(b)</strong> Dresser le tableau des variations de \(g_t\).
{: .fr-exo }

<strong>(b)</strong> 列出 \(g_t\) 的变化表。
{: .zh }

!!! sol ""

    <strong>Solution.</strong> Comme \(g_t'\) est strictement croissante et s'annule en \(\alpha_t\), on a
    {: .fr-exo }

    <strong>解.</strong> 由于 \(g_t'\) 严格递增且在 \(\alpha_t\) 处取零值，有
    {: .zh }

    \[
    g_t'(x)<0\quad\text{pour }x<\alpha_t,
    \qquad
    g_t'(x)>0\quad\text{pour }x>\alpha_t.
    \]

    La fonction \(g_t\) est donc strictement décroissante sur \(]-\infty,\alpha_t]\) et strictement croissante sur \([\alpha_t,+\infty[\).
    {: .fr-exo }

    因此函数 \(g_t\) 在 \(]-\infty,\alpha_t]\) 上严格递减，在 \([\alpha_t,+\infty[\) 上严格递增。
    {: .zh }

    \[
    \begin{array}{c|ccccc}
    x & -\infty & & \alpha_t & & +\infty \\ \hline
    g_t'(x) & & - & 0 & + & \\ \hline
    g_t(x) & +\infty & \searrow & g_t(\alpha_t) & \nearrow & +\infty
    \end{array}
    \]

<strong>(c\)</strong> Déterminer le nombre de solutions de \((E_t)\) en justifiant votre réponse.
{: .fr-exo }

<strong>(c\)</strong> 确定 \((E_t)\) 的解的个数，并说明理由。
{: .zh }

!!! sol ""

    <strong>Solution.</strong> On a
    {: .fr-exo }

    <strong>解.</strong> 有
    {: .zh }

    \[
    g_t(0)=1-2-\frac{1}{t}=-1-\frac{1}{t}<0.
    \]

    Comme \(g_t\) atteint son minimum en \(\alpha_t\), on a
    {: .fr-exo }

    由于 \(g_t\) 在 \(\alpha_t\) 处取得最小值，有
    {: .zh }

    \[
    g_t(\alpha_t)\leqslant g_t(0)<0.
    \]

    D'autre part,
    {: .fr-exo }

    另一方面，
    {: .zh }

    \[
    \lim_{x\to-\infty}g_t(x)=+\infty,
    \qquad
    \lim_{x\to+\infty}g_t(x)=+\infty.
    \]

    La fonction \(g_t\) est continue, strictement décroissante puis strictement croissante, avec un minimum négatif. Elle s'annule donc exactement deux fois : une fois sur \(]-\infty,0[\) et une fois sur \(]0,+\infty[\).
    {: .fr-exo }

    函数 \(g_t\) 连续，先严格递减再严格递增，且最小值严格为负。因此它恰有两次取零值：一次在 \(]-\infty,0[\) 上，一次在 \(]0,+\infty[\) 上。
    {: .zh }

    \[
    \boxed{(E_t)\text{ admet exactement deux solutions réelles : une négative et une positive.}}
    \]

Pour la suite de l'exercice, on note \(f(t)\) l'unique solution positive de \((E_t)\).
{: .fr-exo }

以下记 \(f(t)\) 为 \((E_t)\) 的唯一正解。
{: .zh }

<strong>2.</strong> Soient \(s>t>0\). Déterminer le signe de \(g_t(f(s))\) puis en déduire les variations de \(f\).
{: .fr-exo }

设 \(s>t>0\)。确定 \(g_t(f(s))\) 的符号，并由此推出 \(f\) 的单调性。
{: .zh }

!!! sol ""

    <strong>Solution.</strong> Soient \(s>t>0\). On a
    {: .fr-exo }

    <strong>解.</strong> 设 \(s>t>0\)。有
    {: .zh }

    \[
    g_s(f(s))=0,
    \]

    c'est-à-dire
    {: .fr-exo }

    即
    {: .zh }

    \[
    f(s)^2+e^{sf(s)}-2-\frac{1}{s}=0.
    \]

    Alors
    {: .fr-exo }

    则
    {: .zh }

    \[
    g_t(f(s))=f(s)^2+e^{tf(s)}-2-\frac{1}{t}.
    \]

    En utilisant l'égalité précédente,
    {: .fr-exo }

    利用前一等式，
    {: .zh }

    \[
    g_t(f(s))=\left(e^{tf(s)}-e^{sf(s)}\right)+\left(\frac{1}{s}-\frac{1}{t}\right).
    \]

    Comme \(s>t\) et \(f(s)>0\), on a
    {: .fr-exo }

    由于 \(s>t\) 且 \(f(s)>0\)，有
    {: .zh }

    \[
    e^{tf(s)}<e^{sf(s)},
    \]

    donc
    {: .fr-exo }

    因此
    {: .zh }

    \[
    e^{tf(s)}-e^{sf(s)}<0.
    \]

    De plus, \(s>t>0\) donne
    {: .fr-exo }

    此外，\(s>t>0\) 给出
    {: .zh }

    \[
    \frac{1}{s}-\frac{1}{t}<0.
    \]

    Ainsi,
    {: .fr-exo }

    于是
    {: .zh }

    \[
    \boxed{g_t(f(s))<0}.
    \]

    On sait que \(g_t\) est strictement croissante sur \([\alpha_t,+\infty[\). Or \(g_t(0)<0\) et \(g_t'(0)=t>0\), donc \(\alpha_t<0\). Comme \(g_t\) est strictement croissante sur \(\mathbb{R}_+\) l'inégalité \(g_t(f(s))<0=g_t(f(t))\) donne
    {: .fr-exo }

    已知 \(g_t\) 在 \([\alpha_t,+\infty[\) 上严格递增。而 \(g_t(0)<0\)， \(g_t'(0)=t>0\)，故 \(\alpha_t<0\)。由于 \(g_t\) 在 \(\mathbb{R}_+\) 上严格递增， 由不等式 \(g_t(f(s))<0=g_t(f(t))\) 得
    {: .zh }

    \[
    f(s)<f(t).
    \]

    La fonction \(f\) est donc strictement décroissante sur \(]0,+\infty[\).
    {: .fr-exo }

    因此函数 \(f\) 在 \(]0,+\infty[\) 上严格递减。
    {: .zh }

<strong>3.</strong> Montrer que \(f\) admet des limites en \(0^+\) et en \(+\infty\). Déterminer ces limites.
{: .fr-exo }

证明 \(f\) 在 \(0^+\) 与 \(+\infty\) 处有极限，并求出这些极限。
{: .zh }

!!! sol ""

    <strong>Solution.</strong> La fonction \(f\) est monotone décroissante sur \(]0,+\infty[\), d'après le théorème de limite monotone elle admet donc des limites dans \(\overline{\mathbb{R}}\) en \(0^+\) et \(+\infty\).
    {: .fr-exo }

    <strong>解.</strong> 函数 \(f\) 在 \(]0,+\infty[\) 上单调递减，由单调极限定理，它在 \(0^+\) 与 \(+\infty\) 处有（扩充实数范围内的）极限。
    {: .zh }

    — Quand \(t\to+\infty\) : si \(f(t)\) ne tendait pas vers \(0\) mais vers \(\ell>0\), on aurait \(e^{tf(t)}\to+\infty\), alors que
    {: .fr-exo }

    — 当 \(t\to+\infty\) 时：若 \(f(t)\) 不趋于 \(0\) 而趋于 \(\ell>0\)，则 \(e^{tf(t)}\to+\infty\)，然而
    {: .zh }

    \[
    f(t)^2+e^{tf(t)}=2+\frac{1}{t}\longrightarrow2,
    \]

    ce qui est impossible. Donc
    {: .fr-exo }

    这是不可能的。因此
    {: .zh }

    \[
    \boxed{\lim_{t\to+\infty}f(t)=0}.
    \]

    — Quand \(t\to0^+\) : on a
    {: .fr-exo }

    — 当 \(t\to0^+\) 时：有
    {: .zh }

    \[
    f(t)^2+e^{tf(t)}=2+\frac{1}{t}\longrightarrow+\infty.
    \]

    Si \(f(t)\) ne tendait pas vers \(+\infty\) mais vers \(\ell>0\) on aurait
    {: .fr-exo }

    若 \(f(t)\) 不趋于 \(+\infty\) 而趋于 \(\ell>0\)，则会有
    {: .zh }

    \[
    f(t)^2+e^{tf(t)}\longrightarrow\ell^2+1\neq+\infty
    \]

    donc
    {: .fr-exo }

    因此
    {: .zh }

    \[
    \boxed{\lim_{t\to0^+}f(t)=+\infty}.
    \]

<strong>4.</strong> En s'inspirant de la question précédente, montrer que \(f\) est continue sur \(]0,+\infty[\).
{: .fr-exo }

仿照前一问，证明 \(f\) 在 \(]0,+\infty[\) 上连续。
{: .zh }

!!! sol ""

    <strong>Solution.</strong> Montrons que \(f\) est continue sur \(]0,+\infty[\).
    {: .fr-exo }

    <strong>解.</strong> 证明 \(f\) 在 \(]0,+\infty[\) 上连续。
    {: .zh }

    Soit \(t>0\). La fonction \(f\) monotone sur \(\mathbb{R}_+^*\) admet une limite à droite \(\ell_1\in\overline{\mathbb{R}}_+\) et à gauche \(\ell_2\in\overline{\mathbb{R}}_+\) d'après le théorème de limite monotone.
    {: .fr-exo }

    设 \(t>0\)。单调函数 \(f\) 在 \(\mathbb{R}_+^*\) 上的右极限 \(\ell_1\in\overline{\mathbb{R}}_+\) 与左极限 \(\ell_2\in\overline{\mathbb{R}}_+\) 均存在（单调极限定理）。
    {: .zh }

    Alors, \(\ell_1\) et \(\ell_2\) vérifient
    {: .fr-exo }

    则 \(\ell_1\) 与 \(\ell_2\) 满足
    {: .zh }

    \[
    \lim_{s\to t^+}f(s)^2+e^{sf(s)}-2-\frac{1}{s}
    =\ell_1^2+e^{t\ell_1}-2-\frac{1}{t}=0
    \]

    et
    {: .fr-exo }

    且
    {: .zh }

    \[
    \lim_{s\to t^-}f(s)^2+e^{sf(s)}-2-\frac{1}{s}
    =\ell_2^2+e^{t\ell_2}-2-\frac{1}{t}=0
    \]

    Or la solution positive de \((E_t)\) est unique, donc \(\ell_1=\ell_2=f(t)\). C'est-à-dire \(f\) est continue en \(t\).
    {: .fr-exo }

    而 \((E_t)\) 的正解唯一，故 \(\ell_1=\ell_2=f(t)\)。也就是说 \(f\) 在 \(t\) 处连续。
    {: .zh }

    Ainsi \(f\) est continue sur \(]0,+\infty[\).
    {: .fr-exo }

    因此 \(f\) 在 \(]0,+\infty[\) 上连续。
    {: .zh }

<strong>5.</strong> Déterminer un équivalent de \(f(t)\) quand \(t\to+\infty\), puis quand \(t\to0^+\).\\[2pt] <em>Indication : pour l'équivalent en \(0^+\), commencer par montrer que \(tf(t)\to0\).</em>
{: .fr-exo }

求 \(f(t)\) 当 \(t\to+\infty\) 时的等价量，再求当 \(t\to0^+\) 时的等价量。\\[2pt] <em>提示：对 \(0^+\) 处的等价量，先证明 \(tf(t)\to0\)。</em>
{: .zh }

!!! sol ""

    <strong>Solution.</strong>
    {: .fr-exo }

    <strong>解.</strong>
    {: .zh }

    — <strong>Quand \(t\to+\infty\)</strong>. On a vu que \(f(t)\to0\). L'équation donne
    {: .fr-exo }

    — <strong>当 \(t\to+\infty\) 时</strong>。已证 \(f(t)\to0\)。方程给出
    {: .zh }

    \[
    e^{tf(t)}=2+\frac{1}{t}-f(t)^2\longrightarrow2.
    \]

    Donc
    {: .fr-exo }

    因此
    {: .zh }

    \[
    tf(t)\longrightarrow\ln2.
    \]

    Ainsi,
    {: .fr-exo }

    于是
    {: .zh }

    \[
    \boxed{f(t)\sim_{t\to+\infty}\frac{\ln2}{t}}.
    \]

    — <strong>Quand \(t\to0^+\)</strong>. On commence par montrer que \(tf(t)\to0\). En effet, de
    {: .fr-exo }

    — <strong>当 \(t\to0^+\) 时</strong>。先证明 \(tf(t)\to0\)。事实上，由
    {: .zh }

    \[
    f(t)^2+e^{tf(t)}=2+\frac{1}{t},
    \]

    on déduit
    {: .fr-exo }

    可得
    {: .zh }

    \[
    f(t)^2\leqslant2+\frac{1}{t}.
    \]

    Donc
    {: .fr-exo }

    因此
    {: .zh }

    \[
    tf(t)\leqslant t\sqrt{2+\frac{1}{t}}=\sqrt{2t^2+t}\longrightarrow0.
    \]

    Ainsi,
    {: .fr-exo }

    于是
    {: .zh }

    \[
    tf(t)\longrightarrow0.
    \]

    Par conséquent,
    {: .fr-exo }

    从而
    {: .zh }

    \[
    \lim_{t\to0^+}e^{tf(t)}=1.
    \]

    L'équation donne alors
    {: .fr-exo }

    此时方程给出
    {: .zh }

    \[
    f(t)^2=2+\frac{1}{t}-e^{tf(t)}\sim\frac{1}{t}+1\sim\frac{1}{t}.
    \]

    Comme \(f(t)>0\),
    {: .fr-exo }

    由于 \(f(t)>0\)，
    {: .zh }

    \[
    \boxed{f(t)\sim_{t\to0^+}\frac{1}{\sqrt{t}}}.
    \]

### Exercice 3 <span class="heading-zh">练习 3</span>

<p class="exo-type">Équivalents　等价量</p>

Trouver un équivalent simple de \(f\) au voisinage de \(0\) :
{: .fr-exo }

求 \(f\) 在 \(0\) 附近的简单等价量：
{: .zh }

\[
\text{(a)}\ f:x\mapsto\cos(\sin x)
\qquad\qquad
\text{(b)}\ f:x\mapsto\ln(\cos x)
\]

\[
\text{(c)}\ f:x\mapsto\ln(\sin x),\ \ x>0
\qquad\qquad
\text{(d)}\ f:x\mapsto\cos(ax)-\cos(bx)\quad (a,b\in\mathbb{R},\ a^2\neq b^2)
\]

!!! sol ""

    <strong>Solution.</strong>
    {: .fr-exo }

    <strong>解.</strong>
    {: .zh }

    <strong>(a)</strong> On a \(\lim\limits_{x\to0}\cos(\sin x)=1\). Donc
    {: .fr-exo }

    <strong>(a)</strong> 有 \(\lim\limits_{x\to0}\cos(\sin x)=1\)。因此
    {: .zh }

    \[
    \boxed{f(x)\sim_{x\to0}1}.
    \]

    <strong>(b)</strong> On a
    {: .fr-exo }

    <strong>(b)</strong> 有
    {: .zh }

    \[
    \cos x=1-\frac{x^2}{2}+o(x^2),
    \]

    donc
    {: .fr-exo }

    因此
    {: .zh }

    \[
    \ln(\cos x)=\ln\left(1-\frac{x^2}{2}+o(x^2)\right)\sim-\frac{x^2}{2}.
    \]

    Ainsi,
    {: .fr-exo }

    于是
    {: .zh }

    \[
    \boxed{f(x)\sim_{x\to0}-\frac{x^2}{2}}.
    \]

    <strong>(c\)</strong> Pour \(x>0\),
    {: .fr-exo }

    <strong>(c\)</strong> 当 \(x>0\) 时，
    {: .zh }

    \[
    \sin x=x\frac{\sin x}{x}\sim x.
    \]

    Donc
    {: .fr-exo }

    因此
    {: .zh }

    \[
    \ln(\sin x)=\ln x+\ln\left(\frac{\sin x}{x}\right)\sim\ln x,
    \]

    car \(\frac{\sin x}{x}\to1\), donc \(\ln\left(\frac{\sin x}{x}\right)\to0\).
    {: .fr-exo }

    因为 \(\frac{\sin x}{x}\to1\)，故 \(\ln\left(\frac{\sin x}{x}\right)\to0\)。
    {: .zh }

    \[
    \boxed{f(x)\sim_{x\to0^+}\ln x}.
    \]

    <strong>(d)</strong> On écrit
    {: .fr-exo }

    <strong>(d)</strong> 写成
    {: .zh }

    \[
    \cos(ax)-\cos(bx)
    =\left(1-\frac{a^2x^2}{2}+o(x^2)\right)
    -\left(1-\frac{b^2x^2}{2}+o(x^2)\right)
    =\frac{b^2-a^2}{2}x^2+o(x^2).
    \]

    Comme \(a^2\neq b^2\),
    {: .fr-exo }

    由于 \(a^2\neq b^2\)，
    {: .zh }

    \[
    \boxed{f(x)\sim_{x\to0}\frac{b^2-a^2}{2}x^2}.
    \]

!!! warning "Vocabulaire clé&nbsp;&nbsp;重点词汇<br><span class='zh-title'>第一部分（Exercices à préparer）核心术语</span>"

    - <strong>limite en un point</strong>：函数在某点的极限
    - <strong>limite à droite / à gauche</strong>：右极限 / 左极限
    - <strong>forme indéterminée</strong>：未定式
    - <strong>quantité conjuguée</strong>：共轭量（有理化因子）
    - <strong>développement limité (DL)</strong>：渐近展开
    - <strong>équivalent</strong>：等价量
    - <strong>au voisinage de \(0\)</strong>：在 \(0\) 附近
    - <strong>fonction implicite</strong>：隐函数
    - <strong>tableau de variations</strong>：变化表
    - <strong>théorème des valeurs intermédiaires</strong>：介值定理
    - <strong>théorème de la limite monotone</strong>：单调极限定理
    - <strong>strictement croissante / décroissante</strong>：严格递增 / 递减
    - <strong>s'annuler</strong>：取零值
    - <strong>solution positive</strong>：正解
    - <strong>croissances comparées</strong>：增长比较
    - <strong>on en déduit</strong>：由此推出

## Exercices supplémentaires <span class="heading-zh">补充练习</span>

### Exercice 4 <span class="heading-zh">练习 4</span>

<p class="exo-type">Limites　极限</p>

Calculer les limites suivantes en se servant d'équivalents :
{: .fr-exo }

利用等价量计算下列极限：
{: .zh }

\[
\text{(a)}\ \lim_{x\to\frac{\pi}{2}}\tan x\,\tan(2x)
\qquad\qquad
\text{(b)}\ \lim_{x\to\frac{1}{2}}(2x^2-3x+1)\tan(\pi x)
\]

\[
\text{(c)}\ \lim_{x\to0}\frac{\ln(\cos(ax))}{\ln(\cos(bx))},\ \ a,b\in\mathbb{R}^*
\qquad\qquad
\text{(d)}\ \lim_{x\to\frac{\pi}{2}}\frac{\ln(\sin^2 x)}{\left(\frac{\pi}{2}-x\right)^2}
\]

\[
\text{(e)}\ \lim_{x\to0^+}\frac{x\ln x}{x^x-1}
\]

!!! sol ""

    <strong>Solution.</strong>
    {: .fr-exo }

    <strong>解.</strong>
    {: .zh }

    <strong>(a)</strong> Posons \(h=x-\frac{\pi}{2}\). Alors \(x=\frac{\pi}{2}+h\) et \(h\to0\). On a
    {: .fr-exo }

    <strong>(a)</strong> 令 \(h=x-\frac{\pi}{2}\)。则 \(x=\frac{\pi}{2}+h\) 且 \(h\to0\)。有
    {: .zh }

    \[
    \tan x=\tan\left(\frac{\pi}{2}+h\right)=-\cot h\sim-\frac{1}{h},
    \]

    et
    {: .fr-exo }

    且
    {: .zh }

    \[
    \tan(2x)=\tan(\pi+2h)=\tan(2h)\sim2h.
    \]

    Donc
    {: .fr-exo }

    因此
    {: .zh }

    \[
    \tan x\,\tan(2x)\sim\left(-\frac{1}{h}\right)(2h)=-2.
    \]

    Ainsi,
    {: .fr-exo }

    于是
    {: .zh }

    \[
    \boxed{\lim_{x\to\frac{\pi}{2}}\tan x\,\tan(2x)=-2}.
    \]

    <strong>(b)</strong> On factorise
    {: .fr-exo }

    <strong>(b)</strong> 因式分解得
    {: .zh }

    \[
    2x^2-3x+1=(2x-1)(x-1).
    \]

    Posons \(h=x-\frac{1}{2}\). Alors \(2x-1=2h\), \(x-1=-\frac{1}{2}+h\), et
    {: .fr-exo }

    令 \(h=x-\frac{1}{2}\)。则 \(2x-1=2h\)，\(x-1=-\frac{1}{2}+h\)，且
    {: .zh }

    \[
    \tan(\pi x)=\tan\left(\frac{\pi}{2}+\pi h\right)=-\cot(\pi h)\sim-\frac{1}{\pi h}.
    \]

    Donc
    {: .fr-exo }

    因此
    {: .zh }

    \[
    (2x^2-3x+1)\tan(\pi x)
    =(2h)\left(-\frac{1}{2}+h\right)\left(-\frac{1}{\pi h}\right)\longrightarrow\frac{1}{\pi}.
    \]

    Ainsi,
    {: .fr-exo }

    于是
    {: .zh }

    \[
    \boxed{\lim_{x\to\frac{1}{2}}(2x^2-3x+1)\tan(\pi x)=\frac{1}{\pi}}.
    \]

    <strong>(c\)</strong> Au voisinage de \(0\),
    {: .fr-exo }

    <strong>(c\)</strong> 在 \(0\) 附近，
    {: .zh }

    \[
    \ln(\cos(cx))\sim-\frac{c^2x^2}{2}\qquad(c\neq0).
    \]

    Donc
    {: .fr-exo }

    因此
    {: .zh }

    \[
    \frac{\ln(\cos(ax))}{\ln(\cos(bx))}
    \sim\frac{-a^2x^2/2}{-b^2x^2/2}=\frac{a^2}{b^2}.
    \]

    Ainsi,
    {: .fr-exo }

    于是
    {: .zh }

    \[
    \boxed{\lim_{x\to0}\frac{\ln(\cos(ax))}{\ln(\cos(bx))}=\frac{a^2}{b^2}}.
    \]

    <strong>(d)</strong> Posons \(h=\frac{\pi}{2}-x\). Alors \(x=\frac{\pi}{2}-h\) et \(h\to0\). On a
    {: .fr-exo }

    <strong>(d)</strong> 令 \(h=\frac{\pi}{2}-x\)。则 \(x=\frac{\pi}{2}-h\) 且 \(h\to0\)。有
    {: .zh }

    \[
    \sin x=\cos h,
    \qquad
    \sin^2x=\cos^2h=1-\sin^2h=1-h^2+o(h^2).
    \]

    Donc
    {: .fr-exo }

    因此
    {: .zh }

    \[
    \ln(\sin^2x)=\ln(1-h^2+o(h^2))\sim-h^2.
    \]

    Ainsi,
    {: .fr-exo }

    于是
    {: .zh }

    \[
    \frac{\ln(\sin^2x)}{\left(\frac{\pi}{2}-x\right)^2}
    =\frac{\ln(\sin^2x)}{h^2}\longrightarrow-1.
    \]

    \[
    \boxed{\lim_{x\to\frac{\pi}{2}}\frac{\ln(\sin^2x)}{\left(\frac{\pi}{2}-x\right)^2}=-1}.
    \]

    <strong>(e)</strong> On a
    {: .fr-exo }

    <strong>(e)</strong> 有
    {: .zh }

    \[
    x\ln x\longrightarrow0\qquad(x\to0^+),
    \]

    et
    {: .fr-exo }

    且
    {: .zh }

    \[
    x^x=e^{x\ln x}=1+x\ln x+o(x\ln x).
    \]

    Donc
    {: .fr-exo }

    因此
    {: .zh }

    \[
    x^x-1\sim x\ln x.
    \]

    Par suite,
    {: .fr-exo }

    从而
    {: .zh }

    \[
    \frac{x\ln x}{x^x-1}\longrightarrow1.
    \]

    \[
    \boxed{\lim_{x\to0^+}\frac{x\ln x}{x^x-1}=1}.
    \]

### Exercice 5 <span class="heading-zh">练习 5</span>

<p class="exo-type">Équivalents　等价量</p>

Trouver un équivalent simple de \(f\) au voisinage de \(0\) :
{: .fr-exo }

求 \(f\) 在 \(0\) 附近的简单等价量：
{: .zh }

\[
\text{(a)}\ f:x\mapsto\sqrt[4]{16+x}-\sqrt[3]{8+x}
\qquad\qquad
\text{(b)}\ f:x\mapsto a^x-b^x\quad (a,b>0,\ a\neq b)
\]

\[
\text{(c)}\ f:x\mapsto\tan\frac{\pi}{2x+1}
\qquad\qquad
\text{(d)}\ f:x\mapsto\frac{1}{\sqrt{2+3x}}-\frac{1}{\sqrt{2-3x}}
\]

!!! sol ""

    <strong>Solution.</strong>
    {: .fr-exo }

    <strong>解.</strong>
    {: .zh }

    <strong>(a)</strong> On utilise
    {: .fr-exo }

    <strong>(a)</strong> 利用
    {: .zh }

    \[
    (1+u)^\alpha=1+\alpha u+o(u).
    \]

    Alors
    {: .fr-exo }

    则
    {: .zh }

    \[
    \sqrt[4]{16+x}=2\left(1+\frac{x}{16}\right)^{1/4}
    =2\left(1+\frac{x}{64}+o(x)\right),
    \]

    et
    {: .fr-exo }

    且
    {: .zh }

    \[
    \sqrt[3]{8+x}=2\left(1+\frac{x}{8}\right)^{1/3}
    =2\left(1+\frac{x}{24}+o(x)\right).
    \]

    Donc
    {: .fr-exo }

    因此
    {: .zh }

    \[
    f(x)=2\left(\frac{1}{64}-\frac{1}{24}\right)x+o(x)
    =-\frac{5}{96}x+o(x).
    \]

    Ainsi,
    {: .fr-exo }

    于是
    {: .zh }

    \[
    \boxed{f(x)\sim_{x\to0}-\frac{5}{96}x}.
    \]

    <strong>(b)</strong> On écrit
    {: .fr-exo }

    <strong>(b)</strong> 写成
    {: .zh }

    \[
    a^x-b^x=e^{x\ln a}-e^{x\ln b}\sim x(\ln a-\ln b)=x\ln\frac{a}{b}.
    \]

    Comme \(a\neq b\),
    {: .fr-exo }

    由于 \(a\neq b\)，
    {: .zh }

    \[
    \boxed{f(x)\sim_{x\to0}x\ln\frac{a}{b}}.
    \]

    <strong>(c\)</strong> On a
    {: .fr-exo }

    <strong>(c\)</strong> 有
    {: .zh }

    \[
    \frac{\pi}{2x+1}=\pi(1+2x)^{-1}=\pi(1-2x+o(x))=\pi-2\pi x+o(x).
    \]

    Donc
    {: .fr-exo }

    因此
    {: .zh }

    \[
    \tan\frac{\pi}{2x+1}=\tan(\pi-2\pi x+o(x))=\tan(-2\pi x+o(x))\sim-2\pi x.
    \]

    Ainsi,
    {: .fr-exo }

    于是
    {: .zh }

    \[
    \boxed{f(x)\sim_{x\to0}-2\pi x}.
    \]

    <strong>(d)</strong> On écrit
    {: .fr-exo }

    <strong>(d)</strong> 写成
    {: .zh }

    \[
    \frac{1}{\sqrt{2+3x}}
    =\frac{1}{\sqrt{2}}\left(1+\frac{3x}{2}\right)^{-1/2}
    =\frac{1}{\sqrt{2}}\left(1-\frac{3x}{4}+o(x)\right),
    \]

    et
    {: .fr-exo }

    且
    {: .zh }

    \[
    \frac{1}{\sqrt{2-3x}}
    =\frac{1}{\sqrt{2}}\left(1-\frac{3x}{2}\right)^{-1/2}
    =\frac{1}{\sqrt{2}}\left(1+\frac{3x}{4}+o(x)\right).
    \]

    Donc
    {: .fr-exo }

    因此
    {: .zh }

    \[
    f(x)=\frac{1}{\sqrt{2}}\left(1-\frac{3x}{4}-1-\frac{3x}{4}+o(x)\right)
    =-\frac{3x}{2\sqrt{2}}+o(x).
    \]

    Ainsi,
    {: .fr-exo }

    于是
    {: .zh }

    \[
    \boxed{f(x)\sim_{x\to0}-\frac{3x}{2\sqrt{2}}}.
    \]

### Exercice 6 <span class="heading-zh">练习 6</span>

<p class="exo-type">Majoration　放缩估计</p>

Calculer la limite suivante en justifiant votre réponse
{: .fr-exo }

计算下列极限并说明理由：
{: .zh }

\[
\lim_{x\to0^+}\left(2\sin\sqrt{x}+\sqrt{x}\sin\frac{1}{x}\right)^x
\]

!!! sol ""

    <strong>Solution.</strong> Posons, pour \(x>0\),
    {: .fr-exo }

    <strong>解.</strong> 对 \(x>0\)，令
    {: .zh }

    \[
    A(x)=2\sin\sqrt{x}+\sqrt{x}\sin\frac{1}{x}.
    \]

    On a
    {: .fr-exo }

    有
    {: .zh }

    \[
    A(x)=\sqrt{x}\left(2\frac{\sin\sqrt{x}}{\sqrt{x}}+\sin\frac{1}{x}\right).
    \]

    Or
    {: .fr-exo }

    而
    {: .zh }

    \[
    \frac{\sin\sqrt{x}}{\sqrt{x}}\longrightarrow1,
    \]

    et la fonction \(\sin(1/x)\) est bornée par \([-1,1]\). Pour \(x>0\) assez petit, \(\sin\sqrt{x}\geqslant\frac{3}{4}\sqrt{x}\), et comme de plus \(\sin\sqrt{x}\leqslant\sqrt{x}\), la quantité entre parenthèses est bornée par \(\left[\frac{1}{2},3\right]\). Plus précisément, pour \(x>0\) assez petit,
    {: .fr-exo }

    且函数 \(\sin(1/x)\) 被 \([-1,1]\) 界住。当 \(x>0\) 足够小时， \(\sin\sqrt{x}\geqslant\frac{3}{4}\sqrt{x}\)，且又有 \(\sin\sqrt{x}\leqslant\sqrt{x}\)，故括号中的量被 \(\left[\frac{1}{2},3\right]\) 界住。更精确地，当 \(x>0\) 足够小时，
    {: .zh }

    \[
    \frac{1}{2}\sqrt{x}\leqslant A(x)\leqslant3\sqrt{x}.
    \]

    On en déduit
    {: .fr-exo }

    由此推出
    {: .zh }

    \[
    \ln A(x)=\frac{1}{2}\ln x+o(\ln x).
    \]

    Donc
    {: .fr-exo }

    因此
    {: .zh }

    \[
    x\ln A(x)=\frac{x}{2}\ln x+o(x\ln x)\longrightarrow0,
    \]

    car \(x\ln x\to0\) quand \(x\to0^+\). Par continuité de l'exponentielle,
    {: .fr-exo }

    因为当 \(x\to0^+\) 时 \(x\ln x\to0\)。由指数函数的连续性，
    {: .zh }

    \[
    A(x)^x=e^{x\ln A(x)}\longrightarrow e^0=1.
    \]

    Ainsi,
    {: .fr-exo }

    于是
    {: .zh }

    \[
    \boxed{\lim_{x\to0^+}\left(2\sin\sqrt{x}+\sqrt{x}\sin\frac{1}{x}\right)^x=1}.
    \]

!!! warning "Vocabulaire clé&nbsp;&nbsp;重点词汇<br><span class='zh-title'>第二部分（Exercices supplémentaires）核心术语</span>"

    - <strong>se servir d'équivalents</strong>：利用等价量
    - <strong>périodicité</strong>：周期性
    - <strong>formule de factorisation</strong>：和差化积公式
    - <strong>encadrement</strong>：夹逼；上下界估计
    - <strong>théorème des gendarmes</strong>：夹逼定理
    - <strong>majoration</strong>：上界估计（放大）
    - <strong>minorer</strong>：给出下界
    - <strong>logarithme népérien</strong>：自然对数
    - <strong>fonction exponentielle</strong>：指数函数
    - <strong>élever à la puissance</strong>：乘幂
    - <strong>tendre vers</strong>：趋于
    - <strong>au voisinage de \(0^+\)</strong>：在 \(0^+\) 附近
    - <strong>on obtient</strong>：得到
    - <strong>justifier sa réponse</strong>：说明理由
