---
title: 第 4 章 函数的极限与连续性
comments: true
---

# 第 4 章　函数的极限与连续性

<div class="lecture-hero">
<p class="lecture-hero__fr">Chapitre n°4 — Limites de fonctions et continuité</p>
<p class="lecture-hero__meta">中法对照讲义 · 由 LaTeX 源文件渲染</p>
</div>

!!! info "阅读说明"

    每段先列法语原文；其下缩进、带深蓝竖条的小字号段落为中文翻译。<strong>加粗</strong>为关键词，括号内为中文释义。

## Objectifs <span class="heading-zh">学习目标</span>

1. Calculer des limites de fonctions.

    计算函数的极限。
    {: .zh }

1. Étudier la continuité de fonctions.

    研究函数的连续性。
    {: .zh }

1. Utiliser la continuité.

    运用连续性。
    {: .zh }

## Notations <span class="heading-zh">记号</span>

Dans ce chapitre, on considère des fonctions réelles d'une variable réelle, c'est-à-dire des fonctions \(f\) définies sur une partie \(\mathscr{D} \subset \mathbb{R}\) qui à tout nombre réel \(x \in \mathscr{D}\) associent son image \(f(x) \in \mathbb{R}\). On note \(f : \mathscr{D} \to \mathbb{R}, x \mapsto f(x)\).

本章考虑实变量的实值函数（fonctions réelles d'une variable réelle），即定义在某个子集 \(\mathscr{D} \subset \mathbb{R}\) 上的函数 \(f\)，它把每个实数 \(x \in \mathscr{D}\) 对应到它的<strong>像</strong>（image）\(f(x) \in \mathbb{R}\)。记作 \(f : \mathscr{D} \to \mathbb{R},\ x \mapsto f(x)\)。
{: .zh }

On rappelle qu'on note \(\overline{\mathbb{R}} = \mathbb{R} \cup \{-\infty, +\infty\}\) la <strong>droite réelle achevée</strong>.

回忆：记 \(\overline{\mathbb{R}} = \mathbb{R} \cup \{-\infty, +\infty\}\) 为<strong>扩充实直线</strong>（droite réelle achevée）。
{: .zh }

## 1　Limites de fonctions <span class="heading-zh">函数的极限</span>

!!! success "Définition 1.1 : limite en \(+\infty\)<br><span class='zh-title'>定义 1.1：\(+\infty\) 处的极限（limite en \(+\infty\)）</span>"

    Soit \(f : \mathscr{D} \to \mathbb{R}\) une fonction définie au <strong>voisinage</strong> de \(+\infty\), c'est-à-dire telle que :

    设 \(f : \mathscr{D} \to \mathbb{R}\) 是定义在 \(+\infty\) 的<strong>邻域</strong>（voisinage）上的函数，即满足：
    {: .zh }

    \[
    \exists b \in \mathbb{R},\ ]b, +\infty[\, \subset \mathscr{D}.
    \]

    - On dit que \(f(x)\) <strong>tend vers</strong> \(\ell \in \mathbb{R}\) <strong>quand</strong> \(x\) <strong>tend vers</strong> \(+\infty\) lorsque :

        若<strong>当</strong> \(x\) <strong>趋于</strong>（tendre vers）\(+\infty\) <strong>时</strong> \(f(x)\) <strong>趋于</strong> \(\ell \in \mathbb{R}\)，具体地说即：
        {: .zh }

        \[
        \forall \varepsilon > 0,\ \exists B \in \mathbb{R},\ \forall x \in \mathscr{D},\ x > B \implies |f(x) - \ell| < \varepsilon.
        \]

        Dans ce cas, \(\ell\) est unique. On l'appelle la <strong>limite</strong> de \(f(x)\) quand \(x \to +\infty\), et on note \(\lim\limits_{x\to+\infty} f(x) = \ell\).

        此时 \(\ell\) 唯一，称为 \(f(x)\) 当 \(x \to +\infty\) 时的<strong>极限</strong>（limite），并记 \(\lim\limits_{x\to+\infty} f(x) = \ell\)。
        {: .zh }

    - On dit que \(f(x)\) <strong>tend vers</strong> \(+\infty\) <strong>quand</strong> \(x\) <strong>tend vers</strong> \(+\infty\) lorsque :

        若<strong>当</strong> \(x\) <strong>趋于</strong> \(+\infty\) <strong>时</strong> \(f(x)\) <strong>趋于</strong> \(+\infty\)，具体地说即：
        {: .zh }

        \[
        \forall A \in \mathbb{R},\ \exists B \in \mathbb{R},\ \forall x \in \mathscr{D},\ x > B \implies f(x) > A.
        \]

        Dans ce cas, on note \(\lim\limits_{x\to+\infty} f(x) = +\infty\).

        此时记 \(\lim\limits_{x\to+\infty} f(x) = +\infty\)。
        {: .zh }

    - On dit que \(f(x)\) <strong>tend vers</strong> \(-\infty\) <strong>quand</strong> \(x\) <strong>tend vers</strong> \(+\infty\) lorsque \(\lim\limits_{x\to+\infty} -f(x) = +\infty\). Dans ce cas, on note \(\lim\limits_{x\to+\infty} f(x) = -\infty\).

        若当 \(x\) 趋于 \(+\infty\) 时 \(-f(x)\) 趋于 \(+\infty\)，则称当 \(x\) 趋于 \(+\infty\) 时 \(f(x)\) <strong>趋于</strong> \(-\infty\)。此时记 \(\lim\limits_{x\to+\infty} f(x) = -\infty\)。
        {: .zh }

    Dans chacun de ces trois cas, on dit que \(f\) <strong>admet une limite</strong> en \(+\infty\).

    以上三种情形都称 \(f\) 在 \(+\infty\) 处<strong>有极限</strong>（admettre une limite）。
    {: .zh }

!!! warning "Remarque<br><span class='zh-title'>注（Remarque）</span>"

    On reconnaît une définition similaire à celles des limites de suites réelles. En particulier, on retrouve qu'en général, \(B\) dépend de \(\varepsilon\) ou de \(A\).

    可以看出，这与实数列极限的定义相似。特别地，一般说来 \(B\) 依赖于 \(\varepsilon\) 或 \(A\)。
    {: .zh }

!!! info "Exemple 1.2<br><span class='zh-title'>例 1.2</span>"

    - Soit \(\varepsilon > 0\). On a :

        设 \(\varepsilon > 0\)，有：
        {: .zh }

        \[
        \forall x \in \mathbb{R}_+^* \setminus \{1\},\quad
        \left|\frac{2}{\ln(x)}\right| < \varepsilon
        \iff x \in \left]0, e^{-2/\varepsilon}\right[ \cup \left]e^{2/\varepsilon}, +\infty\right[.
        \]

        Ainsi, en posant \(B = e^{2/\varepsilon}\), on a montré que \(\lim\limits_{x\to+\infty} \dfrac{2}{\ln(x)} = 0\).

        于是，取 \(B = e^{2/\varepsilon}\)，便证明了 \(\lim\limits_{x\to+\infty} \frac{2}{\ln(x)} = 0\)。
        {: .zh }

    - Soit \(A \in \mathbb{R}\). On a :

        设 \(A \in \mathbb{R}\)，有：
        {: .zh }

        \[
        \forall x \in \mathbb{R}_+,\quad 1 + \sqrt{x} > A
        \iff
        \begin{cases}
        x \geqslant 0 & \text{si } A < 1\\
        x > (A-1)^2 & \text{si } A \geqslant 1
        \end{cases}.
        \]

        Ainsi, en posant \(B = (A-1)^2\), on a montré que \(\lim\limits_{x\to+\infty} 1 + \sqrt{x} = +\infty\).

        于是，取 \(B = (A-1)^2\)，便证明了 \(\lim\limits_{x\to+\infty} 1 + \sqrt{x} = +\infty\)。
        {: .zh }

    - \(x \mapsto \cos(x)\) n'admet pas de limite en \(+\infty\) (voir l'exemple 2.2).

        \(x \mapsto \cos(x)\) 在 \(+\infty\) 处没有极限（见例 2.2）。
        {: .zh }

!!! success "Définition 1.3 : limite en \(-\infty\)<br><span class='zh-title'>定义 1.3：\(-\infty\) 处的极限（limite en \(-\infty\)）</span>"

    Soit \(f : \mathscr{D} \to \mathbb{R}\) une fonction définie au <strong>voisinage</strong> de \(-\infty\), c'est-à-dire telle que :

    设 \(f : \mathscr{D} \to \mathbb{R}\) 是定义在 \(-\infty\) 的<strong>邻域</strong>上的函数，即满足：
    {: .zh }

    \[
    \exists b \in \mathbb{R},\ ]-\infty, b[\, \subset \mathscr{D}.
    \]

    On dit que \(f\) <strong>admet une limite</strong> en \(-\infty\) lorsque \(x \mapsto f(-x)\) admet une limite en \(+\infty\). Dans ce cas, on note :

    若 \(x \mapsto f(-x)\) 在 \(+\infty\) 处有极限，则称 \(f\) 在 \(-\infty\) 处<strong>有极限</strong>。此时记：
    {: .zh }

    \[
    \lim_{x\to-\infty} f(x) = \lim_{x\to+\infty} f(-x) \in \overline{\mathbb{R}}.
    \]

