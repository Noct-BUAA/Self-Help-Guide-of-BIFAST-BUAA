---
title: 动电学 TD1 电荷输运解答
comments: true
---

# 动电学 TD 1　电荷输运

<div class="lecture-hero">
<p class="lecture-hero__fr">TD 1 — Transport de charges · Corrigé</p>
<p class="lecture-badge">CORRIGÉ · 教师解答</p>
<p class="lecture-hero__meta">中法对照讲义 · 动电学与电路</p>
</div>

!!! info "阅读说明"

    本页依据 Maël BALLUET 老师的《Électrocinétique et circuits électriques》习题课订正版（第 1–11 页）逐题整理。法语解答采用教师原文，中文译文紧随其后，公式按原稿顺序排版。

## Exercice 1 : Questions de cours <span class="heading-zh">练习 1：课程思考题</span>

1. Dans un matériau métallique, quels sont les porteurs de charges mobiles responsables du courant électrique ?

    在金属材料中，负责传导电流的可移动电荷载流子是什么？
    {: .zh }

2. Lorsqu'on ferme l'interrupteur connecté à une ampoule, les électrons voyagent presque instantanément de l'interrupteur à l'ampoule. Vrai ou faux ?

    当闭合与灯泡相连的开关时，电子几乎瞬间从开关运动到灯泡。对还是错？
    {: .zh }

3. La vitesse de dérive est toujours orientée dans le sens de la densité de courant. Vrai ou faux ?

    漂移速度总是沿着电流密度的方向。对还是错？
    {: .zh }

4. Le champ électrique est toujours orienté dans le sens de la densité de courant. Vrai ou faux ?

    电场总是沿着电流密度的方向。对还是错？
    {: .zh }

5. Le champ électrique est nul dans un conducteur lorsqu'un courant y circule. Vrai ou faux ?

    当导体中有电流流过时，导体内部的电场为零。对还是错？
    {: .zh }

6. Un fil de cuivre et un fil d'aluminium de même longueur et de même diamètre sont traversés par le même courant. Dans lequel des deux fils l'intensité du champ électrique est-elle la plus grande ?

    一根铜导线和一根铝导线长度相同、直径相同，通过相同的电流。哪根导线中的电场强度更大？
    {: .zh }

!!! sol ""

    <strong>1.</strong> Correction. Les électrons libres sont les porteurs de charges mobiles dans un métal. Tous les électrons ne sont pas mobiles.

    自由电子是金属中可移动的载流子。并非所有电子都能移动。
    {: .zh }

    <strong>2.</strong> Correction. Faux. Leur vitesse de dérive est de l’ordre de quelques dixièmes de millimètres par secondes. Ils mettent plusieurs heures à parcourir un fil de 1 m. En revanche, le champ électrique se propage dans le conducteur à une fraction de la vitesse de la lumière dans le vide, mettant ainsi en mouvement les électrons déjà présent dans l’ampoule permettant ainsi de l’allumer quasiment instantanément.

    错。电子的漂移速度约为每秒零点几毫米，走完一米导线需要数小时。电场在导体中的传播速度可达真空光速的几分之一，能使灯泡内原有的电子运动起来，因此灯泡几乎瞬间就亮了。
    {: .zh }

    <strong>3.</strong> Correction. Faux. Lorsque les porteurs de charge sont négatifs, la densité de courant est dans le sens opposée à la vitesse de dérive : \(\vec J=-ne\vec v_d\).

    错。载流子带负电时，电流密度的方向与漂移速度相反，即 \(\vec J=-ne\vec v_d\)。
    {: .zh }

    <strong>4.</strong> Correction. Vrai. La conductivité et la résistivité sont des grandeurs positives. Donc d’après la loi d’Ohm microscopique \(\vec J=\sigma\vec E\), le champ électrique est orienté dans le sens de la densité de courant, peu importe si les charges mobiles sont positives ou négatives.

    对。电导率与电阻率都是正量。根据微观欧姆定律 \(\vec J=\sigma\vec E\)，无论移动电荷带正电还是负电，电场都与电流密度同向。
    {: .zh }

    <strong>5.</strong> Correction. Faux. Le champ électrique n’est nul que dans un conducteur à l’équilibre. Si un courant circule dans un conducteur réel, d’après la loi d’Ohm microscopique \(\vec E=\rho\vec J\), un champ électrique est présent. On peut en revanche noter que le champ électrique est nulle dans un conducteur idéal, même si un courant circule, car sa résistivité est nulle.

    错。只有处于平衡状态的导体内部电场才为零。实际导体中有电流时，根据微观欧姆定律 \(\vec E=\rho\vec J\)，内部存在电场。理想导体的电阻率为零，所以即使有电流通过，内部电场仍为零。
    {: .zh }

    <strong>6.</strong> Correction. La résistivité de l’aluminium est supérieure à celle du cuivre. Donc d’après la loi d’Ohm microscopique \(\vec E=\rho\vec J\), le champ électrique est plus important dans l’aluminium que dans le cuivre pour une même densité de courant.

    铝的电阻率比铜大。因此由微观欧姆定律 \(\vec E=\rho\vec J\) 可知，电流密度相同时，铝中的电场比铜中的强。
    {: .zh }

