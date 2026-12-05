---
title: TD6 级数引论解答
comments: true
---

# 第 6 次习题课　级数引论

<div class="lecture-hero">
<p class="lecture-hero__fr">TD n°6 — Introduction aux séries</p>
<p class="lecture-badge">ÉNONCÉ &amp; CORRIGÉ · 题目与参考解答</p>
<p class="lecture-hero__meta">中法对照讲义 · 由 LaTeX 源文件渲染</p>
</div>

!!! info "阅读说明"

    每段先列法语原文；其下缩进、带深蓝竖条的小字号段落为中文翻译。<strong>加粗</strong>为关键词，括号内为中文释义。

## Exercices à préparer <span class="heading-zh">课前准备练习</span>

### Exercice 1 <span class="heading-zh">练习 1</span>

<p class="exo-type">De la somme au terme　从和到通项</p>

Trouver le terme général de la série et sa somme si la suite \((S_n)\) de ses sommes partielles est donnée par
{: .fr-exo }

若级数的部分和数列 \((S_n)\) 由下式给出，求该级数的通项及其和：
{: .zh }

1. \(\displaystyle \forall n\in\mathbb{N}^*,\qquad S_n=\frac{n}{n+1}\)

2. \(\displaystyle \forall n\in\mathbb{N}^*,\qquad S_n=\frac{2^n-1}{2^n}\)

3. \(\displaystyle \forall n\in\mathbb{N}^*,\qquad S_n=\arctan n\)

4. \(\displaystyle \forall n\in\mathbb{N}^*,\qquad S_n=\frac{(-1)^n}{n}\)

!!! sol ""

    <strong>1.</strong> <strong>Solution.</strong> On a
    {: .fr-exo }

    <strong>解.</strong> 有
    {: .zh }

    \[
    u_1=S_1=\frac{1}{2},
    \]

    et pour \(n\geqslant2\),
    {: .fr-exo }

    且当 \(n\geqslant2\) 时，
    {: .zh }

    \[
    u_n=\frac{n}{n+1}-\frac{n-1}{n}
    =\frac{n^2-(n-1)(n+1)}{n(n+1)}
    =\frac{1}{n(n+1)}.
    \]

    La formule reste vraie pour \(n=1\). Donc
    {: .fr-exo }

    该式对 \(n=1\) 仍成立。因此
    {: .zh }

    \[
    \boxed{u_n=\frac{1}{n(n+1)}}.
    \]

    La somme de la série vaut
    {: .fr-exo }

    级数之和为
    {: .zh }

    \[
    \boxed{\sum_{n=1}^{+\infty}\frac{1}{n(n+1)}=\lim_{n\to+\infty}S_n=1}.
    \]

!!! sol ""

    <strong>2.</strong> <strong>Solution.</strong> On a
    {: .fr-exo }

    <strong>解.</strong> 有
    {: .zh }

    \[
    u_1=S_1=\frac{1}{2}.
    \]

    Pour \(n\geqslant2\),
    {: .fr-exo }

    当 \(n\geqslant2\) 时，
    {: .zh }

    \[
    u_n=\left(1-\frac{1}{2^n}\right)-\left(1-\frac{1}{2^{n-1}}\right)
    =\frac{1}{2^{n-1}}-\frac{1}{2^n}=\frac{1}{2^n}.
    \]

    La formule vaut encore pour \(n=1\). Donc
    {: .fr-exo }

    该式对 \(n=1\) 仍成立。因此
    {: .zh }

    \[
    \boxed{u_n=\frac{1}{2^n}}.
    \]

    La somme vaut
    {: .fr-exo }

    级数之和为
    {: .zh }

    \[
    \boxed{\sum_{n=1}^{+\infty}\frac{1}{2^n}=1}.
    \]

!!! sol ""

    <strong>3.</strong> <strong>Solution.</strong> On a
    {: .fr-exo }

    <strong>解.</strong> 有
    {: .zh }

    \[
    u_1=S_1=\arctan1=\frac{\pi}{4},
    \]

    puis pour tout \(n\geqslant2\)
    {: .fr-exo }

    且对任意 \(n\geqslant2\)，
    {: .zh }

    \[
    u_n=\arctan n-\arctan(n-1).
    \]

    D'où avec \(\arctan x+\arctan y=\arctan\frac{x+y}{1-xy}\) si \(1-xy>0\),
    {: .fr-exo }

    于是当 \(1-xy>0\) 时利用 \(\arctan x+\arctan y=\arctan\frac{x+y}{1-xy}\)，得
    {: .zh }

    \[
    u_n=\arctan\left(\frac{n-(n-1)}{1+n(n-1)}\right)
    =\arctan\left(\frac{1}{n^2-n+1}\right).
    \]

    Donc pour tout \(n\geqslant1\)
    {: .fr-exo }

    因此对任意 \(n\geqslant1\)
    {: .zh }

    \[
    \boxed{u_n=\arctan\left(\frac{1}{n^2-n+1}\right)}.
    \]

    La somme vaut
    {: .fr-exo }

    级数之和为
    {: .zh }

    \[
    \boxed{\sum_{n=1}^{+\infty}u_n=\lim_{n\to+\infty}\arctan n=\frac{\pi}{2}}.
    \]