!!! success "Définition 1.4 : limites à droite et à gauche<br><span class='zh-title'>定义 1.4：右极限与左极限（limites à droite et à gauche）</span>"

    Soient \(a \in \mathbb{R}\) et \(f : \mathscr{D} \to \mathbb{R}\) une fonction définie au <strong>voisinage à droite</strong> de \(a\), c'est-à-dire telle que :

    设 \(a \in \mathbb{R}\)，\(f : \mathscr{D} \to \mathbb{R}\) 是定义在 \(a\) 的<strong>右邻域</strong>（voisinage à droite）上的函数，即满足：
    {: .zh }

    \[
    \exists b > a,\ ]a, b[\, \subset \mathscr{D}.
    \]

    - On dit que \(f(x)\) <strong>tend vers</strong> \(\ell \in \mathbb{R}\) <strong>quand</strong> \(x\) <strong>tend vers</strong> \(a^+\) lorsque :

        若<strong>当</strong> \(x\) <strong>趋于</strong> \(a^+\) <strong>时</strong> \(f(x)\) <strong>趋于</strong> \(\ell \in \mathbb{R}\)，即：
        {: .zh }

        \[
        \forall \varepsilon > 0,\ \exists \eta > 0,\ \forall x \in \mathscr{D},\ a < x < a + \eta \implies |f(x) - \ell| < \varepsilon.
        \]

        Dans ce cas, \(\ell\) est unique. On l'appelle la <strong>limite</strong> de \(f(x)\) quand \(x \to a^+\), et on note \(\lim\limits_{x\to a^+} f(x) = \ell\).

        此时 \(\ell\) 唯一，称为 \(f(x)\) 当 \(x \to a^+\) 时的<strong>极限</strong>，并记 \(\lim\limits_{x\to a^+} f(x) = \ell\)。
        {: .zh }

    - On dit que \(f(x)\) <strong>tend vers</strong> \(+\infty\) <strong>quand</strong> \(x\) <strong>tend vers</strong> \(a^+\) lorsque :

        若<strong>当</strong> \(x\) <strong>趋于</strong> \(a^+\) <strong>时</strong> \(f(x)\) <strong>趋于</strong> \(+\infty\)，即：
        {: .zh }

        \[
        \forall A \in \mathbb{R},\ \exists \eta > 0,\ \forall x \in \mathscr{D},\ a < x < a + \eta \implies f(x) > A.
        \]

        Dans ce cas, on note \(\lim\limits_{x\to a^+} f(x) = +\infty\).

        此时记 \(\lim\limits_{x\to a^+} f(x) = +\infty\)。
        {: .zh }

    - On dit que \(f(x)\) <strong>tend vers</strong> \(-\infty\) <strong>quand</strong> \(x\) <strong>tend vers</strong> \(a^+\) lorsque \(\lim\limits_{x\to a^+} -f(x) = +\infty\). Dans ce cas, on note \(\lim\limits_{x\to a^+} f(x) = -\infty\).

        若当 \(x\) 趋于 \(a^+\) 时 \(-f(x)\) 趋于 \(+\infty\)，则称当 \(x\) 趋于 \(a^+\) 时 \(f(x)\) <strong>趋于</strong> \(-\infty\)。此时记 \(\lim\limits_{x\to a^+} f(x) = -\infty\)。
        {: .zh }

    Dans chacun de ces trois cas, on dit que \(f\) <strong>admet une limite à droite</strong> de \(a\).

    以上三种情形都称 \(f\) 在 \(a\) 的右侧<strong>有极限</strong>（admettre une limite à droite）。
    {: .zh }

    De même, si \(f : \mathscr{D} \to \mathbb{R}\) est définie au <strong>voisinage à gauche</strong> de \(a\), c'est-à-dire :

    同样，若 \(f : \mathscr{D} \to \mathbb{R}\) 定义在 \(a\) 的<strong>左邻域</strong>（voisinage à gauche）上，即：
    {: .zh }

    \[
    \exists b < a,\ ]b, a[\, \subset \mathscr{D}
    \]

    alors on définit la <strong>limite à gauche</strong> de \(a\) par :

    则 \(a\) 处的<strong>左极限</strong>（limite à gauche）定义为：
    {: .zh }

    - \(\lim\limits_{x\to a^-} f(x) = \ell \in \mathbb{R}\) lorsque \(\forall \varepsilon > 0,\ \exists \eta > 0,\ \forall x \in \mathscr{D},\ a - \eta < x < a \implies |f(x) - \ell| < \varepsilon\),

        当 \(\forall \varepsilon > 0,\ \exists \eta > 0,\ \forall x \in \mathscr{D},\ a - \eta < x < a \implies |f(x) - \ell| < \varepsilon\) 时 \(\lim\limits_{x\to a^-} f(x) = \ell \in \mathbb{R}\)，
        {: .zh }

    - \(\lim\limits_{x\to a^-} f(x) = +\infty\) lorsque \(\forall A \in \mathbb{R},\ \exists \eta > 0,\ \forall x \in \mathscr{D},\ a - \eta < x < a \implies f(x) > A\),

        当 \(\forall A \in \mathbb{R},\ \exists \eta > 0,\ \forall x \in \mathscr{D},\ a - \eta < x < a \implies f(x) > A\) 时 \(\lim\limits_{x\to a^-} f(x) = +\infty\)，
        {: .zh }

    - \(\lim\limits_{x\to a^-} f(x) = -\infty\) lorsque \(\lim\limits_{x\to a^-} -f(x) = +\infty\).

        当 \(\lim\limits_{x\to a^-} -f(x) = +\infty\) 时 \(\lim\limits_{x\to a^-} f(x) = -\infty\)。
        {: .zh }

!!! success "Définition 1.5 : limite en \(a \notin \mathscr{D}\)<br><span class='zh-title'>定义 1.5：\(a \notin \mathscr{D}\) 处的极限</span>"

    Soit \(f : \mathscr{D} \to \mathbb{R}\) une fonction définie au voisinage à gauche et à droite de \(a \in \mathbb{R} \setminus \mathscr{D}\), c'est-à-dire telle que :

    设 \(f : \mathscr{D} \to \mathbb{R}\) 是定义在 \(a \in \mathbb{R} \setminus \mathscr{D}\) 的左右两侧邻域上的函数，即满足：
    {: .zh }

    \[
    \exists b < a < c,\ ]b, a[\, \cup\, ]a, c[\, \subset \mathscr{D}.
    \]

    On dit que \(f\) <strong>admet une limite</strong> en \(a\) lorsque les limites de \(f\) à droite et à gauche de \(a\) existent et sont égales. Dans ce cas, on note :

    若 \(f\) 在 \(a\) 的右极限与左极限都存在且相等，则称 \(f\) 在 \(a\) 处<strong>有极限</strong>。此时记：
    {: .zh }

    \[
    \lim_{x\to a} f(x) = \lim_{x\to a^+} f(x) = \lim_{x\to a^-} f(x) \in \overline{\mathbb{R}}.
    \]

!!! info "Exemple 1.6<br><span class='zh-title'>例 1.6</span>"

    - \(x \mapsto \dfrac{1}{x}\) n'admet pas de limite en \(0\) car \(\lim\limits_{x\to 0^-} \dfrac{1}{x} = -\infty \neq +\infty = \lim\limits_{x\to 0^+} \dfrac{1}{x}\),

        \(x \mapsto \frac{1}{x}\) 在 \(0\) 处没有极限，因为 \(\lim\limits_{x\to 0^-} \frac{1}{x} = -\infty \neq +\infty = \lim\limits_{x\to 0^+} \frac{1}{x}\)，
        {: .zh }

    - \(\lim\limits_{x\to 0} \dfrac{1}{x^2} = +\infty\),

        \(\lim\limits_{x\to 0} \frac{1}{x^2} = +\infty\)，
        {: .zh }

    - \(\lim\limits_{x\to 0} \dfrac{\sin(x)}{x} = 1\),

        \(\lim\limits_{x\to 0} \frac{\sin(x)}{x} = 1\)，
        {: .zh }

    - \(\lim\limits_{x\to 1} \dfrac{x^2 - 1}{x - 1} = 2\) car \(\forall x \in \mathbb{R} \setminus \{1\},\ \dfrac{x^2 - 1}{x - 1} = \dfrac{(x-1)(x+1)}{x-1} = x + 1\).

        \(\lim\limits_{x\to 1} \frac{x^2 - 1}{x - 1} = 2\)，因为对一切 \(x \in \mathbb{R} \setminus \{1\}\)，\(\frac{x^2 - 1}{x - 1} = \frac{(x-1)(x+1)}{x-1} = x + 1\)。
        {: .zh }

!!! warning "Remarque<br><span class='zh-title'>注（Remarque）</span>"

    Si \(f : \mathscr{D} \to \mathbb{R}\) admet une limite à droite de \(a \in \mathbb{R} \setminus \mathscr{D}\) et n'est pas définie au voisinage à gauche de \(a\), alors on note simplement \(\lim\limits_{x\to a} f(x) = \lim\limits_{x\to a^+} f(x)\). De même, on note simplement \(\lim\limits_{x\to a} f(x) = \lim\limits_{x\to a^-} f(x)\) lorsque \(f\) admet une limite à gauche de \(a\) et n'est pas définie au voisinage à droite de \(a\).

    若 \(f\) 在 \(a \in \mathbb{R} \setminus \mathscr{D}\) 的右侧有极限、而在 \(a\) 的左邻域上没有定义，就简记 \(\lim\limits_{x\to a} f(x) = \lim\limits_{x\to a^+} f(x)\)。同样，若 \(f\) 在 \(a\) 的左侧有极限、而在 \(a\) 的右邻域上没有定义，就简记 \(\lim\limits_{x\to a} f(x) = \lim\limits_{x\to a^-} f(x)\)。
    {: .zh }

!!! info "Exemple 1.7<br><span class='zh-title'>例 1.7</span>"

    - \(x \mapsto e^{-1/\sqrt{x}}\) est définie sur \(]0, +\infty[\) et \(\lim\limits_{x\to 0} e^{-1/\sqrt{x}} = \lim\limits_{x\to 0^+} e^{-1/\sqrt{x}} = 0\).

        \(x \mapsto e^{-1/\sqrt{x}}\) 定义在 \(]0, +\infty[\) 上，且 \(\lim\limits_{x\to 0} e^{-1/\sqrt{x}} = \lim\limits_{x\to 0^+} e^{-1/\sqrt{x}} = 0\)。
        {: .zh }

    - \(x \mapsto \ln\left(\dfrac{1-x}{1+x}\right)\) est définie sur \(]-1, 1[\), \(\lim\limits_{x\to -1} \ln\left(\dfrac{1-x}{1+x}\right) = \lim\limits_{x\to -1^+} \ln\left(\dfrac{1-x}{1+x}\right) = +\infty\) et \(\lim\limits_{x\to 1} \ln\left(\dfrac{1-x}{1+x}\right) = \lim\limits_{x\to 1^-} \ln\left(\dfrac{1-x}{1+x}\right) = -\infty\).

        \(x \mapsto \ln\left(\frac{1-x}{1+x}\right)\) 定义在 \(]-1, 1[\) 上，\(\lim\limits_{x\to -1} \ln\left(\frac{1-x}{1+x}\right) = \lim\limits_{x\to -1^+} \ln\left(\frac{1-x}{1+x}\right) = +\infty\)，且 \(\lim\limits_{x\to 1} \ln\left(\frac{1-x}{1+x}\right) = \lim\limits_{x\to 1^-} \ln\left(\frac{1-x}{1+x}\right) = -\infty\)。
        {: .zh }

!!! warning "Important<br><span class='zh-title'>要点（Important）</span>"

    Dans le cas où \(f : \mathscr{D} \to \mathbb{R}\) admet une limite en \(a \in \mathscr{D}\), on dit que \(f\) est <strong>continue</strong> en \(a\). Ce cas sera traité dans la section 4.

    若 \(f : \mathscr{D} \to \mathbb{R}\) 在 \(a \in \mathscr{D}\) 处有极限，则称 \(f\) 在 \(a\) 处<strong>连续</strong>（continue）。这一情形将在第 4 节讨论。
    {: .zh }

!!! warning "Vocabulaire clé<br><span class='zh-title'>第 1 节核心术语</span>"

    - <strong>limite en \(+\infty\) / en \(-\infty\)</strong>：\(+\infty\) / \(-\infty\) 处的极限
    - <strong>voisinage de \(+\infty\)</strong>：\(+\infty\) 的邻域
    - <strong>tendre vers</strong>：趋于
    - <strong>admettre une limite</strong>：有极限
    - <strong>limite à droite / à gauche</strong>：右极限 / 左极限
    - <strong>voisinage à droite / à gauche</strong>：右邻域 / 左邻域
    - <strong>droite réelle achevée \(\overline{\mathbb{R}}\)</strong>：扩充实直线 \(\overline{\mathbb{R}}\)
    - <strong>définie au voisinage de \(a\)</strong>：在 \(a\) 的邻域上有定义
    - <strong>être unique</strong>：唯一
    - <strong>on note \(\lim\limits_{x\to a} f(x) = \ell\)</strong>：记 \(\lim\limits_{x\to a} f(x) = \ell\)
    - <strong>on reconnaît une définition similaire</strong>：可以看出定义类似
    - <strong>en posant \(B = \dots\)</strong>：取 \(B = \dots\)
    - <strong>on a montré que \(\dots\)</strong>：于是证明了……
    - <strong>voir l'exemple 2.2</strong>：见例 2.2

## 2　Propriétés des limites <span class="heading-zh">极限的性质</span>

!!! danger "Théorème 2.1 : caractérisation séquentielle des limites de fonctions<br><span class='zh-title'>定理 2.1：函数极限的序列刻画（caractérisation séquentielle）</span>"

    Soient \(f : \mathscr{D} \to \mathbb{R}\) et \(a \in \overline{\mathbb{R}}\). \(f\) admet une limite en \(a\) égale à \(\ell \in \overline{\mathbb{R}}\) si et seulement si, pour toute suite réelle \((a_n)\) dont les termes appartiennent à \(\mathscr{D}\) et qui tend vers \(a\), la suite \((f(a_n))\) tend vers \(\ell\) :

    设 \(f : \mathscr{D} \to \mathbb{R}\)，\(a \in \overline{\mathbb{R}}\)。\(f\) 在 \(a\) 处有极限 \(\ell \in \overline{\mathbb{R}}\)，当且仅当：对任意各项属于 \(\mathscr{D}\) 且趋于 \(a\) 的实数列 \((a_n)\)，数列 \((f(a_n))\) 都趋于 \(\ell\)：
    {: .zh }

    \[
    \lim_{x\to a} f(x) = \ell
    \iff
    \left(\forall (a_n) \in \mathscr{D}^{\mathbb{N}},\ \lim_{n\to+\infty} a_n = a \implies \lim_{n\to+\infty} f(a_n) = \ell\right).
    \]