!!! warning "Vocabulaire clé &nbsp;&nbsp; 重点词汇<br><span class='zh-title'>练习 1 核心术语</span>"

    - <strong>porteurs de charges mobiles</strong>：可移动电荷载流子
    - <strong>électrons libres</strong>：自由电子
    - <strong>vitesse de dérive</strong>：漂移速度
    - <strong>densité de courant</strong>：电流密度
    - <strong>sens conventionnel du courant</strong>：电流的约定方向
    - <strong>interrupteur / ampoule</strong>：开关 / 灯泡
    - <strong>conductivité</strong>：电导率
    - <strong>équilibre électrostatique</strong>：静电平衡
    - <strong>loi d'Ohm microscopique</strong>：微观欧姆定律

## Exercice 2 : Courant électrique dans un câble en aluminium <span class="heading-zh">练习 2：铝电缆中的电流</span>

À température ambiante, l'aluminium a trois électrons libres par atome. La masse volumique de l'aluminium \(\rho_m\) est de \(2{,}70\times10^{3}\)&nbsp;kg&nbsp;m\(^{-3}\), et sa masse molaire \(M=26{,}98\)&nbsp;g&nbsp;mol\(^{-1}\). Nous rappelons la constante d'Avogadro \(N_A=6{,}02\times10^{23}\)&nbsp;mol\(^{-1}\).

在室温下，铝每个原子有三个自由电子。铝的密度 \(\rho_m=2{,}70\times10^{3}\)&nbsp;kg&nbsp;m\(^{-3}\)，摩尔质量 \(M=26{,}98\)&nbsp;g&nbsp;mol\(^{-1}\)。阿伏伽德罗常数 \(N_A=6{,}02\times10^{23}\)&nbsp;mol\(^{-1}\)。
{: .zh }

1. Déterminez \(n\), le nombre d'électrons libres par unité de volume.

    求单位体积内的自由电子数 \(n\)。
    {: .zh }

2. On considère un fil d'aluminium cylindrique de rayon \(r=0{,}7\)&nbsp;mm et de longueur \(L=3\)&nbsp;m, traversé par un courant uniforme et constant de \(10\)&nbsp;A. Combien de temps faut-il à un électron (en moyenne) pour traverser toute la longueur du fil ?

    考虑半径 \(r=0{,}7\)&nbsp;mm、长度 \(L=3\)&nbsp;m 的圆柱形铝导线，通过 \(10\)&nbsp;A 的均匀恒定电流。一个电子（平均而言）穿过整根导线需要多长时间？
    {: .zh }

3. On rappelle la conductivité de l'aluminium \(\sigma=3{,}5\times10^{7}\)&nbsp;S&nbsp;m\(^{-1}\). En déduire le temps moyen \(\tau\) entre les collisions des électrons avec le noyau des atomes.

    已知铝的电导率 \(\sigma=3{,}5\times10^{7}\)&nbsp;S&nbsp;m\(^{-1}\)。由此求电子与原子核碰撞之间的平均时间 \(\tau\)。
    {: .zh }

4. Calculer le module du champ électrique \(\vec{E}\) et déterminer son sens par rapport au courant électrique.

    计算电场 \(\vec{E}\) 的大小，并确定其相对于电流的方向。
    {: .zh }

!!! sol ""

    <strong>1.</strong> Correction. Le nombre d’électrons libres est proportionnelle au nombre d’atomes d’aluminium, donc on calcul d’abord le nombre \(n_{a}\) d’atomes par unité de volume :

    自由电子数与铝原子数成正比，先算单位体积内的原子数 \(n_a\)。
    {: .zh }

    \[
    \begin{aligned}
    n_a&=\left(\frac{\text{nombre d’atomes}}{\text{masse}}\right)\left(\frac{\text{masse}}{\text{volume}}\right) \\
    &=\left(\frac{\text{nombre d’atomes}}{\text{nombre de moles}}\right)\left(\frac{\text{nombre de moles}}{\text{masse}}\right)\left(\frac{\text{masse}}{\text{volume}}\right) \\
    &=N_A\frac1M\rho_m
    \end{aligned}
    \]

    L’aluminium a trois électrons libres par atome, donc :

    每个铝原子提供三个自由电子，故
    {: .zh }

    \[
    \begin{aligned}
    n&=3n_a \\
    &=\frac{3N_A\rho_m}{M} \\
    &=\frac{3\times(6{,}02\times10^{23}\,\mathrm{mol^{-1}})\times(2{,}70\times10^3\,\mathrm{kg\,m^{-3}})}{26{,}98\times10^{-3}\,\mathrm{kg\,mol^{-1}}} \\
    &=1{,}81\times10^{29}\,\mathrm{m^{-3}}
    \end{aligned}
    \]

    <strong>2.</strong> Correction. Le courant est uniforme dans le conducteur. On peux donc calculer le module de la densité de courant :

    导体中的电流分布均匀，因此可求出电流密度的大小。
    {: .zh }

    \[
    J=\frac IS
    \]

    La charge d’un électron est \(q=-e\). Ainsi, on peut calculer le module de la vitesse de dérive :

    电子的电荷为 \(q=-e\)，由此可求出漂移速度的大小。
    {: .zh }

    \[
    \begin{aligned}
    J&=nev_d \\
    v_d&=\frac J{ne} \\
    &=\frac I{nSe}
    \end{aligned}
    \]

    Le fil est cylindrique, donc l’aire de la section est \(S=\pi r^2\). À partir de la vitesse de dérive \(v_{d}\) et de la longueur L du fil, on peut déterminer le temps \(\Delta t\) nécessaire moyen pour un électron pour traverser le fil :

    导线呈圆柱形，横截面积为 \(S=\pi r^2\)。由漂移速度 \(v_d\) 和导线长度 \(L\) 可求得一个电子穿过导线所需的平均时间 \(\Delta t\)。
    {: .zh }

    \[
    \begin{aligned}
    \Delta t&=\frac L{v_d} \\
    &=\frac{\pi nr^2 Le}I \\
    &=\frac{\pi\times(1{,}81\times10^{29}\,\mathrm{m^{-3}})\times(7{,}0\times10^{-4}\,\mathrm m)^2\times(3{,}0\,\mathrm m)\times1{,}6\times10^{-19}\,\mathrm C}{10\,\mathrm A} \\
    &\approx1{,}3\times10^4\,\mathrm s \\
    &\approx3{,}6\,\mathrm h
    \end{aligned}
    \]

    <strong>3.</strong> Correction. On peut calculer le temps moyen τ entre les collisions à partir de la conductivité σ d’un conducteur métallique :

    由金属导体的电导率 \(\sigma\) 可以计算两次碰撞之间的平均时间 \(\tau\)。
    {: .zh }

    \[
    \begin{aligned}
    \sigma&=\frac{ne^2\tau}{m_e} \\
    \tau&=\frac{\sigma m_e}{ne^2} \\
    &=\frac{(3{,}5\times10^7\,\mathrm{S\,m^{-1}})\times(9{,}1\times10^{-31}\,\mathrm{kg})}{(1{,}81\times10^{29}\,\mathrm{m^{-3}})\times(1{,}6\times10^{-19}\,\mathrm C)^2} \\
    &\approx6{,}9\times10^{-15}\,\mathrm s \\
    &\approx6{,}9\,\mathrm{fs}
    \end{aligned}
    \]

    <strong>4.</strong> Correction. On utilise la loi d’Ohm microscopique pour calculer le module du champ E :

    用微观欧姆定律计算电场强度 \(E\) 的大小。
    {: .zh }

    \[
    \begin{aligned}
    J&=\sigma E \\
    E&=\frac J\sigma \\
    &=\frac I{\pi r^2\sigma} \\
    &=\frac{10\,\mathrm A}{\pi\times(7{,}0\times10^{-4}\,\mathrm m)^2\times(3{,}5\times10^7\,\mathrm{S\,m^{-1}})} \\
    &\approx0{,}19\,\mathrm{V\,m^{-1}}
    \end{aligned}
    \]