!!! sol ""

    <strong>4.</strong> <strong>Solution.</strong> On a
    {: .fr-exo }

    <strong>解.</strong> 有
    {: .zh }

    \[
    u_1=S_1=-1.
    \]

    Pour \(n\geqslant2\),
    {: .fr-exo }

    当 \(n\geqslant2\) 时，
    {: .zh }

    \[
    u_n=\frac{(-1)^n}{n}-\frac{(-1)^{n-1}}{n-1}
    =(-1)^n\left(\frac{1}{n}+\frac{1}{n-1}\right)
    =(-1)^n\frac{2n-1}{n(n-1)}.
    \]

    Donc
    {: .fr-exo }

    因此
    {: .zh }

    \[
    \boxed{u_1=-1,\qquad u_n=(-1)^n\frac{2n-1}{n(n-1)}\quad(n\geqslant2)}.
    \]

    La somme de la série vaut
    {: .fr-exo }

    级数之和为
    {: .zh }

    \[
    \boxed{\sum_{n=1}^{+\infty}u_n=\lim_{n\to+\infty}S_n=0}.
    \]

### Exercice 2 <span class="heading-zh">练习 2</span>

<p class="exo-type">Séries télescopiques　裂项级数</p>

Trouver la somme des séries
{: .fr-exo }

求下列级数的和：
{: .zh }

1. \(\displaystyle \sum_{n=1}^{+\infty}\frac{2n+1}{n^2(n+1)^2}\)

2. \(\displaystyle \sum_{n=1}^{+\infty}\frac{n}{(2n-1)^2(2n+1)^2}\)

3. \(\displaystyle \sum_{n=1}^{+\infty}\frac{n-\sqrt{n^2-1}}{\sqrt{n(n+1)}}\)

4. \(\displaystyle \sum_{n=1}^{+\infty}\frac{1}{4n^2-1}\)

5. \(\displaystyle \sum_{n=1}^{+\infty}\frac{1}{(\sqrt n+\sqrt{n+1})\sqrt{n(n+1)}}\)

!!! sol ""

    <strong>1.</strong> <strong>Solution.</strong> On remarque que
    {: .fr-exo }

    <strong>解.</strong> 注意到
    {: .zh }

    \[
    \frac{2n+1}{n^2(n+1)^2}=\frac{1}{n^2}-\frac{1}{(n+1)^2}.
    \]

    Donc
    {: .fr-exo }

    因此
    {: .zh }

    \[
    \sum_{n=1}^{N}\frac{2n+1}{n^2(n+1)^2}
    =1-\frac{1}{(N+1)^2}\longrightarrow1.
    \]

    Ainsi,
    {: .fr-exo }

    于是
    {: .zh }

    \[
    \boxed{\sum_{n=1}^{+\infty}\frac{2n+1}{n^2(n+1)^2}=1}.
    \]

!!! sol ""

    <strong>2.</strong> <strong>Solution.</strong> On a
    {: .fr-exo }

    <strong>解.</strong> 有
    {: .zh }

    \[
    \frac{1}{(2n-1)^2}-\frac{1}{(2n+1)^2}
    =\frac{(2n+1)^2-(2n-1)^2}{(2n-1)^2(2n+1)^2}
    =\frac{8n}{(2n-1)^2(2n+1)^2}.
    \]

    Donc
    {: .fr-exo }

    因此
    {: .zh }

    \[
    \frac{n}{(2n-1)^2(2n+1)^2}
    =\frac{1}{8}\left(\frac{1}{(2n-1)^2}-\frac{1}{(2n+1)^2}\right).
    \]

    En sommant,
    {: .fr-exo }

    求和得
    {: .zh }

    \[
    \sum_{n=1}^{N}\frac{n}{(2n-1)^2(2n+1)^2}
    =\frac{1}{8}\left(1-\frac{1}{(2N+1)^2}\right)\longrightarrow\frac{1}{8}.
    \]

    Ainsi,
    {: .fr-exo }

    于是
    {: .zh }

    \[
    \boxed{\sum_{n=1}^{+\infty}\frac{n}{(2n-1)^2(2n+1)^2}=\frac{1}{8}}.
    \]