!!! warning "Remarque<br><span class='zh-title'>注（Remarque）</span>"

    Ce théorème est en particulier très pratique pour justifier qu'une fonction n'admet pas de limite.

    这个定理尤其便于用来论证某个函数没有极限。
    {: .zh }

!!! info "Exemple 2.2<br><span class='zh-title'>例 2.2</span>"

    On a \(\lim\limits_{n\to+\infty} 2n\pi = \lim\limits_{n\to+\infty} (2n+1)\pi = +\infty\), mais :

    有 \(\lim\limits_{n\to+\infty} 2n\pi = \lim\limits_{n\to+\infty} (2n+1)\pi = +\infty\)，但是：
    {: .zh }

    \[
    \lim_{n\to+\infty} \cos(2n\pi) = 1 \neq -1 = \lim_{n\to+\infty} \cos((2n+1)\pi).
    \]

    D'après la caractérisation séquentielle des limites, on en déduit que la fonction \(x \mapsto \cos(x)\) n'admet pas de limite en \(+\infty\).

    由极限的序列刻画推出，函数 \(x \mapsto \cos(x)\) 在 \(+\infty\) 处没有极限。
    {: .zh }

!!! danger "Lemme 2.3<br><span class='zh-title'>引理 2.3</span>"

    Soient \(f : \mathscr{D} \to \mathbb{R}\) et \(a \in \overline{\mathbb{R}}\) tels que \(f\) admet une limite en \(a\). Soit \(V\) un voisinage de \(\ell = \lim\limits_{x\to a} f(x) \in \overline{\mathbb{R}}\), c'est-à-dire de la forme \(V = ]b, c[\, \ni \ell\) si \(\ell \in \mathbb{R}\), \(V = ]b, +\infty[\) si \(\ell = +\infty\) ou \(V = ]-\infty, b[\) si \(\ell = -\infty\). Alors \(V\) contient toutes les valeurs de \(f\) au voisinage de \(a\) :

    设 \(f : \mathscr{D} \to \mathbb{R}\) 与 \(a \in \overline{\mathbb{R}}\) 使得 \(f\) 在 \(a\) 处有极限。设 \(V\) 是 \(\ell = \lim\limits_{x\to a} f(x) \in \overline{\mathbb{R}}\) 的一个邻域，即：当 \(\ell \in \mathbb{R}\) 时 \(V = ]b, c[\, \ni \ell\)，当 \(\ell = +\infty\) 时 \(V = ]b, +\infty[\)，当 \(\ell = -\infty\) 时 \(V = ]-\infty, b[\)。那么 \(V\) 包含 \(f\) 在 \(a\) 的邻域内的全部取值：
    {: .zh }

    - si \(a = +\infty\), alors \(\exists A \in \mathbb{R},\ \forall x \in \mathscr{D},\ x > A \implies f(x) \in V\),

        若 \(a = +\infty\)，则存在 \(A \in \mathbb{R}\)，使一切 \(x \in \mathscr{D}\) 只要 \(x > A\) 就有 \(f(x) \in V\)，
        {: .zh }

    - si \(a = -\infty\), alors \(\exists A \in \mathbb{R},\ \forall x \in \mathscr{D},\ x < A \implies f(x) \in V\),

        若 \(a = -\infty\)，则存在 \(A \in \mathbb{R}\)，使一切 \(x \in \mathscr{D}\) 只要 \(x < A\) 就有 \(f(x) \in V\)，
        {: .zh }

    - si \(a \in \mathbb{R}\), alors \(\exists \varepsilon > 0,\ \forall x \in \mathscr{D},\ |x - a| < \varepsilon \implies f(x) \in V\).

        若 \(a \in \mathbb{R}\)，则存在 \(\varepsilon > 0\)，使一切 \(x \in \mathscr{D}\) 只要 \(|x - a| < \varepsilon\) 就有 \(f(x) \in V\)。
        {: .zh }

!!! danger "Propriété 2.4<br><span class='zh-title'>性质 2.4</span>"

    Soient \(f : \mathscr{D} \to \mathbb{R}\) et \(a \in \overline{\mathbb{R}}\) tels que \(f\) admet une limite en \(a\). Si \(\lim\limits_{x\to a} f(x) > 0\), alors \(f\) est strictement positive au voisinage de \(a\).

    设 \(f : \mathscr{D} \to \mathbb{R}\) 与 \(a \in \overline{\mathbb{R}}\) 使得 \(f\) 在 \(a\) 处有极限。若 \(\lim\limits_{x\to a} f(x) > 0\)，则 \(f\) 在 \(a\) 的某邻域内严格为正。
    {: .zh }

!!! danger "Propriété 2.5 : opérations avec les limites<br><span class='zh-title'>性质 2.5：极限的运算（opérations avec les limites）</span>"

    Les opérations (addition, multiplication, division) avec les limites de fonctions sont les mêmes que les opérations avec les limites de suites.

    函数极限的运算（加法、乘法、除法）与数列极限的运算相同。
    {: .zh }

!!! danger "Propriété 2.6 : composition de limites<br><span class='zh-title'>性质 2.6：极限的复合（composition de limites）</span>"

    Soient \(f : \mathscr{D}_f \to \mathscr{D}_g\), \(g : \mathscr{D}_g \to \mathbb{R}\) et \(a \in \overline{\mathbb{R}}\) tels que \(b = \lim\limits_{x\to a} f(x)\) et \(\ell = \lim\limits_{x\to b} g(x)\) existent dans \(\overline{\mathbb{R}}\). Alors \(\lim\limits_{x\to a} g(f(x)) = \ell\).

    设 \(f : \mathscr{D}_f \to \mathscr{D}_g\)，\(g : \mathscr{D}_g \to \mathbb{R}\)，\(a \in \overline{\mathbb{R}}\)，且 \(b = \lim\limits_{x\to a} f(x)\) 与 \(\ell = \lim\limits_{x\to b} g(x)\) 在 \(\overline{\mathbb{R}}\) 中存在。则 \(\lim\limits_{x\to a} g(f(x)) = \ell\)。
    {: .zh }

!!! info "Exemple 2.7<br><span class='zh-title'>例 2.7</span>"

    Pour tout \(t \in \mathbb{R}\), \(\lim\limits_{x\to 0} (1+tx)^{1/x} = \lim\limits_{x\to 0} e^{\ln(1+tx)/x} = e^t\) car \(\lim\limits_{h\to 0} \dfrac{\ln(1+h)}{h} = 1\).

    对任意 \(t \in \mathbb{R}\)，\(\lim\limits_{x\to 0} (1+tx)^{1/x} = \lim\limits_{x\to 0} e^{\ln(1+tx)/x} = e^t\)，因为 \(\lim\limits_{h\to 0} \frac{\ln(1+h)}{h} = 1\)。
    {: .zh }

!!! danger "Propriété 2.8 : comparaison de limites<br><span class='zh-title'>性质 2.8：极限的比较（comparaison de limites）</span>"

    Soient \(f : \mathscr{D}_f \to \mathbb{R}\), \(g : \mathscr{D}_g \to \mathbb{R}\) et \(a \in \overline{\mathbb{R}}\) tels que \(f\) et \(g\) admettent une limite en \(a\). Si \(f \leqslant g\) au voisinage de \(a\), alors \(\lim\limits_{x\to a} f(x) \leqslant \lim\limits_{x\to a} g(x)\).

    设 \(f : \mathscr{D}_f \to \mathbb{R}\)，\(g : \mathscr{D}_g \to \mathbb{R}\)，\(a \in \overline{\mathbb{R}}\)，且 \(f\) 与 \(g\) 在 \(a\) 处都有极限。若在 \(a\) 的邻域内 \(f \leqslant g\)，则 \(\lim\limits_{x\to a} f(x) \leqslant \lim\limits_{x\to a} g(x)\)。
    {: .zh }

!!! warning "Attention<br><span class='zh-title'>注意（Attention）</span>"

    Comme pour les suites :

    与数列情形一样：
    {: .zh }

    - cette propriété ne permet pas de justifier l'existence des limites,

        该性质不能用来证明极限的存在性，
        {: .zh }

    - en général, cette propriété est fausse pour les inégalités strictes.

        一般而言，该性质对严格不等式不成立。
        {: .zh }

!!! danger "Théorème 2.9 : théorème de limite par encadrement<br><span class='zh-title'>定理 2.9：夹逼极限定理（limite par encadrement）</span>"

    Soient \(f : \mathscr{D}_f \to \mathbb{R}\), \(g : \mathscr{D}_g \to \mathbb{R}\), \(h : \mathscr{D}_h \to \mathbb{R}\) et \(a \in \overline{\mathbb{R}}\) tels que \(f \leqslant g \leqslant h\) au voisinage de \(a\). Si \(f\) et \(h\) admettent une limite en \(a\) égale à \(\ell \in \mathbb{R}\), alors \(g\) admet aussi une limite en \(a\) égale à \(\ell\).

    设 \(f : \mathscr{D}_f \to \mathbb{R}\)，\(g : \mathscr{D}_g \to \mathbb{R}\)，\(h : \mathscr{D}_h \to \mathbb{R}\) 与 \(a \in \overline{\mathbb{R}}\)，使得在 \(a\) 的邻域内 \(f \leqslant g \leqslant h\)。若 \(f\) 与 \(h\) 在 \(a\) 处有相同的极限 \(\ell \in \mathbb{R}\)，则 \(g\) 在 \(a\) 处也有极限，且等于 \(\ell\)。
    {: .zh }

!!! danger "Théorème 2.10 : théorème de limite par comparaison<br><span class='zh-title'>定理 2.10：比较极限定理（limite par comparaison）</span>"

    Soient \(f : \mathscr{D}_f \to \mathbb{R}\), \(g : \mathscr{D}_g \to \mathbb{R}\) et \(a \in \overline{\mathbb{R}}\) tels que \(f \leqslant g\) au voisinage de \(a\).

    设 \(f : \mathscr{D}_f \to \mathbb{R}\)，\(g : \mathscr{D}_g \to \mathbb{R}\) 与 \(a \in \overline{\mathbb{R}}\)，使得在 \(a\) 的邻域内 \(f \leqslant g\)。
    {: .zh }

    - Si \(\lim\limits_{x\to a} f(x) = +\infty\), alors \(\lim\limits_{x\to a} g(x) = +\infty\).

        若 \(\lim\limits_{x\to a} f(x) = +\infty\)，则 \(\lim\limits_{x\to a} g(x) = +\infty\)。
        {: .zh }

    - Si \(\lim\limits_{x\to a} g(x) = -\infty\), alors \(\lim\limits_{x\to a} f(x) = -\infty\).

        若 \(\lim\limits_{x\to a} g(x) = -\infty\)，则 \(\lim\limits_{x\to a} f(x) = -\infty\)。
        {: .zh }

!!! danger "Corollaire 2.11<br><span class='zh-title'>推论 2.11</span>"

    Si \(f(x)\) tend vers \(0\) quand \(x \to a \in \overline{\mathbb{R}}\) et \(g\) est une fonction bornée au voisinage de \(a\), alors \(\lim\limits_{x\to a} f(x)g(x) = 0\).

    若当 \(x \to a \in \overline{\mathbb{R}}\) 时 \(f(x)\) 趋于 \(0\)，且 \(g\) 是 \(a\) 的邻域内的<strong>有界函数</strong>（fonction bornée），则 \(\lim\limits_{x\to a} f(x)g(x) = 0\)。
    {: .zh }