!!! warning "Vocabulaire clé &nbsp;&nbsp; 重点词汇<br><span class='zh-title'>练习 2 核心术语</span>"

    - <strong>masse volumique</strong>：密度（体积质量）
    - <strong>masse molaire</strong>：摩尔质量
    - <strong>constante d'Avogadro</strong>：阿伏伽德罗常数
    - <strong>nombre d'électrons libres par unité de volume</strong>：单位体积自由电子数
    - <strong>section</strong>：截面积
    - <strong>vitesse de dérive</strong>：漂移速度
    - <strong>temps moyen entre deux collisions</strong>：两次碰撞间的平均时间
    - <strong>module du champ électrique</strong>：电场大小
    - <strong>sens conventionnel du courant</strong>：电流的约定方向

## Exercice 3 : Mouvement des électrons dans un champ électrique variable <span class="heading-zh">练习 3：变化电场中电子的运动</span>

Un conducteur métallique est soumis à un champ électrique uniforme \(\vec{E}=E(t)\vec{n}\). \(E(t)\) croît linéairement jusqu'à \(E_0\) pour \(0\leqslant t\leqslant T\), puis est nul pour \(t\geqslant T\).

金属导体受到均匀电场 \(\vec{E}=E(t)\vec{n}\) 的作用。\(E(t)\) 在 \(0\leqslant t\leqslant T\) 内线性增大到 \(E_0\)，之后为零。
{: .zh }

\[
E(t)=
\begin{cases}
E_0\,\dfrac{t}{T}, & 0\leqslant t\leqslant T,\\[6pt]
0, & t>T.
\end{cases}
\]

\(T\) et \(E_0\) sont des constantes strictement positives. Les porteurs de charge sont des électrons de masse \(m_e\) et de charge \(q=-e\).

\(T\) 与 \(E_0\) 为严格正的常数。载流子是质量为 \(m_e\)、电荷为 \(q=-e\) 的电子。
{: .zh }

### 3.1　Étude du mouvement <span class="heading-zh">运动研究</span>

Dans un premier temps, on néglige les collisions entre les électrons et le noyau des atomes.

首先忽略电子与原子核之间的碰撞。
{: .zh }

1. Déterminer l'accélération des électrons en fonction de \(q\), \(m_e\) et \(\vec{E}\).

    用 \(q\)、\(m_e\) 和 \(\vec{E}\) 表示电子的加速度。
    {: .zh }

2. Déterminer leur vitesse \(\vec{v}\) en fonction du temps. On considère leur vitesse initiale nulle.

    求速度 \(\vec{v}(t)\)。设初速度为零。
    {: .zh }