!!! sol ""

    <strong>3.</strong> <strong>Solution.</strong> Pour \(n\geqslant1\),
    {: .fr-exo }

    <strong>解.</strong> 当 \(n\geqslant1\) 时，
    {: .zh }

    \[
    \sqrt{\frac{n}{n+1}}-\sqrt{\frac{n-1}{n}}
    =\frac{n-\sqrt{n^2-1}}{\sqrt{n(n+1)}}.
    \]

    Ainsi,
    {: .fr-exo }

    于是
    {: .zh }

    \[
    \sum_{n=1}^{N}\frac{n-\sqrt{n^2-1}}{\sqrt{n(n+1)}}
    =\sum_{n=1}^{N}\left(\sqrt{\frac{n}{n+1}}-\sqrt{\frac{n-1}{n}}\right)
    =\sqrt{\frac{N}{N+1}}.
    \]

    Donc
    {: .fr-exo }

    因此
    {: .zh }

    \[
    \boxed{\sum_{n=1}^{+\infty}\frac{n-\sqrt{n^2-1}}{\sqrt{n(n+1)}}=1}.
    \]

!!! sol ""

    <strong>4.</strong> <strong>Solution.</strong> On a
    {: .fr-exo }

    <strong>解.</strong> 有
    {: .zh }

    \[
    \frac{1}{4n^2-1}=\frac{1}{(2n-1)(2n+1)}
    =\frac{1}{2}\left(\frac{1}{2n-1}-\frac{1}{2n+1}\right).
    \]

    En sommant,
    {: .fr-exo }

    求和得
    {: .zh }

    \[
    \sum_{n=1}^{N}\frac{1}{4n^2-1}
    =\frac{1}{2}\left(1-\frac{1}{2N+1}\right)\longrightarrow\frac{1}{2}.
    \]

    Ainsi,
    {: .fr-exo }

    于是
    {: .zh }

    \[
    \boxed{\sum_{n=1}^{+\infty}\frac{1}{4n^2-1}=\frac{1}{2}}.
    \]

!!! sol ""

    <strong>5.</strong> <strong>Solution.</strong> On a
    {: .fr-exo }

    <strong>解.</strong> 有
    {: .zh }

    \[
    \frac{1}{\sqrt n}-\frac{1}{\sqrt{n+1}}
    =\frac{\sqrt{n+1}-\sqrt n}{\sqrt{n(n+1)}}
    =\frac{1}{(\sqrt n+\sqrt{n+1})\sqrt{n(n+1)}}.
    \]

    Donc
    {: .fr-exo }

    因此
    {: .zh }

    \[
    \sum_{n=1}^{N}\frac{1}{(\sqrt n+\sqrt{n+1})\sqrt{n(n+1)}}
    =\sum_{n=1}^{N}\left(\frac{1}{\sqrt n}-\frac{1}{\sqrt{n+1}}\right)
    =1-\frac{1}{\sqrt{N+1}}.
    \]

    Ainsi,
    {: .fr-exo }

    于是
    {: .zh }

    \[
    \boxed{\sum_{n=1}^{+\infty}\frac{1}{(\sqrt n+\sqrt{n+1})\sqrt{n(n+1)}}=1}.
    \]

### Exercice 3 <span class="heading-zh">练习 3</span>

<p class="exo-type">Somme des 1/n2　\(1/n^2\) 之和 Somme des \(1/n^2\)</p>

Établir l'égalité
{: .fr-exo }

证明等式：
{: .zh }

\[
\sum_{n=1}^{+\infty}\frac{1}{(2n-1)^2}
=\frac{3}{4}\sum_{n=1}^{+\infty}\frac{1}{n^2}.
\]

!!! sol ""

    <strong>Solution.</strong> Notons
    {: .fr-exo }

    <strong>解.</strong> 记
    {: .zh }

    \[
    A=\sum_{n=1}^{+\infty}\frac{1}{(2n-1)^2},
    \qquad
    B=\sum_{n=1}^{+\infty}\frac{1}{n^2}.
    \]

    La série \(B\) converge. On sépare les termes pairs et impairs et on a alors, d'après la linéarité de la somme,
    {: .fr-exo }

    级数 \(B\) 收敛。把偶数项与奇数项分开，再由和的线性性，有
    {: .zh }

    \[
    B=\sum_{n=1}^{+\infty}\frac{1}{(2n)^2}+\sum_{n=1}^{+\infty}\frac{1}{(2n-1)^2}
    =\frac{1}{4}B+A.
    \]

    Donc
    {: .fr-exo }

    因此
    {: .zh }

    \[
    A=B-\frac{1}{4}B=\frac{3}{4}B.
    \]

    Ainsi,
    {: .fr-exo }

    于是
    {: .zh }

    \[
    \boxed{\sum_{n=1}^{+\infty}\frac{1}{(2n-1)^2}
    =\frac{3}{4}\sum_{n=1}^{+\infty}\frac{1}{n^2}}.
    \]

