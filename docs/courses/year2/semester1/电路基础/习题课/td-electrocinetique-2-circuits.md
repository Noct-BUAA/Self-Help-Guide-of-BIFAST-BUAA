---
title: 动电学 TD2 电路基础解答
comments: true
---

# 动电学 TD 2　电路基础

<div class="lecture-hero">
<p class="lecture-hero__fr">TD 2 — Fondements des circuits électriques · Corrigé</p>
<p class="lecture-badge">CORRIGÉ · 教师解答</p>
<p class="lecture-hero__meta">中法对照讲义 · 动电学与电路</p>
</div>

!!! info "阅读说明"

    本页依据 Maël BALLUET 老师的《Électrocinétique et circuits électriques》习题课订正版（第 12–20 页）逐题整理。法语解答采用教师原文，中文译文紧随其后，公式按原稿顺序排版。

## Exercice 1 : Résistance d'un tube cylindrique <span class="heading-zh">练习 1：圆柱管的电阻</span>

<span class="lecture-figure"><img class="fig-raster" src="../../../../../../assets/images/lectures/electrocinetique/td2_elec_corrige/p1_tube.png" alt="内半径为 r_a、外半径为 r_b 的导体管"></span>

<p class="lecture-caption arithmatex"><span class="caption-fr arithmatex"><em>Figure 2.1</em> — Tube conducteur de rayon intérieur \(r_a\) et de rayon extérieur \(r_b\).</span><br>图 2.1：内半径为 \(r_a\)、外半径为 \(r_b\) 的导体管。</p>

Un tube cylindrique de longueur \(L\) a un rayon intérieur \(r_a\) et un rayon extérieur \(r_b\) (figure 2.1). Le matériau a une résistivité \(\rho\). Le courant circule radialement de la surface intérieure vers la surface extérieure.

长度为 \(L\) 的圆柱形管，内半径为 \(r_a\)，外半径为 \(r_b\)（图 2.1）。材料的电阻率为 \(\rho\)。电流沿径向由内表面流向外表面。
{: .zh }

1. Montrez que la résistance est

    证明该管的电阻为
    {: .zh }

    \[
    R=\frac{\rho}{2\pi L}\ln\frac{r_b}{r_a}.
    \]

2. Pour un courant circulant dans cette direction, quelle est la résistance d'un filament de carbone (graphite) dont les dimensions sont \(r_a=0{,}4\)&nbsp;cm, \(r_b=3\)&nbsp;cm et \(L=30\)&nbsp;cm ? On rappelle la résistivité du graphite \(\rho=3{,}5\times10^{-5}\)&nbsp;\(\Omega\)&nbsp;m.

    对于沿该方向流动的电流，尺寸为 \(r_a=0{,}4\)&nbsp;cm、\(r_b=3\)&nbsp;cm、\(L=30\)&nbsp;cm 的碳（石墨）丝电阻是多少？已知石墨的电阻率 \(\rho=3{,}5\times10^{-5}\)&nbsp;\(\Omega\)&nbsp;m。
    {: .zh }