!!! sol ""

    <strong>1.</strong> Correction. La force \(\vec F\) exercée par un champ électrique \(\vec E\) sur une charge q est : \(\vec F=q\vec E\). D’après la seconde loi de Newton : \(\vec F=m\vec a\). Donc :

    电场 \(\vec E\) 对电荷 \(q\) 的作用力为 \(\vec F=q\vec E\)。由牛顿第二定律 \(\vec F=m\vec a\)，得
    {: .zh }

    \[
    \begin{aligned}
    m_e\vec a&=q\vec E \\
    \vec a&=\frac{d\vec v}{dt} \\
    &=\frac{q\vec E}{m_e}
    \end{aligned}
    \]

    <strong>2.</strong> Correction. On a \(\vec E=E(t)\vec n\). Donc on peut noter \(\vec v=v(t)\vec n\). Pour \(0\le t\le T\) :

    由 \(\vec E=E(t)\vec n\)，可写出 \(\vec v=v(t)\vec n\)。当 \(0\le t\le T\) 时，
    {: .zh }

    \[
    \begin{aligned}
    \frac{dv(t)}{dt}&=\frac{qE(t)}{m_e} \\
    &=\frac{qE_0t}{m_eT} \\
    v(t)&=\frac{qE_0t^2}{2m_eT}+C
    \end{aligned}
    \]

    La vitesse initiale est nulle. On a v(0) = C = 0. Donc :

    初速度为零，即 \(v(0)=C=0\)，故
    {: .zh }

    \[
    v(t)=\frac{qE_0t^2}{2m_eT}
    \]

    Pour t > T :

    当 \(t>T\) 时，
    {: .zh }

    \[
    \begin{aligned}
    \frac{dv(t)}{dt}&=\frac{qE(t)}{m_e} \\
    &=0 \\
    v(t)&=C
    \end{aligned}
    \]

    On calcul C afin que la vitesse v(t) soit continue :

    由速度 \(v(t)\) 连续确定 \(C\)。
    {: .zh }

    \[
    \begin{aligned}
    v(T)&=\frac{qE_0T^2}{2m_eT}=C \\
    C&=\frac{qE_0T}{2m_e}
    \end{aligned}
    \]

    Donc :

    因此
    {: .zh }

    \[
    v(t)=\frac{qE_0T}{2m_e}
    \]

    Finalement :

    最终得到
    {: .zh }

    \[
    v(t)=\begin{cases}\frac{qE_0t^2}{2m_eT},&0\le t\le T,\\\frac{qE_0T}{2m_e},&t>T.\end{cases}
    \]

### 3.2　Modèle de Drude <span class="heading-zh">Drude 模型</span>

Dans un métal réel, les électrons subissent des collisions avec le noyau des atomes. On note \(\Gamma\vec{v}\) la force de frottement entre les électrons et les noyaux, s'opposant à la force \(\vec{F}\) créée par le champ électrique \(\vec{E}\) sur les électrons.

在真实金属中，电子会与原子核发生碰撞。记 \(\Gamma\vec{v}\) 为电子与原子核之间的摩擦力，它与电场 \(\vec{E}\) 对电子产生的力 \(\vec{F}\) 方向相反。
{: .zh }