### Exercice 4 <span class="heading-zh">练习 4</span>

<p class="exo-type">Somme de séries factorielles　阶乘级数求和</p>

On veut calculer \(S=\displaystyle\sum_{n=0}^{+\infty}\frac{2n^3+1}{n!}\). (On rappelle que \(\displaystyle\sum_{n=0}^{+\infty}\frac{1}{n!}=e\).)
{: .fr-exo }

我们要计算 \(S=\displaystyle\sum_{n=0}^{+\infty}\frac{2n^3+1}{n!}\)。 （回忆：\(\displaystyle\sum_{n=0}^{+\infty}\frac{1}{n!}=e\)。）
{: .zh }

<strong>1.</strong> Trouver des réels \(A,B,C\) et \(D\) tels que
{: .fr-exo }

求实数 \(A,B,C,D\)，使得
{: .zh }

\[
2X^3+1=AX(X-1)(X-2)+BX(X-1)+CX+D.
\]

<strong>2.</strong> En déduire \(S\).
{: .fr-exo }

由此推出 \(S\)。
{: .zh }

!!! sol ""

    <strong>Solution.</strong> En développant,
    {: .fr-exo }

    <strong>解.</strong> 展开得
    {: .zh }

    \[
    AX(X-1)(X-2)+BX(X-1)+CX+D
    =AX^3+(-3A+B)X^2+(2A-B+C)X+D.
    \]

    Par identification avec \(2X^3+1\),
    {: .fr-exo }

    与 \(2X^3+1\) 比较系数，得
    {: .zh }

    \[
    A=2,\qquad -3A+B=0,\qquad 2A-B+C=0,\qquad D=1.
    \]

    Donc
    {: .fr-exo }

    因此
    {: .zh }

    \[
    \boxed{A=2,\qquad B=6,\qquad C=2,\qquad D=1}.
    \]

    Ainsi,
    {: .fr-exo }

    于是
    {: .zh }

    \[
    2X^3+1=2X(X-1)(X-2)+6X(X-1)+2X+1.
    \]

!!! sol ""

    <strong>Solution.</strong> D'après la linéarité de la somme,
    {: .fr-exo }

    <strong>解.</strong> 由和的线性性，
    {: .zh }

    \[
    \sum_{n=0}^{+\infty}\frac{2n^3+1}{n!}
    =2\sum_{n=3}^{+\infty}\frac{1}{(n-3)!}
    +6\sum_{n=2}^{+\infty}\frac{1}{(n-2)!}
    +2\sum_{n=1}^{+\infty}\frac{1}{(n-1)!}
    +\sum_{n=0}^{+\infty}\frac{1}{n!}
    =11e
    \]

    et
    {: .fr-exo }

    且
    {: .zh }

    \[
    \boxed{\sum_{n=0}^{+\infty}u_n=11e}.
    \]

### Exercice 5 <span class="heading-zh">练习 5</span>

<p class="exo-type">Comparaison à la série harmonique　与调和级数比较</p>

On considère une suite décroissante de réels positifs \((a_n)\) telle que la série correspondante \(\sum a_n\) est convergente.
{: .fr-exo }

考虑一个递减的正实数数列 \((a_n)\)，其对应级数 \(\sum a_n\) 收敛。
{: .zh }

<strong>1.</strong> Montrer que la suite \((S_{2n}-S_n)\) tend vers \(0\) où \(S_n\) désigne la somme partielle \(\sum_{k=0}^{n}a_k\).
{: .fr-exo }

证明数列 \((S_{2n}-S_n)\) 趋于 \(0\)，其中 \(S_n\) 表示部分和 \(\sum_{k=0}^{n}a_k\)。
{: .zh }

!!! sol ""

    <strong>Solution.</strong> La suite \((S_n)\) converge, car la série \(\sum a_n\) converge. Notons \(L\) sa limite. Alors
    {: .fr-exo }

    <strong>解.</strong> 数列 \((S_n)\) 收敛，因为级数 \(\sum a_n\) 收敛。记其极限为 \(L\)。则
    {: .zh }

    \[
    S_{2n}-S_n\longrightarrow L-L=0.
    \]

    Donc
    {: .fr-exo }

    因此
    {: .zh }

    \[
    \boxed{S_{2n}-S_n\longrightarrow0}.
    \]