!!! sol ""

    <strong>1.</strong> Correction. Le courant circule radialement, donc la surface qui est traversée augmente avec le rayon r par rapport au centre du tube. On a :

    电流沿径向流动，因此电流穿过的面积随距管中心的半径 \(r\) 增大而增大。由此有
    {: .zh }

    \[
    \begin{aligned}
    -dV&=\vec E\cdot\vec{dl} \\
    &=E(r)\vec e_r\cdot dr\vec e_r \\
    &=E(r)dr \\
    E(r)&=-\frac{dV}{dr}
    \end{aligned}
    \]

    La densité de courant \(\vec J\) est uniforme sur une même surface cylindrique latérale de surface S (surface latérale du cylindre). On a donc :

    电流密度 \(\vec J\) 在同一面积为 \(S\) 的圆柱侧面上均匀分布。因此
    {: .zh }

    \[
    \begin{aligned}
    I&=\iint\vec J\cdot\vec{dS} \\
    &=\iint J(r)\vec e_r\cdot dS\vec e_r \\
    &=\iint J(r)dS \\
    &=J(r)S(r) \\
    J(r)&=\frac I{2\pi rL}
    \end{aligned}
    \]

    D’après la loi d’Ohm microscopique, on obtient donc :

    由微观欧姆定律得
    {: .zh }

    \[
    \begin{aligned}
    \vec E&=\rho\vec J \\
    E(r)&=\rho J(r) \\
    -\frac{dV}{dr}&=\frac I{2\pi rL}
    \end{aligned}
    \]

    Pour retrouver R à partir de la loi d’Ohm, on pose :

    为由欧姆定律求出 \(R\)，写成
    {: .zh }

    \[
    \begin{aligned}
    -\frac{dV}I&=\rho\frac{dr}{2\pi rL} \\
    \int_{r_a}^{r_b}-\frac{dV}I&=\int_{r_a}^{r_b}\rho\frac{dr}{2\pi rL} \\
    \int_{r_b}^{r_a}\frac{dV}I&=\frac{\rho}{2\pi L}\int_{r_a}^{r_b}\frac{dr}r \\
    \frac{\Delta V}I&=\frac{\rho}{2\pi L}[\ln r]_{r_a}^{r_b} \\
    R&=\frac{\rho}{2\pi L}\ln\frac{r_b}{r_a}
    \end{aligned}
    \]

    CQFD.

    证毕。
    {: .zh }

    <strong>2.</strong> Correction.

    代入数值得
    {: .zh }

    \[
    \begin{aligned}
    R&=\frac{\rho}{2\pi L}\ln\frac{r_b}{r_a} \\
    &=\frac{(3{,}5\times10^{-5}\,\Omega\,\mathrm m)}{2\pi(0{,}30\,\mathrm m)}\ln\frac{(3\times10^{-2}\,\mathrm m)}{(0{,}4\times10^{-2}\,\mathrm m)} \\
    &\approx37{,}4\,\mu\Omega
    \end{aligned}
    \]

!!! warning "Vocabulaire clé &nbsp;&nbsp; 重点词汇<br><span class='zh-title'>练习 1 核心术语</span>"

    - <strong>tube cylindrique</strong>：圆柱管
    - <strong>rayon intérieur / extérieur</strong>：内半径 / 外半径
    - <strong>résistivité</strong>：电阻率
    - <strong>courant radial</strong>：径向电流
    - <strong>coquille cylindrique</strong>：圆柱薄壳
    - <strong>surface latérale</strong>：侧表面
    - <strong>filament de carbone (graphite)</strong>：碳（石墨）丝
    - <strong>différence de potentiel</strong>：电势差
    - <strong>loi d'Ohm locale</strong>：局部欧姆定律

## Exercice 2 : Champ électrique dans un conducteur de section variable <span class="heading-zh">练习 2：变截面导体中的电场</span>

On place le long d'un axe des \(x\) (coordonnées cartésiennes) un fil métallique de résistivité \(\rho\) et de longueur \(L\) dont le rayon \(r(x)\) croît linéairement de \(r_1\) à \(r_2\) d'une extrémité à l'autre du fil. On suppose que la variation de section est suffisamment progressive pour considérer le courant comme essentiellement longitudinal. Le fil est placé entre \(x=0\) et \(x=L\). On applique une différence de potentiel \(U\) entre ses extrémités.

沿 \(x\) 轴（笛卡尔坐标）放置一根电阻率为 \(\rho\)、长度为 \(L\) 的金属导线，其半径 \(r(x)\) 从导线一端到另一端由 \(r_1\) 线性增大到 \(r_2\)。假设截面积变化足够平缓，可认为电流基本上是纵向的。导线位于 \(x=0\) 与 \(x=L\) 之间，两端加上电势差 \(U\)。
{: .zh }

1. Déterminer l'expression de la résistance du fil.

    求导线电阻的表达式。
    {: .zh }

2. En déduire l'expression de l'intensité du courant, de la densité de courant et du champ électrique. Le fil étant quasi cylindrique, on considère que la densité de courant n'a qu'une composante selon \(x\).

    由此求电流强度、电流密度和电场的表达式。由于导线近似为圆柱形，认为电流密度只有沿 \(x\) 的分量。
    {: .zh }

3. Déterminer l'expression de la vitesse de dérive en fonction de \(x\).

    求漂移速度作为 \(x\) 的函数的表达式。
    {: .zh }