**3.** Donner la relation entre l'accélération, la force de frottement \(\Gamma\vec{v}\), \(q\), \(m_e\) et \(\vec{E}\), sous la forme d'une équation différentielle du premier ordre. Pour rappel, cette équation doit être de la forme \(v'(t)+a(t)v(t)=b(t)\). On considère aussi une constante de temps \(\tau=\dfrac{m_e}{\Gamma}\).

**3.** 给出加速度、摩擦力 \(\Gamma\vec{v}\)、\(q\)、\(m_e\) 与 \(\vec{E}\) 之间的关系，写成一阶微分方程。该方程应具有形式 \(v'(t)+a(t)v(t)=b(t)\)。并设时间常数 \(\tau=\dfrac{m_e}{\Gamma}\)。
{: .zh }

**4.** Déterminer l'expression de la vitesse \(\vec{v}\) de l'électron pour \(0\leqslant t\leqslant T\) : on cherche une solution générale de la forme \(\vec{v}=\vec{v}_h+\vec{v}_p\).

**4.** 求 \(0\leqslant t\leqslant T\) 时电子速度 \(\vec{v}\) 的表达式：寻求 \(\vec{v}=\vec{v}_h+\vec{v}_p\) 形式的通解。
{: .zh }

**(a)** Donner la solution \(v_h(t)\) de l'équation homogène \(v'(t)+a(t)v(t)=0\).

**（a）** 给出齐次方程 \(v'(t)+a(t)v(t)=0\) 的解 \(v_h(t)\)。
{: .zh }

**(b)** Le second membre \(b(t)\) de l'équation est une fonction linéaire. Donner une solution particulière \(v_p(t)\) linéaire de la forme \(v_p(t)=A+Bt\), permettant de résoudre l'équation.

**（b）** 方程右端 \(b(t)\) 为线性函数。给出形如 \(v_p(t)=A+Bt\) 的线性特解，用于求解该方程。
{: .zh }

<strong>(c)</strong> Utiliser les conditions initiales pour déterminer la constante indéterminée, et donner la forme générale de la solution \(v(t)\).

**（c）** 利用初始条件确定待定常数，并给出通解 \(v(t)\)。
{: .zh }

**5.** Déterminer l'expression de la vitesse \(\vec{v}\) des électrons pour \(t>T\).

**5.** 求 \(t>T\) 时电子速度 \(\vec{v}\) 的表达式。
{: .zh }

!!! sol ""

    <strong>3.</strong> Correction. La force de frottement \(\Gamma\vec v\) s’oppose à la force exercée par le champ électrique \(\vec E\). Donc :

    摩擦力 \(\Gamma\vec v\) 与电场 \(\vec E\) 施加的力方向相反，故
    {: .zh }

    \[
    \begin{aligned}
    m_e\frac{d\vec v}{dt}&=q\vec E-\Gamma\vec v \\
    m_e\frac{dv(t)}{dt}&=qE(t)-\Gamma v(t)
    \end{aligned}
    \]

    On obtient donc l’équation différentielle suivante :

    由此得到以下微分方程。
    {: .zh }

    \[
    \begin{aligned}
    \frac{dv(t)}{dt}+\frac{\Gamma}{m_e}v(t)&=\frac{qE(t)}{m_e} \\
    \frac{dv(t)}{dt}+\frac1\tau v(t)&=\frac{qE(t)}{m_e}
    \end{aligned}
    \]

    On note que le coefficient a(t) est constant : \(a(t)=\frac1\tau\), et que le second membre b(t) dépend de t : \(b(t)=\frac{qE(t)}{m_e}\).

    系数 \(a(t)=1/\tau\) 为常数，右端项 \(b(t)=qE(t)/m_e\) 随时间 \(t\) 变化。
    {: .zh }

    <strong>4 (a).</strong> Correction. L’équation homogène équivalente est :

    相应的齐次方程为
    {: .zh }

    \[
    \frac{dv_h(t)}{dt}+\frac1\tau v_h(t)=0
    \]

    Le coefficient a(t) est constant. La solution homogène est donc :

    系数 \(a(t)\) 为常数，故齐次解为
    {: .zh }

    \[
    v_h(t)=ke^{-t/\tau}
    \]

    avec k une constante arbitraire.

    其中 \(k\) 为任意常数。
    {: .zh }

    <strong>4 (b).</strong> Correction. La solution particulière \(v_p(t)\) étant linéaire, on a : \(v_p(t)=A+Bt\) et \(\frac{dv_p(t)}{dt}=B\). Donc :

    特解 \(v_p(t)\) 是线性的，故 \(v_p(t)=A+Bt\)，且 \(dv_p(t)/dt=B\)。因此
    {: .zh }

    \[
    \begin{aligned}
    B+\frac1\tau v_p(t)&=\frac{qE_0t}{m_eT} \\
    v_p(t)&=\frac{qE_0\tau}{m_eT}t-B\tau
    \end{aligned}
    \]

    On en déduit :

    由此得
    {: .zh }

    \[
    B=\frac{qE_0\tau}{m_eT}\quad\text{et}\quad A=-B\tau=-\frac{qE_0\tau^2}{m_eT}
    \]

    Finalement :

    最终得到
    {: .zh }

    \[
    \begin{aligned}
    v_p(t)&=\frac{qE_0\tau}{m_eT}t-\frac{qE_0\tau^2}{m_eT} \\
    &=\frac{qE_0\tau}{m_eT}(t-\tau)
    \end{aligned}
    \]

    <strong>4 (c).</strong> Correction. La solution générale est :

    通解为
    {: .zh }

    \[
    \begin{aligned}
    v(t)&=v_h(t)+v_p(t) \\
    &=ke^{-t/\tau}+\frac{qE_0\tau}{m_eT}(t-\tau)
    \end{aligned}
    \]

    Nous utilisons la condition initiale v(0) = 0 pour déterminer la constante inconnue k :

    利用初始条件 \(v(0)=0\) 确定未知常数 \(k\)。
    {: .zh }

    \[
    \begin{aligned}
    k-\frac{qE_0\tau^2}{m_eT}&=0 \\
    k&=\frac{qE_0\tau^2}{m_eT}
    \end{aligned}
    \]

    Finalement, la solution v(t) est :

    最终得到解 \(v(t)\)。
    {: .zh }

    \[
    \begin{aligned}
    v(t)&=\frac{qE_0\tau^2}{m_eT}e^{-t/\tau}+\frac{qE_0\tau}{m_eT}(t-\tau) \\
    &=\frac{qE_0\tau^2}{m_eT}\left(\frac t\tau+e^{-t/\tau}-1\right)
    \end{aligned}
    \]

    <strong>5.</strong> Correction. Pour t > T, on a :

    当 \(t>T\) 时，有
    {: .zh }

    \[
    \frac{dv(t)}{dt}+\frac1\tau v(t)=0
    \]

    La solution de cette équation homogène est :

    这一齐次方程的解为
    {: .zh }

    \[
    v(t)=ke^{-(t-T)/\tau}
    \]

    avec k une constante arbitraire. La valeur initiale de t étant T dans ce cas, on retarde t de T. La vitesse doit être continue pour toute valeur de t. La condition initiale \(v_{T}\) à t = T est donc :

    其中 \(k\) 为任意常数。此时初始时刻为 \(T\)，所以把时间变量 \(t\) 平移 \(T\)。速度在所有时刻都必须连续，故 \(t=T\) 时的初值 \(v_T\) 为
    {: .zh }

    \[
    v_T=\frac{qE_0\tau^2}{m_eT}\left(\frac T\tau+e^{-T/\tau}-1\right)
    \]

    On peut donc déterminer k :

    于是可确定 \(k\)。
    {: .zh }

    \[
    \begin{aligned}
    v(T)&=v_T=k \\
    k&=\frac{qE_0\tau^2}{m_eT}\left(\frac T\tau+e^{-T/\tau}-1\right)
    \end{aligned}
    \]

    Finalement, la solution v(t) est :

    最终得到解 \(v(t)\)。
    {: .zh }

    \[
    v(t)=\frac{qE_0\tau^2}{m_eT}\left(\frac T\tau+e^{-T/\tau}-1\right)e^{-(t-T)/\tau}
    \]

!!! warning "Vocabulaire clé &nbsp;&nbsp; 重点词汇<br><span class='zh-title'>练习 3 核心术语</span>"

    - <strong>accélération</strong>：加速度
    - <strong>champ électrique variable</strong>：变化电场
    - <strong>équation différentielle du premier ordre</strong>：一阶微分方程
    - <strong>solution homogène</strong>：齐次解
    - <strong>solution particulière</strong>：特解
    - <strong>condition initiale</strong>：初始条件
    - <strong>constante de temps</strong>：时间常数
    - <strong>force de frottement</strong>：摩擦力
    - <strong>continuité de la vitesse</strong>：速度连续性
    - <strong>dissiper la quantité de mouvement</strong>：耗散动量

## Exercice 4 : Expérience de Tolman et Stewart <span class="heading-zh">练习 4：Tolman–Stewart 实验</span>

L'expérience de Tolman et Stewart fut mise au point afin de vérifier que les électrons étaient bien les porteurs de charges mobiles impliqués dans la conductivité des métaux. Cette expérience consiste à mettre un anneau métallique en rotation autour de son axe de révolution à la vitesse angulaire \(\omega\).

Tolman–Stewart 实验旨在验证电子确实是参与金属导电的可移动电荷载流子。实验将金属环绕其旋转轴以角速度 \(\omega\) 旋转。
{: .zh }

À \(t=0\), l'anneau est brusquement stoppé et pour \(t>0\), un courant \(i(t)\) décroissant est observé dans celui-ci. L'anneau est en cuivre, de conductivité \(\sigma(\mathrm{Cu})=5{,}9\times10^{7}\)&nbsp;S&nbsp;m\(^{-1}\) et de temps de relaxation \(\tau=2{,}4\times10^{-14}\)&nbsp;s, de rayon \(a\) et de section \(S\) suffisamment petite pour pouvoir négliger tout mouvement radial des porteurs de charge. De plus on note \(n\) la densité volumique des porteurs de charges dans l'anneau.

在 \(t=0\) 时环被突然制动；对 \(t>0\)，在环中观察到衰减电流 \(i(t)\)。环由铜制成，电导率 \(\sigma(\mathrm{Cu})=5{,}9\times10^{7}\)&nbsp;S&nbsp;m\(^{-1}\)，弛豫时间 \(\tau=2{,}4\times10^{-14}\)&nbsp;s，半径 \(a\)，截面 \(S\) 足够小，可忽略载流子的径向运动。记 \(n\) 为环中载流子的体密度。
{: .zh }

1. En utilisant le modèle de Drude, déterminer la vitesse \(v(t)\) des porteurs de charge en fonction de \(a\), \(\omega\), \(t\) et \(\tau\).

    利用 Drude 模型，求载流子速度 \(v(t)\)（用 \(a\)、\(\omega\)、\(t\)、\(\tau\) 表示）。
    {: .zh }

2. En déduire le courant \(i(t)\) circulant dans l'anneau pour \(t>0\).

    由此推导 \(t>0\) 时环中的电流 \(i(t)\)。
    {: .zh }

3. Tolman et Stewart ont mesuré la charge électrique totale \(Q\) circulant dans le circuit de \(t=0\) à \(t\to+\infty\). Déterminer cette charge \(Q\) en fonction de \(\sigma\), \(a\), \(S\), \(\omega\), \(m\) et \(q\). Montrer que le rapport \(\dfrac{Q}{aS\omega}\) ne doit dépendre que de caractéristiques intrinsèques des porteurs de charge.

    Tolman 和 Stewart 测量了从 \(t=0\) 到 \(t\to+\infty\) 流过电路的总电荷 \(Q\)。求 \(Q\)（用 \(\sigma\)、\(a\)、\(S\)、\(\omega\)、\(m\)、\(q\) 表示）。证明比值 \(\dfrac{Q}{aS\omega}\) 只依赖于载流子的内禀特性。
    {: .zh }

!!! sol ""

    <strong>1.</strong> Correction. Dans le modèle de Drude, en considérant les porteurs de charge q et de masse m, en l’absence de champ électrique \(\vec E\) imposé, chaque porteur vérifie l’équation du mouvement :

    在 Drude 模型中，考虑电荷为 \(q\)、质量为 \(m\) 的载流子。没有外加电场 \(\vec E\) 时，每个载流子都满足运动方程
    {: .zh }

    \[
    \frac{d\vec v}{dt}+\frac1\tau\vec v=\vec 0
    \]

    soit :

    即
    {: .zh }

    \[
    \vec v=\vec k e^{-t/\tau}
    \]

    De plus à t = 0, la vitesse initiale des porteurs de charge est :

    此外，\(t=0\) 时载流子的初速度为
    {: .zh }

    \[
    \vec v_0=a\omega\vec e_\theta
    \]

    Donc :

    因此
    {: .zh }

    \[
    \vec v=a\omega e^{-t/\tau}\vec e_\theta
    \]

    soit :

    即
    {: .zh }

    \[
    v(t)=a\omega e^{-t/\tau}
    \]

    <strong>2.</strong> Correction. La densité volumique de courant au sein de l’anneau est :

    环内的体电流密度为
    {: .zh }

    \[
    \begin{aligned}
    \vec j&=nqa\omega e^{-t/\tau}\vec e_\theta \\
    &=j\vec e_\theta
    \end{aligned}
    \]

    et le courant i circulant dans l’anneau est égal au flux de j à travers une section S. Comme \(\vec j\) est uniforme sur une section de l’anneau :

    环中的电流 \(i\) 等于 \(j\) 通过截面 \(S\) 的通量。由于 \(\vec j\) 在环的一个截面上均匀分布，故
    {: .zh }

    \[
    \begin{aligned}
    i&=jS \\
    &=nqaS\omega e^{-t/\tau}
    \end{aligned}
    \]

    <strong>3.</strong> Correction. La charge dQ traversant la surface S pendant dt est dQ = idt donc :

    在 \(dt\) 内通过截面 \(S\) 的电荷量为 \(dQ=i\,dt\)，故
    {: .zh }

    \[
    \begin{aligned}
    Q&=\int_0^{+\infty}dQ \\
    &=\int_0^{+\infty}nqa\omega S e^{-t/\tau}\,dt \\
    &=nqa\omega S\tau
    \end{aligned}
    \]

    De plus dans le modèle de Drude, la conductivité σ de l’anneau est :

    此外，在 Drude 模型中，环的电导率 \(\sigma\) 为
    {: .zh }

    \[
    \sigma=\frac{nq^2\tau}m
    \]

    donc :

    因此
    {: .zh }

    \[
    \begin{aligned}
    Q&=nqa\omega S\frac{m\sigma}{nq^2} \\
    &=\frac{aS\omega m\sigma}q
    \end{aligned}
    \]

    Finalement :

    最终得到
    {: .zh }

    \[
    \frac{Q}{\sigma aS\omega}=\frac mq
    \]

    L’expérience de Tolman et Stewart a permis de vérifier que ce rapport correspondait bien à celui de l’électron.

    Tolman 和 Stewart 的实验证实，这一比值确实与电子的质量电荷比相符。
    {: .zh }

!!! warning "Vocabulaire clé &nbsp;&nbsp; 重点词汇<br><span class='zh-title'>练习 4 核心术语</span>"

    - <strong>anneau métallique</strong>：金属环
    - <strong>vitesse angulaire</strong>：角速度
    - <strong>temps de relaxation</strong>：弛豫时间
    - <strong>mouvement radial</strong>：径向运动
    - <strong>densité volumique des porteurs</strong>：载流子体密度
    - <strong>courant décroissant</strong>：衰减电流
    - <strong>charge totale</strong>：总电荷
    - <strong>caractéristiques intrinsèques</strong>：内禀特性
    - <strong>rapport \(q/m\)</strong>：荷质比

## Exercice 5 : Approche probabiliste du modèle de Drude <span class="heading-zh">练习 5：Drude 模型的概率方法</span>

En 1900, Paul Drude proposa un modèle permettant d'expliquer les propriétés de conduction électrique et thermique des métaux. Dans ce modèle, on considère que les électrons de conduction forment un gaz de particules classiques de masse \(m\) et de charge \(-e\).

1900 年，Paul Drude 提出了一个解释金属导电与导热性质的模型。该模型中，传导电子构成由质量 \(m\)、电荷 \(-e\) 的经典粒子组成的气体。
{: .zh }

Les électrons effectuent des collisions, considérées comme instantanées. Ils sont supposés indépendants (pas d'interaction électron-électron entre les collisions) et libres (pas d'interaction avec les ions entre les collisions). Drude attribua les collisions aux chocs entre les électrons et les ions, plutôt qu'aux chocs entre les électrons entre eux comme pour un gaz ordinaire. À l'issue d'une collision, la vitesse de l'électron a une direction aléatoire (pas de direction privilégiée), et une valeur liée à la température à l'endroit où a lieu la collision.

电子发生可视为瞬时的碰撞。假设它们彼此独立（两次碰撞之间无电子–电子相互作用）且自由（两次碰撞之间与离子无相互作用）。Drude 将碰撞归因于电子与离子的碰撞，而非像普通气体那样归因于电子之间的碰撞。碰撞后，电子速度方向随机（无优先方向），其大小与碰撞发生处的温度有关。
{: .zh }

Le paramètre fondamental du modèle de Drude est le temps de collision \(\tau\) ou temps de relaxation. Il représente la durée moyenne entre deux collisions. En d'autres termes, pour un électron donné, la probabilité de subir une collision pendant un intervalle de temps infinitésimal \(\mathrm{d}t\) est \(\dfrac{\mathrm{d}t}{\tau}\).

Drude 模型的基本参数是碰撞时间 \(\tau\)（或弛豫时间），表示两次碰撞之间的平均时长。换言之，对给定电子，在无穷小时间间隔 \(\mathrm{d}t\) 内发生碰撞的概率为 \(\dfrac{\mathrm{d}t}{\tau}\)。
{: .zh }

1. Montrer que pour un électron donné observé à partir du temps \(t=0\), la probabilité \(P(t)\) de ne pas subir de collision avant l'instant \(t\) est \(e^{-t/\tau}\).

    证明：对从 \(t=0\) 开始观察的给定电子，在 \(t\) 之前不发生碰撞的概率 \(P(t)=e^{-t/\tau}\)。
    {: .zh }

2. Quelle est la probabilité \(\mathrm{d}p(t)\) pour un électron ayant subi une collision à l'instant \(t=0\) de subir sa prochaine collision entre \(t\) et \(t+\mathrm{d}t\) ?

    对在 \(t=0\) 刚发生碰撞的电子，其在 \(t\) 与 \(t+\mathrm{d}t\) 之间发生下一次碰撞的概率 \(\mathrm{d}p(t)\) 是多少？
    {: .zh }

3. Retrouver que \(\tau\) est bien la durée moyenne entre deux collisions. On pourra utiliser le résultat suivant :

    重新证明 \(\tau\) 确实是两次碰撞之间的平均时长。可用如下结果：
    {: .zh }

    \[
    \int_0^{+\infty}x^n e^{-ax}\,\mathrm{d}x=\frac{n!}{a^{n+1}}
    \]

    avec \(n>0\) et \(a>0\).

    其中 \(n>0\)，\(a>0\)。
    {: .zh }

4. On soumet le métal à un champ de force extérieur, et on note \(\vec{F}(t)\) la force subie par chaque électron.

    使金属受到外力场作用，记每个电子所受的力为 \(\vec{F}(t)\)。
    {: .zh }

    Établir l'équation différentielle vérifiée par la vitesse moyenne \(\vec{v}^{\,*}\) d'un électron.

    建立电子平均速度 \(\vec{v}^{\,*}\) 所满足的微分方程。
    {: .zh }

    On pourra raisonner sur la quantité de mouvement moyenne par électron \(\vec{p}^{\,*}=m\vec{v}^{\,*}\), définie par \(\vec{p}^{\,*}=\dfrac{1}{N_0}\vec{p}_{tot}\) où \(\vec{p}_{tot}\) est la quantité de mouvement totale du système d'électrons et \(N_0\) le nombre total d'électrons.

    可基于每个电子的平均动量 \(\vec{p}^{\,*}=m\vec{v}^{\,*}\) 进行推理，其定义为 \(\vec{p}^{\,*}=\dfrac{1}{N_0}\vec{p}_{tot}\)，其中 \(\vec{p}_{tot}\) 为电子系统的总动量，\(N_0\) 为总电子数。
    {: .zh }

!!! sol ""

    <strong>1.</strong> Correction. La probabilité P(t + dt) de ne pas subir de collision avant l’instant t + dt correspond à l’événement ”ne pas avoir subi de collision avant t et ne pas en subir entre t et t + dt” donc :

    在 \(t+dt\) 前未发生碰撞的概率 \(P(t+dt)\)，对应于“在 \(t\) 前未发生碰撞，且在 \(t\) 与 \(t+dt\) 之间也未发生碰撞”这一事件，故
    {: .zh }

    \[
    \begin{aligned}
    P(t+dt)&=P(t)\left(1-\frac{dt}\tau\right) \\
    P(t+dt)-P(t)&=-P(t)\frac{dt}\tau \\
    \frac{dP}{dt}dt&=-P(t)\frac{dt}\tau \\
    \frac{dP}{dt}+\frac1\tau P(t)&=0
    \end{aligned}
    \]

    Donc :

    因此
    {: .zh }

    \[
    P(t)=P(0)e^{-t/\tau}
    \]

    Comme l’électron a subi une collision à t = 0, P(0) = 1. Finalement :

    电子在 \(t=0\) 时刚经历一次碰撞，故 \(P(0)=1\)。最终得到
    {: .zh }

    \[
    P(t)=e^{-t/\tau}
    \]

    <strong>2.</strong> Correction. Cette probabilité correspond à l’événement ”ne pas avoir subi de collision avant t et en subir une entre t et t + dt”, donc :

    这一概率对应于“在 \(t\) 前未发生碰撞，且在 \(t\) 与 \(t+dt\) 之间发生一次碰撞”这一事件，故
    {: .zh }

    \[
    \begin{aligned}
    dp&=P(t)\frac{dt}\tau \\
    &=\frac{e^{-t/\tau}}\tau dt
    \end{aligned}
    \]

    <strong>3.</strong> Correction. La durée moyenne entre deux collisions est :

    两次碰撞之间的平均时间为
    {: .zh }

    \[
    \begin{aligned}
    \int_0^{+\infty}t\,dp&=\int_0^{+\infty}\frac t\tau e^{-t/\tau}dt \\
    &=\frac1\tau\frac1{1/\tau^2} \\
    &=\tau
    \end{aligned}
    \]

    <strong>4.</strong> Correction. La quantité de mouvement moyenne d’un électron à l’instant t + dt est :

    电子在 \(t+dt\) 时刻的平均动量为
    {: .zh }

    \[
    \vec p^*(t+dt)=\frac{dt}\tau m\vec v^*+\left(1-\frac{dt}\tau\right)\left(\vec p^*(t)-e\vec E dt\right)
    \]

    \(\vec v^*=\vec0\), donc :

    由于 \(\vec v^*=\vec 0\)，故
    {: .zh }

    \[
    \vec p^*(t+dt)=\vec p^*(t)-e\vec E dt+\frac{dt}\tau\vec p^*(t)-\frac e\tau\vec E(dt)^2
    \]

    En négligeant l’ordre deux en dt et en divisant par dt on obtient :

    忽略 \(dt\) 的二阶项并除以 \(dt\)，得
    {: .zh }

    \[
    \frac{d\vec p^*}{dt}=-e\vec E-\frac1\tau\vec p^*
    \]

    On retrouve bien la force de frottement introduite par Drude dans son modèle.

    这就得到了 Drude 在模型中引入的摩擦力。
    {: .zh }

!!! warning "Vocabulaire clé &nbsp;&nbsp; 重点词汇<br><span class='zh-title'>练习 5 核心术语</span>"

    - <strong>approche probabiliste</strong>：概率方法
    - <strong>gaz de particules classiques</strong>：经典粒子气体
    - <strong>collision instantanée</strong>：瞬时碰撞
    - <strong>temps de collision / de relaxation</strong>：碰撞时间 / 弛豫时间
    - <strong>probabilité conditionnelle</strong>：条件概率
    - <strong>durée moyenne entre deux collisions</strong>：两次碰撞间的平均时长
    - <strong>quantité de mouvement</strong>：动量
    - <strong>vitesse moyenne</strong>：平均速度
    - <strong>champ de force extérieur</strong>：外力场
    - <strong>régime permanent</strong>：稳态