<strong>2.</strong> Montrer que la suite \((na_n)\) tend vers \(0\).
{: .fr-exo }

证明数列 \((na_n)\) 趋于 \(0\)。
{: .zh }

!!! sol ""

    <strong>Solution.</strong> Comme \((a_n)\) est décroissante positive,
    {: .fr-exo }

    <strong>解.</strong> 由于 \((a_n)\) 递减且非负，
    {: .zh }

    \[
    S_{2n}-S_n=\sum_{k=n+1}^{2n}a_k\geqslant na_{2n}.
    \]

    Donc
    {: .fr-exo }

    因此
    {: .zh }

    \[
    0\leqslant na_{2n}\leqslant S_{2n}-S_n\longrightarrow0.
    \]

    Ainsi, d'après le théorème de limite par encadrement,
    {: .fr-exo }

    于是由夹逼定理，
    {: .zh }

    \[
    2na_{2n}\longrightarrow0.
    \]

    De plus, puisque \((a_n)\) est décroissante,
    {: .fr-exo }

    此外，由于 \((a_n)\) 递减，
    {: .zh }

    \[
    0\leqslant(2n+1)a_{2n+1}\leqslant(2n+1)a_{2n}
    =(2na_{2n})\frac{2n+1}{2n}\longrightarrow0.
    \]

    Les sous-suites \((2na_{2n})\) et \(((2n+1)a_{2n+1})\) tendent vers \(0\), donc
    {: .fr-exo }

    子列 \((2na_{2n})\) 与 \(((2n+1)a_{2n+1})\) 都趋于 \(0\)，因此
    {: .zh }

    \[
    \boxed{na_n\longrightarrow0}.
    \]

<strong>3.</strong> On veut montrer que la réciproque, si \((na_n)\) tend vers \(0\) alors \(\sum a_n\) est convergente, est fausse. On considère la série \(\sum\frac{1}{n\ln n}\).\\[3pt] Montrer que la série de terme général \(\left(\displaystyle\sum_{k=2^n+1}^{2^{n+1}}\frac{1}{k\ln k}\right)_{n\in\mathbb{N}}\) diverge et conclure.
{: .fr-exo }

我们要说明逆命题是假的：即「若 \((na_n)\) 趋于 \(0\)，则 \(\sum a_n\) 收敛」。 考虑级数 \(\sum\frac{1}{n\ln n}\)。\\[3pt] 证明通项为 \(\left(\displaystyle\sum_{k=2^n+1}^{2^{n+1}}\frac{1}{k\ln k}\right)_{n\in\mathbb{N}}\) 的级数发散，并得出结论。
{: .zh }

!!! sol ""

    <strong>Solution.</strong> On considère, pour \(n\geqslant0\),
    {: .fr-exo }

    <strong>解.</strong> 对 \(n\geqslant0\)，令
    {: .zh }

    \[
    b_n=\sum_{k=2^n+1}^{2^{n+1}}\frac{1}{k\ln k}.
    \]

    Pour \(k\in[\![2^n+1,2^{n+1}]\!]\), on a
    {: .fr-exo }

    当 \(k\in[\![2^n+1,2^{n+1}]\!]\) 时，有
    {: .zh }

    \[
    k\ln k\leqslant2^{n+1}(n+1)\ln2.
    \]

    Donc
    {: .fr-exo }

    因此
    {: .zh }

    \[
    \frac{1}{k\ln k}\geqslant\frac{1}{2^{n+1}(n+1)\ln2}.
    \]

    Par conséquent,
    {: .fr-exo }

    从而
    {: .zh }

    \[
    b_n\geqslant\frac{1}{(n+1)\ln2}\sum_{k=2^n+1}^{2^{n+1}}\frac{1}{2^{n+1}}
    =\frac{1}{2(n+1)\ln2}.
    \]

    Donc, par comparaison avec la série harmonique, la série \(\sum b_n\) diverge.
    {: .fr-exo }

    因此由与调和级数的比较，级数 \(\sum b_n\) 发散。
    {: .zh }

    On a pour \(N\in\mathbb{N}\), les séries à termes positifs \(\sum\frac{1}{n\ln n}\) et \(\sum b_n\) qui vérifient
    {: .fr-exo }

    对 \(N\in\mathbb{N}\)，正项级数 \(\sum\frac{1}{n\ln n}\) 与 \(\sum b_n\) 满足
    {: .zh }

    \[
    \sum_{k=2}^{2^{N+1}}\frac{1}{k\ln k}=\sum_{n=0}^{N}b_n.
    \]

    Donc la série \(\sum\frac{1}{n\ln n}\) diverge.
    {: .fr-exo }

    因此级数 \(\sum\frac{1}{n\ln n}\) 发散。
    {: .zh }

    Enfin, pour \(a_n=\frac{1}{n\ln n}\), on a
    {: .fr-exo }

    最后，取 \(a_n=\frac{1}{n\ln n}\)，有
    {: .zh }

    \[
    na_n=\frac{1}{\ln n}\longrightarrow0,
    \]

    alors que \(\sum a_n\) diverge. La réciproque est donc fausse.
    {: .fr-exo }

    而 \(\sum a_n\) 发散。因此逆命题是假的。
    {: .zh }

    \[
    \boxed{\text{La réciproque est fausse.}}
    \]