!!! sol ""

    <strong>1.</strong> Correction. Le rayon r augmente de façon linéaire pour x allant de 0 à L : — pour x = 0, on a \(r(0)=r_1\) ; — pour x = L, on a \(r(L)=r_2\). Donc on en déduit une équation de droite donnant r en fonction de x :

    当 \(x\) 从 \(0\) 增至 \(L\) 时，半径 \(r\) 线性增大。\(x=0\) 时 \(r(0)=r_1\)，\(x=L\) 时 \(r(L)=r_2\)。由此得出表示 \(r\) 随 \(x\) 变化的直线方程。
    {: .zh }

    \[
    r(x)=r_1+\left(\frac{r_2-r_1}L x\right)
    \]

    On note dR la résistance d’une portion du fil infiniment fine suivant x. La résistance totale R correspond à la somme des résistances élémentaires obtenues à chaque section S(x) sur toute la longueur L du fil :

    用 \(dR\) 表示沿 \(x\) 方向厚度无穷小的一段导线的电阻。总电阻 \(R\) 等于沿导线全长 \(L\) 各截面 \(S(x)\) 处微元电阻之和。
    {: .zh }

    \[
    \begin{aligned}
    dR&=\rho\frac{dx}{S(x)} \\
    &=\int_0^L\frac{\rho dx}S
    \end{aligned}
    \]

    Chaque section du fil est un cercle. On a donc \(S=\pi r^2\). Aussi, à partir de l’expression r(x), on en déduit :

    导线的每个截面都是圆，故 \(S=\pi r^2\)。又由 \(r(x)\) 的表达式可得
    {: .zh }

    \[
    \begin{aligned}
    dr&=\left(\frac{r_2-r_1}L\right)dx \\
    dx&=\left(\frac L{r_2-r_1}\right)dr
    \end{aligned}
    \]

    Donc :

    因此
    {: .zh }

    \[
    \begin{aligned}
    R&=\int_{r_1}^{r_2}\frac{\rho}{\pi r^2}\left(\frac L{r_2-r_1}\right)dr \\
    &=\frac{\rho L}{\pi(r_2-r_1)}\int_{r_1}^{r_2}\frac1{r^2}dr \\
    &=\frac{\rho L}{\pi(r_2-r_1)}\left[-\frac1r\right]_{r_1}^{r_2} \\
    &=\frac{\rho L}{\pi(r_2-r_1)}\left(-\frac1{r_2}+\frac1{r_1}\right) \\
    &=\frac{\rho L}{\pi(r_2-r_1)}\left(\frac{r_2-r_1}{r_1r_2}\right) \\
    &=\frac{\rho L}{\pi r_1r_2}
    \end{aligned}
    \]

    <strong>2.</strong> Correction. L’intensité du courant I possède une valeur unique sur toute la longueur du fil (il n’y a pas d’accumulation de charges dans le conducteur). Donc d’après la loi d’Ohm :

    整根导线中的电流强度 \(I\) 处处相同，因为导体内没有电荷积累。根据欧姆定律，
    {: .zh }

    \[
    \begin{aligned}
    I&=\frac UR \\
    &=\frac{\pi U r_1r_2}{\rho L}
    \end{aligned}
    \]

    La densité de courant \(\vec J\) est une grandeur microscopique, et dépend de la position dans le fil. On en déduit donc \(\vec J=J(x)\vec e_x\) pour chaque section S du fil :

    电流密度 \(\vec J\) 是微观量，随导线中的位置而变。对每个截面 \(S\)，有 \(\vec J=J(x)\vec e_x\)。
    {: .zh }

    \[
    \begin{aligned}
    J(x)&=\frac IS \\
    &=\frac I{\pi r^2} \\
    &=\frac{Ur_1r_2}{\rho Lr^2}
    \end{aligned}
    \]

    Finalement, d’après la loi d’Ohm microscopique, on a :

    最后，根据微观欧姆定律，有
    {: .zh }

    \[
    \begin{aligned}
    E(x)&=\rho J(x) \\
    &=\frac{Ur_1r_2}{Lr^2}
    \end{aligned}
    \]

    On rappelle que :

    回顾半径的表达式。
    {: .zh }

    \[
    r=r_1+\left(\frac{r_2-r_1}L x\right)
    \]

    <strong>3.</strong> Correction. Nous réutilisons l’expression du module de la densité de courant J pour déterminer le module de la vitesse de dérive \(v_{d}\) :

    再次利用电流密度大小 \(J\) 的表达式求漂移速度的大小 \(v_d\)。
    {: .zh }

    \[
    \begin{aligned}
    J(x)&=nqv_d(x) \\
    v_d(x)&=\frac{J(x)}{nq} \\
    &=\frac{Ur_1r_2}{\rho Lnqr^2}
    \end{aligned}
    \]

    On rappelle de nouveau que :

    再次写出半径的表达式。
    {: .zh }

    \[
    r=r_1+\left(\frac{r_2-r_1}L x\right)
    \]