!!! info "Exemple 2.12<br><span class='zh-title'>例 2.12</span>"

    \[
    \lim_{x\to 0}\ \underbrace{x}_{\to 0}\ \underbrace{\cos\left(\frac{1}{x}\right)}_{\in [-1,1]} = 0.
    \]

    这一极限为 \(0\)：\(x\) 趋于 \(0\)，而 \(\cos\frac{1}{x}\) 的取值落在 \([-1,1]\) 内，无穷小量乘以有界量，极限仍为 \(0\)。
    {: .zh }

!!! danger "Théorème 2.13 : théorème de limite monotone<br><span class='zh-title'>定理 2.13：单调极限定理（limite monotone）</span>"

    Soit \(a \in \overline{\mathbb{R}}\) et \(b \in \overline{\mathbb{R}}\) tels que \(a < b\).

    设 \(a \in \overline{\mathbb{R}}\) 与 \(b \in \overline{\mathbb{R}}\)，且 \(a < b\)。
    {: .zh }

    - Soit \(f :\, ]a, b[\, \to \mathbb{R}\) une fonction croissante sur \(]a, b[\).

        设 \(f :\, ]a, b[\, \to \mathbb{R}\) 是 \(]a, b[\) 上的<strong>递增</strong>（croissante）函数。
        {: .zh }

        - Si \(f\) est majorée, alors \(f\) admet une limite finie en \(b\) : \(\lim\limits_{x\to b^-} f(x) \in \mathbb{R}\).

            若 \(f\) <strong>有上界</strong>（majorée），则 \(f\) 在 \(b\) 处有有限极限：\(\lim\limits_{x\to b^-} f(x) \in \mathbb{R}\)。
            {: .zh }

        - Si \(f\) n'est pas majorée, alors \(\lim\limits_{x\to b^-} f(x) = +\infty\).

            若 \(f\) 无上界，则 \(\lim\limits_{x\to b^-} f(x) = +\infty\)。
            {: .zh }

        - Si \(f\) est minorée, alors \(f\) admet une limite finie en \(a\) : \(\lim\limits_{x\to a^+} f(x) \in \mathbb{R}\).

            若 \(f\) <strong>有下界</strong>（minorée），则 \(f\) 在 \(a\) 处有有限极限：\(\lim\limits_{x\to a^+} f(x) \in \mathbb{R}\)。
            {: .zh }

        - Si \(f\) n'est pas minorée, alors \(\lim\limits_{x\to a^+} f(x) = -\infty\).

            若 \(f\) 无下界，则 \(\lim\limits_{x\to a^+} f(x) = -\infty\)。
            {: .zh }

    - Soit \(f :\, ]a, b[\, \to \mathbb{R}\) une fonction décroissante sur \(]a, b[\).

        设 \(f :\, ]a, b[\, \to \mathbb{R}\) 是 \(]a, b[\) 上的<strong>递减</strong>（décroissante）函数。
        {: .zh }

        - Si \(f\) est majorée, alors \(f\) admet une limite finie en \(a\) : \(\lim\limits_{x\to a^+} f(x) \in \mathbb{R}\).

            若 \(f\) 有上界，则 \(f\) 在 \(a\) 处有有限极限：\(\lim\limits_{x\to a^+} f(x) \in \mathbb{R}\)。
            {: .zh }

        - Si \(f\) n'est pas majorée, alors \(\lim\limits_{x\to a^+} f(x) = +\infty\).

            若 \(f\) 无上界，则 \(\lim\limits_{x\to a^+} f(x) = +\infty\)。
            {: .zh }

        - Si \(f\) est minorée, alors \(f\) admet une limite finie en \(b\) : \(\lim\limits_{x\to b^-} f(x) \in \mathbb{R}\).

            若 \(f\) 有下界，则 \(f\) 在 \(b\) 处有有限极限：\(\lim\limits_{x\to b^-} f(x) \in \mathbb{R}\)。
            {: .zh }

        - Si \(f\) n'est pas minorée, alors \(\lim\limits_{x\to b^-} f(x) = -\infty\).

            若 \(f\) 无下界，则 \(\lim\limits_{x\to b^-} f(x) = -\infty\)。
            {: .zh }

En particulier, toute fonction monotone sur \(]a, b[\) admet des limites (dans \(\overline{\mathbb{R}}\)) en \(a\) et \(b\).

特别地，\(]a, b[\) 上的任何<strong>单调</strong>（monotone）函数在 \(a\) 与 \(b\) 处都有极限（在 \(\overline{\mathbb{R}}\) 中）。
{: .zh }

!!! warning "Vocabulaire clé<br><span class='zh-title'>第 2 节核心术语</span>"

    - <strong>caractérisation séquentielle</strong>：序列刻画
    - <strong>suite qui tend vers \(a\)</strong>：趋于 \(a\) 的数列
    - <strong>voisinage de \(\ell\)</strong>：\(\ell\) 的邻域
    - <strong>composition de limites</strong>：极限的复合
    - <strong>comparaison de limites</strong>：极限的比较
    - <strong>limite par encadrement</strong>：夹逼（encadrement）
    - <strong>limite par comparaison</strong>：比较极限
    - <strong>fonction bornée</strong>：有界函数
    - <strong>fonction croissante / décroissante</strong>：递增 / 递减函数
    - <strong>être majorée / minorée</strong>：有上界 / 有下界
    - <strong>limite monotone</strong>：单调极限
    - <strong>opérations avec les limites</strong>：极限的运算
    - <strong>justifier qu'une fonction n'admet pas de limite</strong>：论证函数没有极限
    - <strong>on en déduit que</strong>：由此推出

## 3　Comparaison de fonctions <span class="heading-zh">函数的比较</span>

!!! success "Définition 3.1 : fonction négligeable par rapport à une autre<br><span class='zh-title'>定义 3.1：相对于另一函数可忽略的函数（négligeable）</span>"

    Soient \(f : \mathscr{D}_f \to \mathbb{R}\), \(g : \mathscr{D}_g \to \mathbb{R}\) et \(a \in \overline{\mathbb{R}}\). On dit que \(f\) est <strong>négligeable par rapport à</strong> \(g\) au voisinage de \(a\) lorsque \(f(x)/g(x)\) tend vers \(0\) quand \(x \to a\). On note :

    设 \(f : \mathscr{D}_f \to \mathbb{R}\)，\(g : \mathscr{D}_g \to \mathbb{R}\)，\(a \in \overline{\mathbb{R}}\)。若当 \(x \to a\) 时 \(f(x)/g(x)\) 趋于 \(0\)，则称 \(f\) 在 \(a\) 的邻域内<strong>相对于</strong> \(g\) <strong>可忽略</strong>（négligeable par rapport à \(g\)）。记作：
    {: .zh }

    \[
    f(x) = \oa(g(x)) \iff \lim_{x\to a} \frac{f(x)}{g(x)} = 0.
    \]

!!! info "Exemple 3.2<br><span class='zh-title'>例 3.2</span>"

    - \(x = \oinf(x^2)\) et \(\dfrac{1}{x^2} = \oinf\left(\dfrac{1}{x}\right)\). Plus généralement :

        \(x = \oinf(x^2)\)，\(\frac{1}{x^2} = \oinf\left(\frac{1}{x}\right)\)。更一般地：
        {: .zh }

        \[
        \forall \alpha < \beta,\quad x^\alpha = \oinf(x^\beta).
        \]

    - \(x^2 = \oz(x)\) et \(\dfrac{1}{x} = \oz\left(\dfrac{1}{x^2}\right)\). Plus généralement :

        \(x^2 = \oz(x)\)，\(\frac{1}{x} = \oz\left(\frac{1}{x^2}\right)\)。更一般地：
        {: .zh }

        \[
        \forall \alpha < \beta,\quad x^\beta = \oz(x^\alpha).
        \]

!!! danger "Théorème 3.3 : théorème des croissances comparées<br><span class='zh-title'>定理 3.3：增长比较定理（croissances comparées）</span>"

    Soit \(\alpha > 0\). Alors :

    设 \(\alpha > 0\)，则：
    {: .zh }

    \[
    \ln(x) = \oinf(x^\alpha),\quad x^\alpha = \oinf(e^x)
    \]

    \[
    \text{et}\quad \ln(x) = \oz\left(\frac{1}{x^\alpha}\right).
    \]