!!! warning "Vocabulaire clé&nbsp;&nbsp;重点词汇<br><span class='zh-title'>第一部分（Exercices à préparer）核心术语</span>"

    - <strong>terme général</strong>：通项
    - <strong>somme partielle</strong>：部分和
    - <strong>somme d'une série</strong>：级数之和
    - <strong>série télescopique</strong>：裂项级数
    - <strong>série géométrique</strong>：几何级数
    - <strong>série harmonique</strong>：调和级数
    - <strong>série factorielle</strong>：阶乘级数
    - <strong>linéarité de la somme</strong>：和的线性性
    - <strong>converger / diverger</strong>：收敛 / 发散
    - <strong>en sommant</strong>：求和
    - <strong>par identification</strong>：比较系数
    - <strong>développer</strong>：展开
    - <strong>réciproque</strong>：逆命题
    - <strong>théorème de limite par encadrement</strong>：夹逼定理
    - <strong>théorème de sommation des équivalents positifs</strong>：正项等价量求和定理
    - <strong>en déduire</strong>：由此推出

## Exercices supplémentaires <span class="heading-zh">补充练习</span>

### Exercice 6 <span class="heading-zh">练习 6</span>

<p class="exo-type">Perturbation par permutation　置换扰动</p>

Soit \((a_n)_{n\geqslant1}\) une suite à termes positifs telle que la série \(\sum a_n^2\) est convergente. Soit \(\sigma\) une bijection de \(\mathbb{N}^*\) dans lui-même.
{: .fr-exo }

设 \((a_n)_{n\geqslant1}\) 为各项为正的数列，且级数 \(\sum a_n^2\) 收敛。 设 \(\sigma\) 是 \(\mathbb{N}^*\) 到自身的双射。
{: .zh }

<strong>1.</strong> Montrer que la série \(\sum a_{\sigma(n)}^2\) converge vers la même somme que \(\sum a_n^2\).
{: .fr-exo }

证明级数 \(\sum a_{\sigma(n)}^2\) 收敛于与 \(\sum a_n^2\) 相同的和。
{: .zh }

!!! sol ""

    <strong>Solution.</strong> Notons
    {: .fr-exo }

    <strong>解.</strong> 记
    {: .zh }

    \[
    T=\sum_{n=1}^{+\infty}a_n^2.
    \]

    Soit \(n\in\mathbb{N}^*\), si on note \(M=\max\limits_{1\leqslant i\leqslant n}\sigma(i)\), on a
    {: .fr-exo }

    设 \(n\in\mathbb{N}^*\)，记 \(M=\max\limits_{1\leqslant i\leqslant n}\sigma(i)\)，则
    {: .zh }

    \[
    \sum_{i=1}^{n}a_{\sigma(i)}^2\leqslant\sum_{k=1}^{M}a_k^2\leqslant T.
    \]

    Donc la série \(\sum a_{\sigma(n)}^2\) croissante et majorée par \(T\), converge d'après le théorème de la limite monotone. De plus, sa somme est majorée par \(T\). En appliquant le même argument à la bijection réciproque \(\sigma^{-1}\), on obtient l'inégalité inverse. Ainsi,
    {: .fr-exo }

    因此级数 \(\sum a_{\sigma(n)}^2\) 递增且以 \(T\) 为上界，由单调极限定理收敛。 此外，其和以 \(T\) 为上界。对逆双射 \(\sigma^{-1}\) 应用同样的论证，得到反向不等式。 于是
    {: .zh }

    \[
    \boxed{\sum_{n=1}^{+\infty}a_{\sigma(n)}^2=\sum_{n=1}^{+\infty}a_n^2}.
    \]

<strong>2.</strong> Montrer que \(\forall x,y\in\mathbb{R}\), \(|xy|\leqslant\frac{1}{2}(x^2+y^2)\). En déduire que la série \(\sum a_na_{\sigma(n)}\) converge.
{: .fr-exo }