!!! warning "Vocabulaire clé &nbsp;&nbsp; 重点词汇<br><span class='zh-title'>练习 2 核心术语</span>"

    - <strong>section variable</strong>：变截面
    - <strong>variation progressive</strong>：平缓变化
    - <strong>courant longitudinal</strong>：纵向电流
    - <strong>tranche élémentaire</strong>：元段
    - <strong>densité de courant</strong>：电流密度
    - <strong>vitesse de dérive</strong>：漂移速度
    - <strong>mobilité</strong>：迁移率
    - <strong>modèle de Drude</strong>：Drude 模型
    - <strong>conservation du courant</strong>：电流守恒

## Exercice 3 : Autonomie d'une voiture électrique <span class="heading-zh">练习 3：电动汽车的续航</span>

Une voiture électrique de \(600\)&nbsp;kg est alimentée par un groupe de \(20\) batteries de \(12\)&nbsp;V en parallèle, chacune d'elles pouvant libérer une charge de \(100\)&nbsp;A&nbsp;h. Le groupe motopropulseur (incluant le moteur électrique, l'électronique de puissance, la transmission aux roues, etc.) présente un rendement de \(90\,\%\). À \(60\)&nbsp;km&nbsp;h\(^{-1}\), une force résistante à l'avancement de \(180\)&nbsp;N (combinant tous les types de friction extérieure) s'oppose au mouvement de la voiture. On suppose que la différence de potentiel aux bornes des batteries reste constante.

一辆质量 \(600\)&nbsp;kg 的电动汽车由 \(20\) 节 \(12\)&nbsp;V 电池并联供电，每节电池可释放 \(100\)&nbsp;A&nbsp;h 的电荷。动力总成（包括电动机、电力电子、车轮传动等）的效率为 \(90\,\%\)。以 \(60\)&nbsp;km&nbsp;h\(^{-1}\) 行驶时，\(180\)&nbsp;N 的行驶阻力（综合各类外部摩擦）阻碍汽车前进。假设电池端电压保持不变。
{: .zh }

1. Pendant combien de temps peut-elle rouler à cette vitesse sur un sol horizontal ?

    在水平路面上以该速度能行驶多长时间？
    {: .zh }

2. Pendant combien de temps peut-elle rouler à cette vitesse en montant une pente de \(10^\circ\) ?

    以该速度上 \(10^\circ\) 的坡能行驶多长时间？
    {: .zh }

On rappelle la valeur de la gravité terrestre \(g=9{,}81\)&nbsp;m\(^2\)&nbsp;s\(^{-1}\).

已知地球重力加速度 \(g=9{,}81\)&nbsp;m\(^2\)&nbsp;s\(^{-1}\)（原讲义如此排印；应为 m&nbsp;s\(^{-2}\)）。
{: .zh }