!!! info "Exemple 3.4<br><span class='zh-title'>例 3.4</span>"

    \[
    \lim_{x\to+\infty} \frac{x}{2^x}
    = \lim_{x\to+\infty} \left(\frac{x^{1/\ln(2)}}{e^x}\right)^{\ln(2)} = 0
    \qquad \text{d'après le théorème des croissances comparées.}
    \]

    由增长比较定理即得这一极限为 \(0\)。
    {: .zh }

!!! success "Définition 3.5 : fonctions équivalentes<br><span class='zh-title'>定义 3.5：等价函数（fonctions équivalentes）</span>"

    Soient \(f : \mathscr{D}_f \to \mathbb{R}\), \(g : \mathscr{D}_g \to \mathbb{R}\) et \(a \in \overline{\mathbb{R}}\). On dit que \(f\) et \(g\) sont <strong>équivalentes</strong> au voisinage de \(a\) lorsque \(f(x)/g(x)\) tend vers \(1\) quand \(x \to a\). On note :

    设 \(f : \mathscr{D}_f \to \mathbb{R}\)，\(g : \mathscr{D}_g \to \mathbb{R}\)，\(a \in \overline{\mathbb{R}}\)。若当 \(x \to a\) 时 \(f(x)/g(x)\) 趋于 \(1\)，则称 \(f\) 与 \(g\) 在 \(a\) 的邻域内<strong>等价</strong>（équivalentes）。记作：
    {: .zh }

    \[
    f(x) \sia g(x) \iff \lim_{x\to a} \frac{f(x)}{g(x)} = 1.
    \]

!!! warning "Remarque<br><span class='zh-title'>注（Remarque）</span>"

    Comme pour les suites :

    与数列情形一样：
    {: .zh }

    - si \(f\) et \(g\) sont équivalentes au voisinage de \(a\), alors \(f\) admet une limite en \(a\) si et seulement si \(g\) admet une limite en \(a\), et dans ce cas ces limites sont égales,

        若 \(f\) 与 \(g\) 在 \(a\) 的邻域内等价，则 \(f\) 在 \(a\) 处有极限当且仅当 \(g\) 在 \(a\) 处有极限，且此时两个极限相等，
        {: .zh }

    - mais la réciproque est fausse en général. Par exemple \(x\) et \(x^2\) tendent vers \(0\) quand \(x \to 0\), mais ne sont pas équivalentes au voisinage de \(0\).

        但逆命题一般不成立。例如当 \(x \to 0\) 时 \(x\) 与 \(x^2\) 都趋于 \(0\)，但它们在 \(0\) 的邻域内并不等价。
        {: .zh }

!!! danger "Théorème 3.6 : équivalents usuels<br><span class='zh-title'>定理 3.6：常用等价（équivalents usuels）</span>"

    - \(\forall \alpha \in \mathbb{R}^*,\ (1+x)^\alpha - 1 \siz \alpha x\),

        对任意 \(\alpha \in \mathbb{R}^*\)，\((1+x)^\alpha - 1 \siz \alpha x\)，
        {: .zh }

    - \(\ln(1+x) \siz x\) et \(e^x - 1 \siz x\),

        \(\ln(1+x) \siz x\)，且 \(e^x - 1 \siz x\)，
        {: .zh }

    - \(\cos(x) - 1 \siz \dfrac{-x^2}{2}\), \(\sin(x) \siz x\) et \(\tan(x) \siz x\).

        \(\cos(x) - 1 \siz \frac{-x^2}{2}\)，\(\sin(x) \siz x\)，且 \(\tan(x) \siz x\)。
        {: .zh }

    以上即为当 \(x \to 0\) 时的常用等价（équivalents usuels）。
    {: .zh }

!!! info "Exemple 3.7<br><span class='zh-title'>例 3.7</span>"

    \[
    \begin{align*}
    &\bullet\ \ \lim_{x\to 0} \frac{e^x-1}{\sin^3(x)}\left(\sqrt{\cos(x)} - 1\right)\\
    &\phantom{\bullet}\ \ = \lim_{x\to 0} \frac{x}{x^3}\left(\left(1 + \cos(x) - 1\right)^{1/2} - 1\right)
    &&\begin{array}{l}\text{d'après les équivalents usuels}\\\text{de l'exponentielle et du sinus}\end{array}\\
    &\phantom{\bullet}\ \ = \lim_{x\to 0} \frac{1}{2x^2}\left(\cos(x) - 1\right)
    &&\text{car } \lim_{x\to 0} \cos(x) - 1 = 0\\
    &\phantom{\bullet}\ \ = \lim_{x\to 0} \frac{-x^2}{4x^2} = \frac{-1}{4}
    &&\text{d'après l'équivalent usuel du cosinus.}
    \end{align*}
    \]

    第一行到第二行用指数函数与正弦函数的常用等价；第三行因 \(\cos(x) - 1 \to 0\)，第四行用余弦函数的常用等价。
    {: .zh }

    \[
    \begin{align*}
    &\bullet\ \ \lim_{x\to 1} \frac{\ln(x)}{x^{888} - 1}\\
    &\phantom{\bullet}\ \ = \lim_{h\to 0} \frac{\ln(1+h)}{(1+h)^{888} - 1}
    &&\text{en posant } h = x - 1 \to 0 \text{ quand } x \to 1\\
    &\phantom{\bullet}\ \ = \lim_{h\to 0} \frac{h}{888h} = \frac{1}{888}
    &&\text{d'après les équivalents usuels.}
    \end{align*}
    \]

    令 \(h = x - 1 \to 0\)（当 \(x \to 1\) 时），再用常用等价。
    {: .zh }

    \[
    \begin{align*}
    &\bullet\ \ \lim_{x\to+\infty} \left(\cos\left(\frac{1}{\sqrt{x}}\right)\right)^x\\
    &\phantom{\bullet}\ \ = \lim_{h\to 0} e^{\frac{1}{h}\ln\left(1 + \cos(h^{1/2}) - 1\right)}
    &&\text{en posant } h = \frac{1}{x} \to 0 \text{ quand } x \to +\infty.
    \end{align*}
    \]

    Or :

    又：
    {: .zh }

    \[
    \begin{align*}
    &\phantom{\bullet}\ \ \lim_{h\to 0} \frac{1}{h}\ln\left(1 + \cos(h^{1/2}) - 1\right)\\
    &\phantom{\bullet}\ \ = \lim_{h\to 0} \frac{\cos(h^{1/2}) - 1}{h}
    &&\text{car } \lim_{h\to 0} \cos(h^{1/2}) - 1 = 0\\
    &\phantom{\bullet}\ \ = \lim_{h\to 0} \frac{-h}{2h} = \frac{-1}{2}
    &&\text{d'après l'équivalent usuel du cosinus.}
    \end{align*}
    \]

    因 \(\cos(h^{1/2}) - 1 \to 0\)，先用常用等价，再用余弦函数的常用等价。
    {: .zh }

    Donc :

    因此：
    {: .zh }

    \[
    \lim_{x\to+\infty} \left(\cos\left(\frac{1}{\sqrt{x}}\right)\right)^x = e^{-1/2} = \frac{1}{\sqrt{e}}.
    \]

!!! danger "Propriété 3.8<br><span class='zh-title'>性质 3.8</span>"

    Soient \(f : \mathscr{D}_f \to \mathbb{R}\), \(g : \mathscr{D}_g \to \mathbb{R}\) et \(a \in \overline{\mathbb{R}}\). Alors :

    设 \(f : \mathscr{D}_f \to \mathbb{R}\)，\(g : \mathscr{D}_g \to \mathbb{R}\)，\(a \in \overline{\mathbb{R}}\)。则：
    {: .zh }

    \[
    f(x) \sia g(x) \iff f(x) = g(x) + \oa(g(x)).
    \]

!!! warning "Vocabulaire clé<br><span class='zh-title'>第 3 节核心术语</span>"

    - <strong>négligeable par rapport à</strong>：相对于……可忽略
    - <strong>équivalentes au voisinage de \(a\)</strong>：在 \(a\) 的邻域内等价
    - <strong>équivalents usuels</strong>：常用等价
    - <strong>théorème des croissances comparées</strong>：增长比较定理
    - <strong>la réciproque est fausse</strong>：逆命题不成立
    - <strong>en posant \(h = \dots\)</strong>：令 \(h = \dots\)
    - <strong>d'après l'équivalent usuel du cosinus</strong>：由余弦的常用等价
    - <strong>d'après les équivalents usuels de l'exponentielle et du sinus</strong>：由指数与正弦的常用等价
    - <strong>plus généralement</strong>：更一般地

## 4　Continuité en un point <span class="heading-zh">单点连续性</span>

!!! success "Définition 4.1 : continuité en un point<br><span class='zh-title'>定义 4.1：单点连续性（continuité en un point）</span>"

    Soient \(f : \mathscr{D} \to \mathbb{R}\) et \(a \in \mathscr{D}\). On dit que \(f\) est <strong>continue</strong> en \(a\) lorsque :

    设 \(f : \mathscr{D} \to \mathbb{R}\)，\(a \in \mathscr{D}\)。若存在实数 \(\ell\)，使得下述条件成立，则称 \(f\) 在 \(a\) 处<strong>连续</strong>（continue）：
    {: .zh }

    \[
    \exists \ell \in \mathbb{R},\ \forall \varepsilon > 0,\ \exists \eta > 0,\ \forall x \in \mathscr{D},\ |x - a| < \eta \implies |f(x) - \ell| < \varepsilon.
    \]

    Dans ce cas, \(\ell = f(a)\) et on note \(\lim\limits_{x\to a} f(x) = f(a)\).

    此时 \(\ell = f(a)\)，并记 \(\lim\limits_{x\to a} f(x) = f(a)\)。
    {: .zh }

!!! danger "Propriété 4.2<br><span class='zh-title'>性质 4.2</span>"

    Soient \(f : \mathscr{D} \to \mathbb{R}\) et \(a \in \mathscr{D}\).

    设 \(f : \mathscr{D} \to \mathbb{R}\)，\(a \in \mathscr{D}\)。
    {: .zh }

    - Si \(f\) est définie au voisinage à gauche et à droite de \(a\), alors :

        若 \(f\) 在 \(a\) 的左右两侧邻域上都有定义，则：
        {: .zh }

        \[
        f \text{ est continue en } a \iff \lim_{x\to a^-} f(x) = \lim_{x\to a^+} f(x) = f(a).
        \]

    - Si \(f\) est définie au voisinage à gauche de \(a\) mais pas au voisinage à droite de \(a\) :

        若 \(f\) 在 \(a\) 的左邻域上有定义、而在右邻域上没有定义：
        {: .zh }

        \[
        f \text{ est continue en } a \iff \lim_{x\to a^-} f(x) = f(a).
        \]

    - Si \(f\) est définie au voisinage à droite de \(a\) mais pas au voisinage à gauche de \(a\) :

        若 \(f\) 在 \(a\) 的右邻域上有定义、而在左邻域上没有定义：
        {: .zh }

        \[
        f \text{ est continue en } a \iff \lim_{x\to a^+} f(x) = f(a).
        \]

!!! info "Exemple 4.3<br><span class='zh-title'>例 4.3</span>"

    - \(x \mapsto \arccos(x)\) est continue sur \([-1, 1]\) car \(\forall a \in [-1, 1],\ \lim\limits_{x\to a} \arccos(x) = \arccos(a)\). Plus précisément :

        \(x \mapsto \arccos(x)\) 在 \([-1, 1]\) 上连续，因为对一切 \(a \in [-1, 1]\)，\(\lim\limits_{x\to a} \arccos(x) = \arccos(a)\)。更精确地说：
        {: .zh }

        - \(\lim\limits_{x\to -1^+} \arccos(x) = \pi = \arccos(-1)\),

            \(\lim\limits_{x\to -1^+} \arccos(x) = \pi = \arccos(-1)\)，
            {: .zh }

        - \(\forall a \in\, ]-1, 1[,\ \lim\limits_{x\to a^-} \arccos(x) = \lim\limits_{x\to a^+} \arccos(x) = \arccos(a)\),

            \(\forall a \in\, ]-1, 1[\)，\(\lim\limits_{x\to a^-} \arccos(x) = \lim\limits_{x\to a^+} \arccos(x) = \arccos(a)\)，
            {: .zh }

        - et \(\lim\limits_{x\to 1^-} \arccos(x) = 0 = \arccos(0)\).

            以及 \(\lim\limits_{x\to 1^-} \arccos(x) = 0 = \arccos(0)\)（原文如此；按定义应为 \(\arccos(1) = 0\)）。
            {: .zh }

    - \(x \mapsto \lfloor x \rfloor\) n'est pas continue en \(n \in \mathbb{Z}\) car \(\lim\limits_{x\to n^-} \lfloor x \rfloor = n - 1 \neq n = \lim\limits_{x\to n^+} \lfloor x \rfloor\).

        \(x \mapsto \lfloor x \rfloor\) 在 \(n \in \mathbb{Z}\) 处不连续，因为 \(\lim\limits_{x\to n^-} \lfloor x \rfloor = n - 1 \neq n = \lim\limits_{x\to n^+} \lfloor x \rfloor\)。
        {: .zh }

!!! success "Définition 4.4 : prolongement par continuité<br><span class='zh-title'>定义 4.4：连续延拓（prolongement par continuité）</span>"

    Soient \(f : \mathscr{D} \to \mathbb{R}\) et \(a \in \mathbb{R} \setminus \mathscr{D}\). On dit que \(f\) est <strong>prolongeable par continuité</strong> en \(a\) lorsque \(f\) admet une limite finie en \(a\). On définit alors le <strong>prolongement par continuité</strong> de \(f\) en \(a\) par :

    设 \(f : \mathscr{D} \to \mathbb{R}\)，\(a \in \mathbb{R} \setminus \mathscr{D}\)。若 \(f\) 在 \(a\) 处有有限极限，则称 \(f\) 在 \(a\) 处<strong>可连续延拓</strong>（prolongeable par continuité）。此时如下定义 \(f\) 在 \(a\) 处的<strong>连续延拓</strong>（prolongement par continuité）：
    {: .zh }

    \[
    f : \mathscr{D} \cup \{a\} \to \mathbb{R},\ x \mapsto
    \begin{cases}
    f(x) & \text{si } x \neq a\\
    \ell & \text{si } x = a
    \end{cases}
    \qquad \text{où } \ell = \lim_{x\to a} f(x) \in \mathbb{R}.
    \]

Par définition, le prolongement par continuité de \(f\) en \(a\) est donc continue en \(a\).

按定义，\(f\) 在 \(a\) 处的连续延拓在 \(a\) 处连续。
{: .zh }

!!! info "Exemple 4.5<br><span class='zh-title'>例 4.5</span>"

    - La fonction \(f : x \mapsto \dfrac{\sin(x)}{x}\) définie sur \(\mathbb{R}^*\) se prolonge par continuité en \(0\) en posant \(f(0) = 1\).

        函数 \(f : x \mapsto \frac{\sin(x)}{x}\) 定义在 \(\mathbb{R}^*\) 上，令 \(f(0) = 1\) 即可将其连续延拓到 \(0\)。
        {: .zh }

    - La fonction \(f : x \mapsto x\cos\left(\dfrac{1}{x}\right)\) définie sur \(\mathbb{R}^*\) se prolonge par continuité en \(0\) en posant \(f(0) = 0\).

        函数 \(f : x \mapsto x\cos\left(\frac{1}{x}\right)\) 定义在 \(\mathbb{R}^*\) 上，令 \(f(0) = 0\) 即可将其连续延拓到 \(0\)。
        {: .zh }

    - La fonction \(f : x \mapsto \dfrac{x^2 - 1}{x - 1}\) définie sur \(\mathbb{R} \setminus \{1\}\) se prolonge par continuité en \(1\). Son prolongement par continuité en \(1\) est la fonction \(f : x \mapsto x + 1\) définie sur \(\mathbb{R}\).

        函数 \(f : x \mapsto \frac{x^2 - 1}{x - 1}\) 定义在 \(\mathbb{R} \setminus \{1\}\) 上，可在 \(1\) 处连续延拓。它在 \(1\) 处的连续延拓是定义在 \(\mathbb{R}\) 上的函数 \(f : x \mapsto x + 1\)。
        {: .zh }

!!! warning "Vocabulaire clé<br><span class='zh-title'>第 4 节核心术语</span>"

    - <strong>continue en \(a\)</strong>：在 \(a\) 处连续
    - <strong>continuité en un point</strong>：单点连续性
    - <strong>limite finie</strong>：有限极限
    - <strong>fonction partie entière \(\lfloor x \rfloor\)</strong>：取整函数 \(\lfloor x \rfloor\)
    - <strong>\(\arccos\)</strong>：反余弦函数
    - <strong>définie au voisinage à gauche / à droite</strong>：在左 / 右邻域上有定义
    - <strong>plus précisément</strong>：更精确地说
    - <strong>prolongement par continuité</strong>：连续延拓
    - <strong>prolongeable par continuité</strong>：可连续延拓
    - <strong>se prolonge par continuité en \(0\)</strong>：在 \(0\) 处可连续延拓
    - <strong>en posant \(f(0) = \dots\)</strong>：令 \(f(0) = \dots\)

## 5　Propriétés des fonctions continues <span class="heading-zh">连续函数的性质</span>

!!! success "Définition 5.1 : continuité sur une partie<br><span class='zh-title'>定义 5.1：在集合上的连续性（continuité sur une partie）</span>"

    Soient \(f : \mathscr{D} \to \mathbb{R}\) et \(A \subset \mathscr{D}\). On dit que \(f\) est <strong>continue sur</strong> \(A\) lorsque, pour tout \(a \in A\), \(f\) est continue en \(a\). On note \(\mathcal{C}^0(A, \mathbb{R})\) l'ensemble des fonctions continues sur \(A\).

    设 \(f : \mathscr{D} \to \mathbb{R}\)，\(A \subset \mathscr{D}\)。若对一切 \(a \in A\)，\(f\) 都在 \(a\) 处连续，则称 \(f\) 在 \(A\) 上<strong>连续</strong>（continue sur \(A\)）。记 \(\mathcal{C}^0(A, \mathbb{R})\) 为 \(A\) 上连续函数的集合。
    {: .zh }

!!! danger "Propriété 5.2<br><span class='zh-title'>性质 5.2</span>"

    - Toutes les fonctions usuelles sont continues sur leur ensemble de définition, sauf la fonction partie entière \(x \mapsto \lfloor x \rfloor\).

        所有常用函数（fonctions usuelles）都在其定义域上连续，取整函数 \(x \mapsto \lfloor x \rfloor\) 除外。
        {: .zh }

    - Les sommes, produits, quotients et composées de fonctions continues sont continues sur leur ensemble de définition.

        连续函数的和、积、商与复合仍在其定义域上连续。
        {: .zh }

!!! info "Exemple 5.3<br><span class='zh-title'>例 5.3</span>"

    Étudier la continuité de la fonction :

    研究下列函数的连续性：
    {: .zh }

    \[
    f : x \mapsto
    \begin{cases}
    x^2 + \sin(x) & \text{si } x < 0\\[4pt]
    \sqrt{e^x - 1} & \text{si } x \in [0, 1]\\[4pt]
    \dfrac{\ln(x)}{x - 1} & \text{si } x > 1
    \end{cases}.
    \]

    <strong>Solution.</strong> La fonction \(f\) est continue sur \(]-\infty, 0[\), sur \(]0, 1[\) et sur \(]1, +\infty[\) comme somme, composée et quotient de fonctions continues.

    解. 函数 \(f\) 在 \(]-\infty, 0[\)、\(]0, 1[\) 与 \(]1, +\infty[\) 上连续，因为它是连续函数的和、复合与商。
    {: .zh }

    - En \(0\) : \(f(0) = \sqrt{e^0 - 1} = 0\) et \(\lim\limits_{x\to 0^-} f(x) = \lim\limits_{x\to 0^-} \left(x^2 + \sin(x)\right) = 0\), donc \(f\) est continue en \(0\).

        在 \(0\) 处：\(f(0) = \sqrt{e^0 - 1} = 0\)，且 \(\lim\limits_{x\to 0^-} f(x) = \lim\limits_{x\to 0^-} (x^2 + \sin x) = 0\)，故 \(f\) 在 \(0\) 处连续。
        {: .zh }

    - En \(1\) : \(f(1) = \sqrt{e - 1}\) et \(\lim\limits_{x\to 1^-} f(x) = \sqrt{e - 1} = f(1)\), donc \(f\) est continue à gauche en \(1\). Mais, en posant \(h = x - 1 \to 0^+\), on a \(\lim\limits_{x\to 1^+} \dfrac{\ln(x)}{x - 1} = \lim\limits_{h\to 0^+} \dfrac{\ln(1+h)}{h} = 1 \neq \sqrt{e - 1} = f(1)\), donc \(f\) n'est pas continue en \(1\).

        在 \(1\) 处：\(f(1) = \sqrt{e - 1}\)，且 \(\lim\limits_{x\to 1^-} f(x) = \sqrt{e - 1} = f(1)\)，故 \(f\) 在 \(1\) 处左连续。但令 \(h = x - 1 \to 0^+\)，有 \(\lim\limits_{x\to 1^+} \frac{\ln x}{x - 1} = \lim\limits_{h\to 0^+} \frac{\ln(1+h)}{h} = 1 \neq \sqrt{e - 1} = f(1)\)，故 \(f\) 在 \(1\) 处不连续。
        {: .zh }

    En conclusion, \(f\) est continue sur \(\mathbb{R} \setminus \{1\}\) et continue à gauche en \(1\), mais pas continue en \(1\).

    综上，\(f\) 在 \(\mathbb{R} \setminus \{1\}\) 上连续，在 \(1\) 处左连续但不连续。
    {: .zh }

!!! danger "Propriété 5.4 : caractérisation séquentielle de la continuité<br><span class='zh-title'>性质 5.4：连续性的序列刻画（caractérisation séquentielle de la continuité）</span>"

    Soient \(f : \mathscr{D} \to \mathbb{R}\) et \(A \subset \mathscr{D}\). \(f\) est continue sur \(A\) si et seulement si, pour toute suite \((a_n)\) dont les termes appartiennent à \(\mathscr{D}\) et qui tend vers \(a \in A\), la suite \((f(a_n))\) tend vers \(f(a)\) :

    设 \(f : \mathscr{D} \to \mathbb{R}\)，\(A \subset \mathscr{D}\)。\(f\) 在 \(A\) 上连续，当且仅当：对任意各项属于 \(\mathscr{D}\) 且趋于 \(a \in A\) 的数列 \((a_n)\)，数列 \((f(a_n))\) 都趋于 \(f(a)\)：
    {: .zh }

    \[
    \lim_{x\to a} f(x) = f(a)
    \iff
    \left(\forall (a_n) \in \mathscr{D}^{\mathbb{N}},\ \lim_{n\to+\infty} a_n = a \in A \implies \lim_{n\to+\infty} f(a_n) = f(a)\right).
    \]

!!! info "Exemple 5.5<br><span class='zh-title'>例 5.5</span>"

    - Pour tout \(\theta \in \mathbb{R}\), \(\lim\limits_{n\to+\infty} \cos\left(\dfrac{n\theta}{n+1}\right) = \cos(\theta)\) par continuité de la fonction cosinus.

        对一切 \(\theta \in \mathbb{R}\)，由余弦函数的连续性，\(\lim\limits_{n\to+\infty} \cos\left(\frac{n\theta}{n+1}\right) = \cos(\theta)\)。
        {: .zh }

    - Puisque la partie entière n'est pas continue en \(1\), on remarque que :

        由于取整函数在 \(1\) 处不连续，注意到：
        {: .zh }

        \[
        \lim_{n\to+\infty} \left\lfloor 1 + \frac{1}{n} \right\rfloor = 1 = \left\lfloor \lim_{n\to+\infty} 1 + \frac{1}{n} \right\rfloor
        \qquad\text{et}\qquad
        \lim_{n\to+\infty} \left\lfloor 1 - \frac{1}{n} \right\rfloor = 0 \neq 1 = \left\lfloor \lim_{n\to+\infty} 1 - \frac{1}{n} \right\rfloor.
        \]

!!! danger "Propriété 5.6<br><span class='zh-title'>性质 5.6</span>"

    Soient \(f : \mathscr{D} \to \mathbb{R}\) une fonction continue sur \(A \subset \mathscr{D}\) et \(a \in A\). Si \(f(a) > 0\) alors \(f\) est strictement positive au voisinage de \(a\).

    设 \(f : \mathscr{D} \to \mathbb{R}\) 是 \(A \subset \mathscr{D}\) 上的连续函数，\(a \in A\)。若 \(f(a) > 0\)，则 \(f\) 在 \(a\) 的某邻域内严格为正。
    {: .zh }

!!! warning "Vocabulaire clé<br><span class='zh-title'>第 5 节核心术语</span>"

    - <strong>continuité sur une partie</strong>：在集合上的连续性
    - <strong>fonction usuelle</strong>：常用函数
    - <strong>ensemble de définition</strong>：定义域
    - <strong>fonction partie entière \(x \mapsto \lfloor x \rfloor\)</strong>：取整函数 \(x \mapsto \lfloor x \rfloor\)
    - <strong>sommes, produits, quotients et composées</strong>：和、积、商与复合
    - <strong>caractérisation séquentielle de la continuité</strong>：连续性的序列刻画
    - <strong>par continuité de la fonction cosinus</strong>：由余弦函数的连续性
    - <strong>être strictement positive au voisinage de \(a\)</strong>：在 \(a\) 的邻域内严格为正
    - <strong>fonction continue sur \(A\)</strong>：在 \(A\) 上连续的函数

## 6　Continuité sur un intervalle <span class="heading-zh">区间上的连续性</span>

!!! danger "Théorème 6.1 : méthode de dichotomie<br><span class='zh-title'>定理 6.1：二分法（méthode de dichotomie）</span>"

    Soit \(f : [a, b] \to \mathbb{R}\) une fonction continue sur \([a, b]\) où \(a < b\) sont deux nombres réels. Si \(f(a)\) et \(f(b)\) sont de signes opposés, c'est-à-dire si \(f(a)f(b) \leqslant 0\), alors l'équation \(f(x) = 0\) d'inconnue \(x \in [a, b]\) admet au moins une solution :

    设 \(f : [a, b] \to \mathbb{R}\) 是 \([a, b]\) 上的连续函数，其中 \(a < b\) 为实数。若 \(f(a)\) 与 \(f(b)\) 异号，即 \(f(a)f(b) \leqslant 0\)，则关于 \(x \in [a, b]\) 的方程 \(f(x) = 0\) 至少有一个解：
    {: .zh }

    \[
    \begin{cases}
    f \in \mathcal{C}^0([a, b], \mathbb{R})\\
    f(a)f(b) \leqslant 0
    \end{cases}
    \implies \exists c \in [a, b],\ f(c) = 0.
    \]

    <strong>Démonstration.</strong> Quitte à remplacer \(f\) par \(-f\), on suppose \(f(a) \leqslant 0 \leqslant f(b)\). On pose \((a_0, b_0) = (a, b)\) et, pour tout \(n \geqslant 0\) :

    <strong>证明.</strong> 不妨用 \(-f\) 代替 \(f\)，设 \(f(a) \leqslant 0 \leqslant f(b)\)。令 \((a_0, b_0) = (a, b)\)，并对一切 \(n \geqslant 0\) 令：
    {: .zh }

    \[
    (a_{n+1}, b_{n+1}) =
    \begin{cases}
    \left(a_n, \dfrac{a_n + b_n}{2}\right) & \text{si } f\left(\dfrac{a_n + b_n}{2}\right) \geqslant 0,\\[8pt]
    \left(\dfrac{a_n + b_n}{2}, b_n\right) & \text{sinon.}
    \end{cases}
    \]

    Une récurrence immédiate montre que, pour tout \(n \geqslant 0\) :

    简单的归纳证明：对一切 \(n \geqslant 0\)，有：
    {: .zh }

    \[
    a \leqslant a_n \leqslant b_n \leqslant b,\qquad f(a_n) \leqslant 0 \leqslant f(b_n),\qquad b_n - a_n = \frac{b-a}{2^n}.
    \]

    En particulier, \((a_n)\) est croissante, \((b_n)\) est décroissante et \(b_n - a_n \to 0\). D'après le théorème des suites adjacentes, elles convergent vers un même réel \(c \in [a, b]\).

    特别地，\((a_n)\) 递增，\((b_n)\) 递减，且 \(b_n - a_n \to 0\)。由相邻数列定理，它们收敛到同一个实数 \(c \in [a, b]\)。
    {: .zh }

    Par continuité de \(f\) en \(c\), on a \(f(a_n) \to f(c)\) et \(f(b_n) \to f(c)\). Comme \(f(a_n) \leqslant 0 \leqslant f(b_n)\) pour tout \(n\), le passage à la limite donne \(f(c) \leqslant 0 \leqslant f(c)\), donc \(f(c) = 0\).

    由 \(f\) 在 \(c\) 处的连续性，\(f(a_n) \to f(c)\)，\(f(b_n) \to f(c)\)。又因对一切 \(n\) 都有 \(f(a_n) \leqslant 0 \leqslant f(b_n)\)，取极限得 \(f(c) \leqslant 0 \leqslant f(c)\)，从而 \(f(c) = 0\)。
    {: .zh }

    <p class="cqfd">∎</p>

!!! danger "Théorème 6.2 : théorème des valeurs intermédiaires<br><span class='zh-title'>定理 6.2：介值定理（théorème des valeurs intermédiaires）</span>"

    Soient \(a \in \overline{\mathbb{R}}\) et \(b \in \overline{\mathbb{R}}\) tels que \(a < b\), et \(f :\, ]a, b[\, \to \mathbb{R}\) une fonction continue sur \(]a, b[\) qui admet des limites en \(a\) et \(b\) notées \(\alpha = \lim\limits_{x\to a^+} f(x) \in \overline{\mathbb{R}}\) et \(\beta = \lim\limits_{x\to b^-} f(x) \in \overline{\mathbb{R}}\). Alors pour tout toute valeur \(\gamma\) comprise entre \(\alpha\) et \(\beta\), il existe \(c \in\, ]a, b[\) tel que \(f(c) = \gamma\).

    设 \(a \in \overline{\mathbb{R}}\)，\(b \in \overline{\mathbb{R}}\)，\(a < b\)，\(f :\, ]a, b[\, \to \mathbb{R}\) 是 \(]a, b[\) 上的连续函数，且在 \(a\) 与 \(b\) 处有极限 \(\alpha = \lim\limits_{x\to a^+} f(x) \in \overline{\mathbb{R}}\) 与 \(\beta = \lim\limits_{x\to b^-} f(x) \in \overline{\mathbb{R}}\)。则对任意介于 \(\alpha\) 与 \(\beta\) 之间的值 \(\gamma\)，存在 \(c \in\, ]a, b[\) 使得 \(f(c) = \gamma\)。
    {: .zh }

    <strong>Démonstration.</strong> Quitte à remplacer \(f\) par \(-f\), on suppose \(\alpha < \gamma < \beta\). (Si \(\gamma\) est égal à l'une des bornes, le résultat peut être faux : par exemple \(f(x) = x\) sur \(]0, 1[\), \(\alpha = 0\), \(\beta = 1\), \(\gamma = 0\).)

    <strong>证明.</strong> 不妨用 \(-f\) 代替 \(f\)，设 \(\alpha < \gamma < \beta\)。（若 \(\gamma\) 等于某个端点极限值，结论可能不成立：例如 \(f(x) = x\) 在 \(]0, 1[\) 上，\(\alpha = 0\)，\(\beta = 1\)，\(\gamma = 0\)。）
    {: .zh }

    Puisque \(\lim\limits_{x\to a^+} f(x) = \alpha < \gamma\), il existe \(u \in\, ]a, b[\) tel que \(f(u) < \gamma\) ; puisque \(\lim\limits_{x\to b^-} f(x) = \beta > \gamma\), il existe \(v \in\, ]u, b[\) tel que \(f(v) > \gamma\) (on choisit \(u\) d'abord, puis \(v\) assez proche de \(b\)).

    由于 \(\lim\limits_{x\to a^+} f(x) = \alpha < \gamma\)，存在 \(u \in\, ]a, b[\) 使得 \(f(u) < \gamma\)；由于 \(\lim\limits_{x\to b^-} f(x) = \beta > \gamma\)，存在 \(v \in\, ]u, b[\) 使得 \(f(v) > \gamma\)（先取 \(u\)，再取 \(v\) 充分接近 \(b\)）。
    {: .zh }

    La fonction \(g = f - \gamma\) est continue sur \([u, v]\) et vérifie \(g(u) < 0 < g(v)\). D'après le théorème 6.1 (méthode de dichotomie), il existe \(c \in [u, v]\) tel que \(g(c) = 0\), c'est-à-dire \(f(c) = \gamma\). Comme \(g(u) \neq 0\) et \(g(v) \neq 0\), on a en fait \(c \in\, ]u, v[\, \subset\, ]a, b[\).

    函数 \(g = f - \gamma\) 在 \([u, v]\) 上连续，且 \(g(u) < 0 < g(v)\)。由定理 6.1（二分法），存在 \(c \in [u, v]\) 使得 \(g(c) = 0\)，即 \(f(c) = \gamma\)。由于 \(g(u) \neq 0\) 且 \(g(v) \neq 0\)，实际上 \(c \in\, ]u, v[\, \subset\, ]a, b[\)。
    {: .zh }

    <p class="cqfd">∎</p>

!!! danger "Corollaire 6.3<br><span class='zh-title'>推论 6.3</span>"

    Soit \(f : I \to \mathbb{R}\) une fonction continue sur un intervalle \(I \subset \mathbb{R}\). Alors \(f(I)\) est un intervalle.

    设 \(f : I \to \mathbb{R}\) 是区间 \(I \subset \mathbb{R}\) 上的连续函数。则 \(f(I)\) 是区间。
    {: .zh }

    <strong>Démonstration.</strong> Soient \(y_1, y_2 \in f(I)\) avec \(y_1 < y_2\), et \(y \in\, ]y_1, y_2[\). Il s'agit de montrer que \(y \in f(I)\).

    <strong>证明.</strong> 设 \(y_1, y_2 \in f(I)\)，\(y_1 < y_2\)，且 \(y \in\, ]y_1, y_2[\)。要证 \(y \in f(I)\)。
    {: .zh }

    Il existe \(x_1, x_2 \in I\) tels que \(f(x_1) = y_1\) et \(f(x_2) = y_2\). Comme \(y_1 < y_2\), on a \(x_1 \neq x_2\) ; quitte à les échanger, on suppose \(x_1 < x_2\). Puisque \(I\) est un intervalle, \([x_1, x_2] \subset I\).

    存在 \(x_1, x_2 \in I\) 使得 \(f(x_1) = y_1\)，\(f(x_2) = y_2\)。由于 \(y_1 < y_2\)，有 \(x_1 \neq x_2\)；必要时交换两者，可设 \(x_1 < x_2\)。由于 \(I\) 是区间，\([x_1, x_2] \subset I\)。
    {: .zh }

    La fonction \(g = f - y\) est continue sur \([x_1, x_2]\) et vérifie \(g(x_1) = y_1 - y < 0 < y_2 - y = g(x_2)\). D'après le théorème 6.1, il existe \(c \in [x_1, x_2]\) tel que \(g(c) = 0\), donc \(f(c) = y\). Ainsi \(y \in f(I)\).

    函数 \(g = f - y\) 在 \([x_1, x_2]\) 上连续，且 \(g(x_1) = y_1 - y < 0 < y_2 - y = g(x_2)\)。由定理 6.1，存在 \(c \in [x_1, x_2]\) 使得 \(g(c) = 0\)，即 \(f(c) = y\)。因此 \(y \in f(I)\)。
    {: .zh }

    On a montré que \(f(I)\) contient tout point compris entre deux de ses points : c'est exactement dire que \(f(I)\) est un intervalle.

    我们证明了 \(f(I)\) 包含其任意两点之间的所有点，这正好说明 \(f(I)\) 是区间。
    {: .zh }

    <p class="cqfd">∎</p>

!!! warning "Important<br><span class='zh-title'>要点（Important）</span>"

    Le théorème des valeurs intermédiaires a de nombreuses conséquences et applications :

    介值定理有许多推论与应用：
    {: .zh }

    - La courbe représentative d'une fonction <u>continue</u> sur un <u>intervalle</u> peut être tracé sans lever le .

        区间上<u>连续</u>函数的图像可以“不抬笔”地画出（原文此句作 “sans lever le .”，疑漏 crayon 一词）。
        {: .zh }

    - Une fonction continue sur un intervalle qui ne s'annule pas est de signe constant.

        区间上不取零值的连续函数保持恒定符号。
        {: .zh }

    - Une fonction réelle polynomiale de degré impair admet au moins une racine réelle.

        实系数奇次多项式至少有一个实根。
        {: .zh }

Dans la méthode de dichotomie et le théorème des valeurs intermédiaires, on remarque que si on suppose de plus que la fonction est strictement monotone, alors le point \(c\) est unique. Plus généralement, on a le résultat suivant :

在二分法与介值定理中，注意到：若再假设函数严格单调，则点 \(c\) 唯一。更一般地，有如下结果：
{: .zh }

!!! danger "Théorème 6.4 : théorème de la bijection<br><span class='zh-title'>定理 6.4：双射定理（théorème de la bijection）</span>"

    Soit \(f : I \to \mathbb{R}\) une fonction continue et strictement monotone sur un invervalle \(I \subset \mathbb{R}\). Alors \(J = f(I)\) est un intervalle, l'application \(f : I \to J\) est bijective et sa bijection réciproque \(f^{-1} : J \to I\) est continue et strictement monotone sur \(J\) (de même monotonie que \(f\)).

    设 \(f : I \to \mathbb{R}\) 是区间 \(I \subset \mathbb{R}\) 上连续且严格单调的函数。则 \(J = f(I)\) 是区间，映射 \(f : I \to J\) 是双射，其逆双射 \(f^{-1} : J \to I\) 在 \(J\) 上连续且严格单调（与 \(f\) 的单调性相同）。
    {: .zh }

    <strong>Démonstration.</strong> Si \(I\) est un singleton, le résultat est immédiat. On suppose donc \(I\) non réduit à un point. Supposons \(f\) strictement croissante (le cas décroissant se traite de façon analogue, ou en remplaçant \(f\) par \(-f\)).

    <strong>证明.</strong> 若 \(I\) 是单点集，结论显然。以下设 \(I\) 不是单点集。设 \(f\) 严格递增（递减情形类似，或用 \(-f\) 代替 \(f\)）。
    {: .zh }

    L'application \(f : I \to J = f(I)\) est surjective par définition de \(J\), et injective car si \(x \neq x'\), disons \(x < x'\), alors \(f(x) < f(x')\). C'est donc une bijection.

    映射 \(f : I \to J = f(I)\) 按 \(J\) 的定义是满射；又若 \(x \neq x'\)，不妨设 \(x < x'\)，则 \(f(x) < f(x')\)，故为单射。因此它是双射。
    {: .zh }

    Montrons que \(f^{-1}\) est strictement croissante. Soient \(y_1 < y_2\) dans \(J\), et \(x_i = f^{-1}(y_i)\). Si \(x_1 \geqslant x_2\), alors \(f(x_1) \geqslant f(x_2)\) (car \(f\) est croissante), c'est-à-dire \(y_1 \geqslant y_2\), contradiction. Donc \(x_1 < x_2\), c'est-à-dire \(f^{-1}(y_1) < f^{-1}(y_2)\).

    证明 \(f^{-1}\) 严格递增。设 \(y_1 < y_2\) 属于 \(J\)，\(x_i = f^{-1}(y_i)\)。若 \(x_1 \geqslant x_2\)，则由 \(f\) 递增得 \(f(x_1) \geqslant f(x_2)\)，即 \(y_1 \geqslant y_2\)，矛盾。故 \(x_1 < x_2\)，即 \(f^{-1}(y_1) < f^{-1}(y_2)\)。
    {: .zh }

    Montrons enfin que \(f^{-1}\) est continue sur \(J\). Soit \(y_0 = f(x_0) \in J\) et \(\varepsilon > 0\). Supposons d'abord \(x_0\) intérieur à \(I\). Il existe \(x_1, x_2 \in I\) tels que \(x_0 - \varepsilon < x_1 < x_0 < x_2 < x_0 + \varepsilon\). On a \(f(x_1) < y_0 < f(x_2)\). Posons \(\eta = \min(y_0 - f(x_1), f(x_2) - y_0) > 0\). Pour tout \(y \in J\) tel que \(|y - y_0| < \eta\), on a \(f(x_1) < y < f(x_2)\), donc, par croissance de \(f^{-1}\), \(x_1 < f^{-1}(y) < x_2\), et en particulier \(|f^{-1}(y) - x_0| < \varepsilon\). Ainsi \(f^{-1}\) est continue en \(y_0\).

    最后证明 \(f^{-1}\) 在 \(J\) 上连续。设 \(y_0 = f(x_0) \in J\)，\(\varepsilon > 0\)。先设 \(x_0\) 是 \(I\) 的内点。存在 \(x_1, x_2 \in I\) 使得 \(x_0 - \varepsilon < x_1 < x_0 < x_2 < x_0 + \varepsilon\)，于是 \(f(x_1) < y_0 < f(x_2)\)。令 \(\eta = \min(y_0 - f(x_1), f(x_2) - y_0) > 0\)。对一切满足 \(|y - y_0| < \eta\) 的 \(y \in J\)，有 \(f(x_1) < y < f(x_2)\)，由 \(f^{-1}\) 递增得 \(x_1 < f^{-1}(y) < x_2\)，特别地 \(|f^{-1}(y) - x_0| < \varepsilon\)。故 \(f^{-1}\) 在 \(y_0\) 处连续。
    {: .zh }

    Si \(x_0\) est une extrémité de \(I\), le même argument avec un seul point \(x_1\) (ou \(x_2\)) montre la continuité unilatérale correspondante de \(f^{-1}\) en \(y_0\). La fonction \(f^{-1}\) est donc continue sur \(J\).

    若 \(x_0\) 是 \(I\) 的端点，则只用一侧的点 \(x_1\)（或 \(x_2\)）作同样论证，便得到 \(f^{-1}\) 在 \(y_0\) 处相应的单侧连续性。因此 \(f^{-1}\) 在 \(J\) 上连续。
    {: .zh }

    <p class="cqfd">∎</p>

!!! danger "Théorème 6.5 : théorème des bornes atteintes<br><span class='zh-title'>定理 6.5：最值定理（théorème des bornes atteintes）</span>"

    Soit \(f : [a, b] \to \mathbb{R}\) une fonction continue sur \([a, b]\) où \(a < b\) sont deux nombres réels. Alors \(f\) est bornée sur \([a, b]\) et atteint ses bornes :

    设 \(f : [a, b] \to \mathbb{R}\) 是 \([a, b]\) 上的连续函数，其中 \(a < b\) 为实数。则 \(f\) 在 \([a, b]\) 上有界，并且取到其界值：
    {: .zh }

    \[
    \exists (x_{\min}, x_{\max}) \in [a, b]^2,\ \forall x \in [a, b],\ f(x_{\min}) \leqslant f(x) \leqslant f(x_{\max}).
    \]

En particulier, si \(f \in \mathcal{C}^0([a, b], \mathbb{R})\) alors \(f([a, b]) = [f(x_{\min}), f(x_{\max})]\).

特别地，若 \(f \in \mathcal{C}^0([a, b], \mathbb{R})\)，则 \(f([a, b]) = [f(x_{\min}), f(x_{\max})]\)。
{: .zh }

<strong>Démonstration.</strong> Montrons d'abord que \(f\) est bornée. Supposons par l'absurde que \(f\) ne soit pas majorée sur \([a, b]\). On construit des segments emboîtés \([a_n, b_n]\) sur lesquels \(f\) n'est pas majorée : on pose \([a_0, b_0] = [a, b]\) et, \([a_n, b_n]\) étant construit, on le coupe en son milieu \(m_n = (a_n + b_n)/2\) ; l'une au moins des deux moitiés \([a_n, m_n]\) et \([m_n, b_n]\) est telle que \(f\) n'y est pas majorée, et on la choisit pour \([a_{n+1}, b_{n+1}]\).

<strong>证明.</strong> 先证 \(f\) 有界。反设 \(f\) 在 \([a, b]\) 上无上界。构造 \(f\) 在其上无上界的嵌套区间 \([a_n, b_n]\)：令 \([a_0, b_0] = [a, b]\)；设 \([a_n, b_n]\) 已构造，取其中点 \(m_n = (a_n + b_n)/2\)，两半 \([a_n, m_n]\) 与 \([m_n, b_n]\) 中至少有一半使 \(f\) 在其上无上界，取它为 \([a_{n+1}, b_{n+1}]\)。
{: .zh }

Les suites \((a_n)\) et \((b_n)\) sont adjacentes : \((a_n)\) est croissante, \((b_n)\) est décroissante et \(b_n - a_n = (b-a)/2^n \to 0\). Elles convergent donc vers un même réel \(c \in [a, b]\). Pour chaque \(n\), comme \(f\) n'est pas majorée sur \([a_n, b_n]\), il existe \(x_n \in [a_n, b_n]\) tel que \(f(x_n) > n\). Or \(|x_n - c| \leqslant b_n - a_n \to 0\), donc \(x_n \to c\). Par continuité de \(f\) en \(c\), \(f(x_n) \to f(c)\), ce qui contredit \(f(x_n) > n \to +\infty\). Ainsi \(f\) est majorée sur \([a, b]\). En appliquant le même raisonnement à \(-f\), \(f\) est aussi minorée.

数列 \((a_n)\) 与 \((b_n)\) 相邻：\((a_n)\) 递增，\((b_n)\) 递减，且 \(b_n - a_n = (b-a)/2^n \to 0\)。故它们收敛到同一个实数 \(c \in [a, b]\)。对每个 \(n\)，由于 \(f\) 在 \([a_n, b_n]\) 上无上界，存在 \(x_n \in [a_n, b_n]\) 使得 \(f(x_n) > n\)。而 \(|x_n - c| \leqslant b_n - a_n \to 0\)，故 \(x_n \to c\)。由 \(f\) 在 \(c\) 处的连续性，\(f(x_n) \to f(c)\)，这与 \(f(x_n) > n \to +\infty\) 矛盾。因此 \(f\) 在 \([a, b]\) 上有上界。对 \(-f\) 作同样论证，可知 \(f\) 也有下界。
{: .zh }

Notons \(M = \sup_{x\in[a,b]} f(x) \in \mathbb{R}\). Montrons que \(M\) est atteint. On construit de même des segments emboîtés \([a_n, b_n]\) tels que \(\sup_{x\in[a_n,b_n]} f(x) = M\) : on part de \([a, b]\) et, à chaque étape, on choisit une moitié dont le supremum de \(f\) vaut encore \(M\) (l'une des deux le vérifie, car le supremum sur la réunion est le maximum des deux suprema).

记 \(M = \sup_{x\in[a,b]} f(x) \in \mathbb{R}\)。证明 \(M\) 能取到。同样构造嵌套区间 \([a_n, b_n]\)，使得 \(\sup_{x\in[a_n,b_n]} f(x) = M\)：从 \([a, b]\) 出发，每一步取 \(f\) 的上确界仍为 \(M\) 的那一半（两半中必有一半满足，因为并集上的上确界等于两个上确界的最大值）。
{: .zh }

Les suites \((a_n)\) et \((b_n)\) sont encore adjacentes et convergent vers un réel \(c \in [a, b]\). Pour chaque \(n \geqslant 1\), par définition du supremum, il existe \(x_n \in [a_n, b_n]\) tel que \(f(x_n) > M - 1/n\). Comme \(x_n \to c\), la continuité de \(f\) donne \(f(c) = \lim\limits_{n\to+\infty} f(x_n) = M\). Ainsi \(f\) atteint son maximum en \(c\). En appliquant ce qui précède à \(-f\), \(f\) atteint aussi son minimum.

数列 \((a_n)\) 与 \((b_n)\) 仍相邻，收敛到某个 \(c \in [a, b]\)。对每个 \(n \geqslant 1\)，由上确界的定义，存在 \(x_n \in [a_n, b_n]\) 使得 \(f(x_n) > M - 1/n\)。由于 \(x_n \to c\)，由连续性得 \(f(c) = \lim\limits_{n\to+\infty} f(x_n) = M\)。因此 \(f\) 在 \(c\) 处取到最大值。对 \(-f\) 应用前述结论，\(f\) 也取到最小值。
{: .zh }

<p class="cqfd">∎</p>

!!! warning "Vocabulaire clé<br><span class='zh-title'>第 6 节核心术语</span>"

    - <strong>méthode de dichotomie</strong>：二分法
    - <strong>théorème des valeurs intermédiaires</strong>：介值定理
    - <strong>valeur comprise entre \(\alpha\) et \(\beta\)</strong>：介于 \(\alpha\) 与 \(\beta\) 之间的值
    - <strong>corollaire</strong>：推论
    - <strong>image \(f(I)\)</strong>：像集 \(f(I)\)
    - <strong>fonction strictement monotone</strong>：严格单调函数
    - <strong>théorème de la bijection</strong>：双射定理
    - <strong>bijection réciproque \(f^{-1}\)</strong>：逆双射（反函数）\(f^{-1}\)
    - <strong>théorème des bornes atteintes</strong>：最值定理（界值可达定理）
    - <strong>atteindre ses bornes</strong>：取到其界值
    - <strong>de signe constant</strong>：符号不变
    - <strong>racine réelle</strong>：实根
    - <strong>courbe représentative</strong>：函数图像
    - <strong>suites adjacentes</strong>：相邻数列
    - <strong>segments emboîtés</strong>：嵌套区间
    - <strong>supremum (borne supérieure)</strong>：上确界