证明 \(\forall x,y\in\mathbb{R}\)，\(|xy|\leqslant\frac{1}{2}(x^2+y^2)\)。 由此推出级数 \(\sum a_na_{\sigma(n)}\) 收敛。
{: .zh }

!!! sol ""

    <strong>Solution.</strong> On a \(x^2+y^2-2|xy|=(|x|-|y|)^2\geqslant0\).
    {: .fr-exo }

    <strong>解.</strong> 有 \(x^2+y^2-2|xy|=(|x|-|y|)^2\geqslant0\)。
    {: .zh }

    On écrit que \(a_na_{\sigma(n)}\leqslant\frac{1}{2}(a_n^2+a_{\sigma(n)}^2)\) et on majore les sommes partielles par \(\displaystyle\sum_{n=1}^{+\infty}a_n^2\).
    {: .fr-exo }

    写出 \(a_na_{\sigma(n)}\leqslant\frac{1}{2}(a_n^2+a_{\sigma(n)}^2)\)，并用 \(\displaystyle\sum_{n=1}^{+\infty}a_n^2\) 控制部分和。
    {: .zh }

<strong>3.</strong> Montrer que \(\displaystyle\sum_{n=1}^{+\infty}a_na_{\sigma(n)} \leqslant\sum_{n=1}^{+\infty}a_n^2\). Dans quel cas y a-t-il égalité ?
{: .fr-exo }

证明 \(\displaystyle\sum_{n=1}^{+\infty}a_na_{\sigma(n)} \leqslant\sum_{n=1}^{+\infty}a_n^2\)。 在什么情况下取等号？
{: .zh }

!!! sol ""

    <strong>Solution.</strong> On remarque que
    {: .fr-exo }

    <strong>解.</strong> 注意到
    {: .zh }

    \[
    \sum_{n=1}^{+\infty}a_n^2-\sum_{n=1}^{+\infty}a_na_{\sigma(n)}
    =\frac{1}{2}\left(\sum_{n=1}^{+\infty}a_n^2
    -2\sum_{n=1}^{+\infty}a_na_{\sigma(n)}
    +\sum_{n=1}^{+\infty}a_{\sigma(n)}^2\right)
    =\frac{1}{2}\sum_{n=1}^{+\infty}(a_n-a_{\sigma(n)})^2.
    \]

    Donc on a égalité ssi \(a_n=a_{\sigma(n)}\), c'est-à-dire ssi \(a_n\mapsto a_{\sigma(n)}\) laisse la suite \((a_n)\) inchangée.
    {: .fr-exo }

    因此等号成立当且仅当 \(a_n=a_{\sigma(n)}\)，即映射 \(a_n\mapsto a_{\sigma(n)}\) 使数列 \((a_n)\) 保持不变。
    {: .zh }

    \[
    \boxed{\sum_{n=1}^{+\infty}a_na_{\sigma(n)}
    \leqslant\sum_{n=1}^{+\infty}a_n^2}.
    \]

### Exercice 7 <span class="heading-zh">练习 7</span>

<p class="exo-type">Séries géométriques　几何级数</p>

Soient \((a,b)\in\mathbb{C}^2\) tels que \(|a|<1\) et \(|b|<1\). Prouver que
{: .fr-exo }

设 \((a,b)\in\mathbb{C}^2\) 满足 \(|a|<1\) 且 \(|b|<1\)，证明
{: .zh }

\[
\begin{cases}
\dfrac{1}{(1-a)(1-b)}
=\displaystyle\sum_{n=0}^{+\infty}\frac{a^{n+1}-b^{n+1}}{a-b}
& \text{si } a\neq b,\\[16pt]
\dfrac{1}{(1-a)^2}
=\displaystyle\sum_{n=0}^{+\infty}(n+1)a^n
& \text{si } a=b.
\end{cases}
\]

(On pourra multiplier par \(1-a\) et simplifier.)
{: .fr-exo }

（可将等式乘以 \(1-a\) 后化简。）
{: .zh }