!!! sol ""

    <strong>1.</strong> Correction. Pour compenser les forces de friction F = 180 N, à une vitesse \(v=60\,\mathrm{km\,h^{-1}}=16{,}7\,\mathrm{m\,s^{-1}}\), le moteur doit fournir une force \(\vec F_{\rm mot}\), dont le module est égal à F, dans le sens du mouvement, opposée aux forces résistantes. Le travail élémentaire de cette force est :

    车速为 \(60\,\mathrm{km\,h^{-1}}=16{,}7\,\mathrm{m\,s^{-1}}\) 时，为抵消 \(180\,\mathrm N\) 的摩擦力，电动机必须沿运动方向提供大小为 \(F\)、与阻力反向的力 \(\vec F_{\rm mot}\)。该力所做的元功为
    {: .zh }

    \[
    dW=Fdl
    \]

    On en déduit donc la puissance mécanique nécessaire :

    由此得到所需的机械功率。
    {: .zh }

    \[
    \begin{aligned}
    P_{\text{méca}}&=\frac{dW}{dt} \\
    &=F\frac{dl}{dt} \\
    &=Fv \\
    &=3000\,\mathrm W
    \end{aligned}
    \]

    La puissance mécanique aux roues constitue la puissance utile du groupe motopropulseur. On en déduit donc la puissance P délivrée par le groupe de batteries au groupe motopropulseur, en fonction du rendement \(\eta=0{,}9\) fournie par les batteries :

    车轮处的机械功率是动力总成的有效功率。根据效率 \(\eta=0{,}9\)，可求出电池组向动力总成提供的功率 \(P\)。
    {: .zh }

    \[
    \begin{aligned}
    \eta&=\frac{P_{\text{méca}}}P \\
    P&=\frac{P_{\text{méca}}}\eta \\
    &=\frac{Fv}\eta \\
    &\approx3{,}33\times10^3\,\mathrm W
    \end{aligned}
    \]

    L’intensité du courant total \(I_{tot}\) que doit fournir le bloque de batteries de tension U = 12 V est :

    电压为 \(U=12\,\mathrm V\) 的电池组需要提供的总电流为
    {: .zh }

    \[
    \begin{aligned}
    P&=UI_{\rm tot} \\
    I_{\rm tot}&=\frac PU \\
    &=\frac{Fv}{U\eta} \\
    &\approx278\,\mathrm A
    \end{aligned}
    \]

    Les N = 20 batteries sont branchées en parallèle. L’intensité du courant I que doit fournir chaque batterie est donc :

    \(N=20\) 节电池并联，每节电池需要提供的电流为
    {: .zh }

    \[
    \begin{aligned}
    I&=\frac{I_{\rm tot}}N \\
    &=\frac{Fv}{NU\eta} \\
    &\approx13{,}9\,\mathrm A
    \end{aligned}
    \]

    On en déduit donc l’autonomie \(\Delta t\) du groupe de batteries, chaque batterie ayant une charge \(\Delta Q=100\,\mathrm{A\,h}\) :

    每节电池的电荷量为 \(\Delta Q=100\,\mathrm{A\,h}\)，于是得到电池组的续航时间 \(\Delta t\)。
    {: .zh }

    \[
    \begin{aligned}
    I&=\frac{\Delta Q}{\Delta t} \\
    \Delta t&=\frac{\Delta Q}I \\
    &=\frac{NU\eta\Delta Q}{Fv} \\
    &=7{,}2\,\mathrm h
    \end{aligned}
    \]

    <strong>2.</strong> Correction. On note \(\vec P\) le poids de la voiture, vertical et orienté vers le bas :

    用 \(\vec P\) 表示汽车受到的重力，其方向竖直向下。
    {: .zh }

    \[
    \vec P=m\vec g
    \]

    On choisit un repère cartésien avec : — un axe \(\vec e_x\) le long de la pente, orienté vers le haut ; — un axe \(\vec e_y\) perpendiculaire à la pente, orienté vers l’extérieur. En projetant \(\vec P\) sur les axes \(\vec e_x\) et \(\vec e_y\), on obtient :

    选取直角坐标系，\(\vec e_x\) 沿斜面向上，\(\vec e_y\) 垂直斜面向外。将 \(\vec P\) 投影到两轴上，得
    {: .zh }

    \[
    \vec P=(-mg\sin\alpha\,\vec e_x)+(-mg\cos\alpha\,\vec e_y)
    \]

    On note \(\vec N\) la réaction normale de la pente, orientée suivant \(\vec e_y\). L’accélération de la voiture est nulle suivant \(\vec e_y\), la somme des forces suivant \(\vec e_y\) est donc nulle. On en déduit que la réaction normale \(\vec N\) de la pente compense la composante en \(\vec e_y\) du poids. La force \(F_{pente}\) s’opposant à l’avancement, due au poids de la voiture est donc :

    记斜面沿 \(\vec e_y\) 方向的支持力为 \(\vec N\)。汽车在该方向的加速度为零，故该方向合力为零。支持力抵消了重力在 \(\vec e_y\) 方向的分量。因此重力产生的行驶阻力为
    {: .zh }

    \[
    F_{\rm pente}=mg\sin\alpha
    \]

    Ainsi, on note F la force totale s’opposant à l’avancement de la voiture (on rappelle la force de friction \(F_{friction}\) = 180 N) :

    用 \(F\) 表示汽车行驶时受到的总阻力，已知摩擦力为 \(180\,\mathrm N\)。
    {: .zh }

    \[
    \begin{aligned}
    F&=F_{\rm friction}+F_{\rm pente} \\
    &=F_{\rm friction}+mg\sin\alpha \\
    &\approx1{,}20\times10^3\,\mathrm N
    \end{aligned}
    \]

    Finalement, on en déduit donc l’autonomie \(\Delta t\) du groupe de batteries :

    最终得到电池组的续航时间。
    {: .zh }

    \[
    \begin{aligned}
    \Delta t&=\frac{NU\eta\Delta Q}{Fv} \\
    \Delta t&=\frac{NU\eta\Delta Q}{(F_{\rm friction}+mg\sin\alpha)v} \\
    &\approx1{,}08\,\mathrm h
    \end{aligned}
    \]

!!! warning "Vocabulaire clé &nbsp;&nbsp; 重点词汇<br><span class='zh-title'>练习 3 核心术语</span>"

    - <strong>autonomie</strong>：续航时间 / 续航里程
    - <strong>batterie</strong>：电池
    - <strong>en parallèle</strong>：并联
    - <strong>charge (en A&nbsp;h)</strong>：电荷量（安时）
    - <strong>groupe motopropulseur</strong>：动力总成
    - <strong>rendement</strong>：效率
    - <strong>force résistante à l'avancement</strong>：行驶阻力
    - <strong>pente</strong>：坡度
    - <strong>travail mécanique</strong>：机械功
    - <strong>énergie stockée</strong>：储存的能量

## Questions de cours <span class="heading-zh">课程问答</span>

1. La loi d’Ohm est valable seulement pour les fils conducteurs. Vrai ou faux ?

    欧姆定律只适用于导线吗？
    {: .zh }

2. Pourquoi utilise-t-on des câbles de plus grande section pour transporter des courants importants ?

    为什么输送大电流时选用截面较大的电缆？
    {: .zh }

3. La tension aux bornes d’un conducteur idéal est toujours nulle. Vrai ou faux ?

    理想导体两端的电压总为零吗？
    {: .zh }

4. Une pile de 1,5 V impose toujours une tension de 1,5 V à ses bornes, quelles que soient les conditions d’utilisation. Vrai ou faux ?

    标称 1.5 V 的电池在任何使用条件下端电压都为 1.5 V 吗？
    {: .zh }

5. Quel est le signe de la puissance lorsqu’une batterie se recharge ?

    电池充电时功率的符号是什么？
    {: .zh }

6. Un même dipôle peut, selon son fonctionnement, recevoir ou fournir de l’énergie électrique. Vrai ou faux ?

    同一二端元件能否在不同工作状态下吸收或提供电能？
    {: .zh }

7. L’énergie électrique absorbée par un dipôle est toujours dissipée sous forme de chaleur. Vrai ou faux ?

    二端元件吸收的电能总会全部转化为热吗？
    {: .zh }

8. Si un câble est traversé par un courant d’intensité trop importante, il peut s’échauffer dangereusement. Vrai ou faux ?

    电流过大会使电缆过热并引发危险吗？
    {: .zh }

9. Deux dipôles dissipant la même puissance consomment nécessairement la même quantité d’énergie. Vrai ou faux ?

    耗散功率相同的两个元件一定消耗相同的能量吗？
    {: .zh }