!!! sol ""

    <strong>Solution.</strong> Puisque \(|a|<1\) et \(|b|<1\), d'après la formule classique pour les séries géométriques, on a
    {: .fr-exo }

    <strong>解.</strong> 由于 \(|a|<1\) 且 \(|b|<1\)，由几何级数的经典公式，有
    {: .zh }

    \[
    \frac{1}{1-a}=\sum_{n\geqslant0}a^n
    \qquad\text{et}\qquad
    \frac{1}{1-b}=\sum_{n\geqslant0}b^n.
    \]

    Si \(a\neq b\), on a par linéarité de la somme,
    {: .fr-exo }

    若 \(a\neq b\)，由和的线性性，
    {: .zh }

    \[
    \sum_{n=0}^{+\infty}\frac{a^{n+1}-b^{n+1}}{a-b}
    =\frac{a}{a-b}\sum_{n\geq0}a^n-\frac{b}{a-b}\sum_{n\geq0}b^n
    =\frac{a}{a-b}\cdot\frac{1}{1-a}-\frac{b}{a-b}\cdot\frac{1}{1-b}
    \]

    \[
    =\frac{1}{a-b}\left(\frac{a}{1-a}-\frac{b}{1-b}\right)
    =\frac{1}{(1-a)(1-b)}.
    \]

    Si \(a=b\), alors pour \(N\in\mathbb{N}\), en multipliant la somme partielle par \(1-a\),
    {: .fr-exo }

    若 \(a=b\)，则对 \(N\in\mathbb{N}\)，把部分和乘以 \(1-a\)，得
    {: .zh }

    \[
    (1-a)\sum_{n=0}^{N}(n+1)a^n
    =\sum_{n=0}^{N}(n+1)a^n-\sum_{n=0}^{N}(n+1)a^{n+1}
    =1+\sum_{n=1}^{N}a^n-(N+1)a^{N+1}
    \]

    \[
    =\frac{1-a^{N+1}}{1-a}-(N+1)a^{N+1}.
    \]

    D'où en passant à la limite \(N\to+\infty\)
    {: .fr-exo }

    于是令 \(N\to+\infty\) 取极限，得
    {: .zh }

    \[
    (1-a)\sum_{n=0}^{+\infty}(n+1)a^n=\frac{1}{1-a}
    \]

    c'est-à-dire
    {: .fr-exo }

    即
    {: .zh }

    \[
    \boxed{\sum_{n=0}^{+\infty}(n+1)a^n=\frac{1}{(1-a)^2}}.
    \]

### Exercice 8 <span class="heading-zh">练习 8</span>

<p class="exo-type">Série à termes positifs　正项级数</p>

Prouver que si une série à termes positifs \(\displaystyle\sum_{n=1}^{+\infty}a_n\) converge, alors \(\displaystyle\sum_{n=1}^{+\infty}(\alpha^{a_n}-1)\), où \(\alpha>1\), converge aussi.
{: .fr-exo }

证明：若正项级数 \(\displaystyle\sum_{n=1}^{+\infty}a_n\) 收敛，则 \(\displaystyle\sum_{n=1}^{+\infty}(\alpha^{a_n}-1)\)（其中 \(\alpha>1\)）也收敛。
{: .zh }

!!! sol ""

    <strong>Solution.</strong> La série \(\sum a_n\) converge, donc \(a_n\to0\), et
    {: .fr-exo }

    <strong>解.</strong> 级数 \(\sum a_n\) 收敛，故 \(a_n\to0\)，且
    {: .zh }

    \[
    \ln\left(\alpha^{a_n}\right)=a_n\ln\alpha\longrightarrow0
    \]

    Le développement limité de \(\exp\) en \(0\) donne
    {: .fr-exo }

    \(\exp\) 在 \(0\) 处的展开给出
    {: .zh }

    \[
    e^{a_n\ln\alpha}=1+a_n\ln\alpha+o(a_n)
    \]

    On a donc \((\alpha^{a_n}-1)\sim a_n\ln\alpha\) terme positif d'une série convergente. D'après le théorème de sommation des équivalents positifs, la série
    {: .fr-exo }

    因此 \((\alpha^{a_n}-1)\sim a_n\ln\alpha\)，是收敛级数的正项。由正项等价量求和定理，级数
    {: .zh }

    \[
    \boxed{\sum(\alpha^{a_n}-1)\ \text{converge}}.
    \]

!!! warning "Vocabulaire clé&nbsp;&nbsp;重点词汇<br><span class='zh-title'>第二部分（Exercices supplémentaires）核心术语</span>"

    - <strong>perturbation par permutation</strong>：置换扰动
    - <strong>permutation</strong>：置换
    - <strong>bijection</strong>：双射
    - <strong>série à termes positifs</strong>：正项级数
    - <strong>suite décroissante</strong>：递减数列
    - <strong>théorème de la limite monotone</strong>：单调极限定理
    - <strong>inégalité triangulaire</strong>：三角不等式
    - <strong>terme positif</strong>：正项
    - <strong>dans quel cas</strong>：在什么情况下
    - <strong>égalité</strong>：等号；相等
    - <strong>laisser invariante</strong>：使……保持不变
    - <strong>théorème de sommation des équivalents positifs</strong>：正项等价量求和定理