!!! sol ""

    <strong>1.</strong> Correction. Faux. Elle est valable pour les conducteurs ohmiques, dont la tension et l’intensité du courant sont proportionnels, ce qui inclut les fils conducteurs.

    错。欧姆定律适用于电压与电流强度成正比的欧姆导体，导线也包括在内。
    {: .zh }

    <strong>2.</strong> Correction. Augmenter la section d’un câble permet de réduire sa résistance, réduisant ainsi les pertes par effet Joule et la chute de tension.

    增大电缆截面积可以减小电阻，从而降低焦耳损耗和电压降。
    {: .zh }

    <strong>3.</strong> Correction. Vrai. Le potentiel est le même sur toute la longueur du fil.

    对。整根导线上的电势处处相同。
    {: .zh }

    <strong>4.</strong> Correction. Faux. Une pile est une source de tension réelle, et comporte une résistance interne créant une chute de tension en fonction du courant fourni par la pile.

    错。电池是实际电压源，具有内阻，内阻产生的电压降随电池提供的电流而变化。
    {: .zh }

    <strong>5.</strong> Correction. La puissance est négative. En effet, une batterie consomme de l’énergie électrique lorsqu’elle se recharge. En convention générateur, sa puissance est donc négative. De même, le courant fourni par la batterie est aussi négatif.

    功率为负。电池充电时消耗电能，因此按发电机约定，其功率为负。同样，电池提供的电流也为负。
    {: .zh }

    <strong>6.</strong> Correction. Vrai. Les condensateurs et les batteries sont des exemples de dipôles pouvant recevoir de l’énergie électrique pendant leur charge, et fournir de l’énergie électrique pendant leur décharge.

    对。电容器和电池都是充电时能吸收电能、放电时能提供电能的二端元件。
    {: .zh }

    <strong>7.</strong> Correction. Faux. Les dipôles résistifs dissipent l’énergie électrique sous forme de chaleur. Par exemple, les moteurs convertissent l’énergie électrique en énergie mécanique.

    错。电阻性二端元件以热的形式耗散电能。例如，电动机则把电能转化为机械能。
    {: .zh }

    <strong>8.</strong> Correction. Vrai. La puissance dissipée par effet Joule dans un câble est proportionnelle au carré de l’intensité du courant qui le traverse (\(P=RI^2\)). Un courant d’intensité trop importante dans un câble inadapté (de section trop faible par exemple) peut faire chauffer le câble au point de prendre feu.

    对。电缆中因焦耳效应耗散的功率与流过它的电流强度的平方成正比（\(P=RI^2\)）。过大的电流流过不合适的电缆（例如截面过小）时，可能使电缆发热直至起火。
    {: .zh }

    <strong>9.</strong> Correction. Faux. L’énergie électrique est obtenue en multipliant la puissance électrique par un intervalle de temps. Deux dipôles dissipant la même puissance, pendant un intervalle de temps différent, consomment une énergie totale différente.

    错。电能等于电功率乘以时间间隔。两个元件耗散的功率相同，若持续时间不同，消耗的总能量也不同。
    {: .zh }

!!! warning "Vocabulaire clé &nbsp;&nbsp; 重点词汇"

    - <strong>chute de tension</strong>：电压降
    - <strong>convention générateur</strong>：发电机符号约定
    - <strong>effet Joule</strong>：焦耳效应

## Courant électrique variable <span class="heading-zh">变电流</span>

Dans un fil, \(I(t)=at^2+bt+c\), avec \(a=2\,\mathrm{A\,s^{-2}}\), \(b=-3\,\mathrm{A\,s^{-1}}\) et \(c=5\,\mathrm A\). Quelle charge traverse une section du fil entre \(2\) et \(5\) secondes ?

导线中的电流为 \(I(t)=at^2+bt+c\)，其中 \(a=2\,\mathrm{A\,s^{-2}}\)、\(b=-3\,\mathrm{A\,s^{-1}}\)、\(c=5\,\mathrm A\)。从第 2 秒末到第 5 秒末，通过导线横截面的电荷量是多少？
{: .zh }

!!! sol ""

    Correction. On calcule la charge qui traverse une section du fil durant un intervalle de temps dt :

    计算时间间隔 \(dt\) 内通过导线某一截面的电荷量。
    {: .zh }

    \[
    \begin{aligned}
    I&=\frac{dQ}{dt} \\
    dQ&=Idt \\
    \Delta Q&=\int_2^5(at^2+bt+c)dt \\
    &=\left[\frac{at^3}3+\frac{bt^2}2+ct\right]_2^5 \\
    &=\left(\frac{2\times5^3}3-\frac{3\times5^2}2+5\times5\right)-\left(\frac{2\times2^3}3-\frac{3\times2^2}2+5\times2\right) \\
    &=61{,}5\,\mathrm C
    \end{aligned}
    \]

!!! warning "Vocabulaire clé &nbsp;&nbsp; 重点词汇"

    - <strong>section transversale</strong>：横截面
    - <strong>charge totale</strong>：总电荷量
