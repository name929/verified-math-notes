# 反向披萨问题 · The reverse pizza problem

2015 年 12 月 16 日，user252450 在 [Math Stack Exchange 第 1578770 题](https://math.stackexchange.com/questions/1578770/the-reverse-pizza-problem) 提出了披萨定理的逆问题。过披萨上的一点作 $n$ 条直线，相邻方向夹角为 $\pi/n$。两人按顺序交替拿走这 $2n$ 块。如果无论选哪个交点、第一刀朝哪个方向，两人所得面积都相等，披萨一定是圆盘吗？

**定理。** 设 $K$ 是平面内面积有限且为正的闭凸集，$n$ 是固定的正整数。上述分法对每个交点和方向都公平，当且仅当 **$K$ 是圆盘，且 $n$ 为至少 $4$ 的偶数**。必要性仅需对所有内点和方向成立。充分性包括交点在边界上的情况，仍按角区顺序交替分配，空角区的面积记作零。

面积条件不能完全省略。若按原帖字面允许任意闭凸集，一条线段也会使两人的面积永远都是零。若把两份无穷大也算相等，整个平面又是反例。以下讨论通常意义上能分成两份的披萨。凸集面积为正就含有一个小圆盘，若无界，它会含有以该圆盘的一条直径为底、高任意大的三角形（可按远点选取直径），故面积有限保证有界。

## 1. 公平迫使一个角向积分为零

将平面等同于复平面，记 $D=\operatorname{int}K$，$dA$ 为面积元。闭凸体的边界是可求长的简单闭曲线，面积为零，$K=\overline D$。对 $z\in D$ 定义

$$
M_k(z)=\int_D e^{-ik\arg(w-z)}\,dA(w),\qquad k=1,2,\ldots.
$$

取 $s(t)=\operatorname{sgn}(\sin nt)$。第一刀方向为 $\alpha$ 时，两份面积之差（至多相差一个总符号）是

$$
B_z(\alpha)=\int_D s(\arg(w-z)-\alpha)\,dA(w).
$$

刀线的面积为零，故其取值无关紧要。将 $B_z(\alpha)$ 乘以 $e^{-in\alpha}$，从 $0$ 积到 $2\pi$。交换积分次序并换元 $t=\arg(w-z)-\alpha$，得到

$$
\int_0^{2\pi} B_z(\alpha)e^{-in\alpha}\,d\alpha
= M_n(z) \int_0^{2\pi}s(t)e^{int}\,dt
=4i M_n(z).
$$

最后一步来自 $\int_0^{2\pi}|\sin nt|\,dt=4$，余弦部分为零。因此公平蕴含

$$
M_n=0\quad\text{在整个 }D\text{ 内成立。} \tag{1}
$$

仅这一个必要条件就足以推出形状与刀数的全部限制。

## 2. 偶数刀时，边界必须是圆

令 $n=2m$，$m\ge 1$。以逆时针为正向，定义在 $D$ 内全纯的函数

$$
C_j(z)=\frac{1}{2\pi i}\int_{\partial D}\frac{\bar w^j}{w-z}\,dw,
\qquad j=0,1,\ldots,m+1.
$$

这里 $C_0=1$。对 $f(w)=(\bar w-\bar z)^{m+1}/(w-z)^m$ 用复形式的格林公式 $\int_{\partial D} f\,dw=2i\int_D \partial_{\bar w} f\,dA$。可先挖掉以 $z$ 为心、半径 $\varepsilon$ 的小圆盘，小圆周上的 $|f|=\varepsilon$，故其积分趋于零。凸域有 Lipschitz 边界，格林公式也适用于带角点的情形。于是

$$
\begin{aligned}
\frac{m+1}{\pi}M_{2m}(z)
&=\frac{1}{2\pi i}\int_{\partial D}
\frac{(\bar w-\bar z)^{m+1}}{(w-z)^m}\,dw\\
&= \sum_{j=0}^{m+1}\binom{m+1}{j}(-\bar z)^{m+1-j}
\frac{C_j^{(m-1)}(z)}{(m-1)!}.
\end{aligned} \tag{2}
$$

第二行用了二项式展开和对 $z$ 的逐次求导。若一个关于 $\bar z$ 的多项式以全纯函数为系数，且在开集上恒为零，反复作用 $\partial_{\bar z}$ 即可从最高次向下推出所有系数都为零。结合 (1) 和 (2)，每个 $C_j^{(m-1)}$ 都为零。

当 $m=1$ 时，这与 $C_0=1$ 矛盾，排除两刀。当 $m\ge2$ 时，$D$ 连通，所以每个 $C_j$ 在 $D$ 内都是次数至多 $m-2$ 的多项式，记作 $P_j$。

### 从内域的多项式得到外域的增长限制

对 $j\ge1$ 令

$$
G_j(z)=\frac{j}{\pi}\int_D \frac{\bar w^{j-1}}{w-z}\,dA(w).
$$

它在整个平面连续，在 $E=\mathbb C\setminus K$ 全纯，且在无穷远为 $O(1/|z|)$。连续性可由拆分积分得到，因密度有界，半径 $\delta$ 以内的奇点贡献至多为常数乘 $\delta$，远离奇点的部分可直接取极限。对 $\bar w^j/(w-z)$ 再用一次格林公式，挖去的小圆周按逆时针方向积分并除以 $2\pi i$ 后趋于 $\bar z^j$，因此

$$
P_j(z)=\bar z^j+G_j(z)\qquad (z\in D).
$$

将多项式 $P_j$ 定义到全平面。在 $E$ 上令 $S_j=P_j-G_j$。这些全纯函数连续延伸到边界，边界值为 $\bar z^j$。于是 $S_1^{m+1}-S_{m+1}$ 在边界上恒为零。在无穷远它至多按多项式增长，故在整个外域也恒为零。具体地，取 $z_0\in D$，除以 $(z-z_0)^N$，其中 $N>(m+1)(m-2)$，在充分大的圆内的外域用最大模原理，再令圆半径趋于无穷。

如果 $P_1$ 的次数是 $d\ge1$，则 $S_1^{m+1}$ 在无穷远的首项次数为 $(m+1)d$，而 $S_{m+1}$ 至多为 $m-2$ 次，矛盾。因此 $P_1=c$ 为常数。

### 边界上的距离恒定

外域全纯函数 $H(z)=(z-\bar c)G_1(z)$ 在边界的取值为

$$
(z-\bar c)(c-\bar z)=-|z-\bar c|^2,
$$

在无穷远的极限为 $-|D|/\pi$，其中 $|D|$ 是面积。对 $\operatorname{Im} H$ 和它的相反数在截断外域用最大值原理，令外半径趋于无穷，可知 $H$ 处处为实值。由于外域连通，$H$ 为常数。因此

$$
|z-\bar c|^2=|D|/\pi\qquad(z\in\partial D).
$$

简单闭曲线若包含于一个圆周，就等于该圆周（去掉圆周上一点后的空间同胚于一条直线，容不下简单闭曲线）。由凸性，$K$ 正是相应的闭圆盘。

## 3. 奇数刀时，没有满足条件的形状

写 $n=2m+1$，其中 $m\ge0$。使用

$$
\partial_z=\tfrac12(\partial_x-i\partial_y),\qquad
\partial_{\bar z}=\tfrac12(\partial_x+i\partial_y),
\qquad z=x+iy.
$$

若 $w-z=r e^{i\theta}$，直接求导给出

$$
\partial_{\bar z}e^{-ik\theta}
=-\frac{k}{2r}e^{-i(k-1)\theta},\qquad
\partial_z e^{-ik\theta}
=\frac{k}{2r}e^{-i(k+1)\theta}.
$$

这两个公式也在分布意义下成立。挖掉奇点附近的半径 $\varepsilon$ 小圆盘作分部积分，边界项是 $O(\varepsilon)$，而右边的 $1/r$ 局部可积。将公式对 $w$ 积分得到

$$
\partial_{\bar z}M_k=-\frac{k}{k-2}\partial_z M_{k-2}\quad(k\ge3),\qquad
\partial_{\bar z}M_1=-\tfrac12 U,\qquad
U(z)=\int_D\frac{dA(w)}{|w-z|}.
$$

这些积分在 $D$ 内都是光滑函数。事实上，在任一内点附近，可把积分核用光滑截断函数拆开。奇点附近的部分仅依赖 $w-z$ 且支撑落在 $D$ 内，故其积分局部为常数。其余部分可以逐次求导。

反复应用上式并交换偏导可得 $\partial_{\bar z}^m M_{2m+1}=(-1)^m(2m+1)\partial_z^m M_1$。结合 (1) 得到 $\partial_z^m M_1=0$，再作用一次 $\partial_{\bar z}$ 得到 $\partial_z^m U=0$。若 $m=0$，这与 $U>0$ 矛盾。若 $m\ge1$，由于 $U$ 为实值，也有 $\partial_{\bar z}^m U=0$。任意总阶为 $2m-1$ 的实偏导都能展开为这两个复偏导的组合，每项中至少有一种出现 $m$ 次，故全都为零。沿内点发出的线段用泰勒公式，利用凸性可知 $U$ 在 $D$ 内是次数至多 $2m-2$ 的多项式。

### 边界附近的矛盾

取内点及其到边界的距离 $R>0$，得到一个与边界相切的内圆盘。选接触点为原点，将圆心转到 $(0,R)$。凸集在原点有支撑线，它同时支撑内圆盘，故只能为 $y=0$，并且 $K\subseteq\{y\ge0\}$。

势函数 $U$ 在边界也连续，理由与 $G_j$ 的连续性相同。令 $0<h<R/2$，$z_h=(0,h)$，$r=|w|$，$s=|w-z_h|$，$w=(x,y)$。则

$$
\frac{U(z_h)-U(0)}h
=\int_D \frac{1/s-1/r}{h}\,dA(w)
=\int_D \frac{2y-h}{rs(r+s)}\,dA(w).
$$

区分三部分即可给出趋于正无穷的下界。

1. 在 $r<2h$ 内，第一种被积式至少为 $-1/(hr)$，这部分积分至少为 $-4\pi$。
2. 在 $r\ge2h$ 内，$r/2\le s\le 3r/2$。若有负贡献，被积式也至少为 $-2h/r^3$，全部负贡献合计至少为 $-2\pi$。
3. 扇形 $2h\le r<R$、$y\ge r/2$ 包含在内圆盘内，因为 $r^2<2Ry$。这里 $2y-h\ge r/2$，被积式至少为 $2/(15r^2)$。扇形张角为 $2\pi/3$，贡献至少为 $\frac{4\pi}{45}\log\frac{R}{2h}$。

故差商趋于正无穷。多项式沿该线段向端点延伸的差商有有限极限，矛盾。由此排除了所有奇数刀。

## 4. 圆盘确实满足条件

设圆心为原点，半径为 $R$，交点为 $z$，$|z|\le R$。令 $u=(\cos\theta,\sin\theta)$，$p=z\cdot u$。沿该射线在圆盘中的长度为

$$
\rho(\theta)=-p+\sqrt{p^2+R^2-|z|^2}.
$$

该式在交点位于边界、射线向外时也正确，此时长度为零。两条反向射线给出

$$
\rho(\theta)^2+\rho(\theta+\pi)^2=2(R^2-|z|^2)+4p^2.
$$

当 $n$ 为偶数时，反向射线对应同一位取餐者。将极坐标面积公式中的反向贡献成对合并，得到 $B_z(\alpha)$ 等于上式右边与 $s(\theta-\alpha)$ 的乘积在整周上的积分乘 $1/4$。右边只有频率 $0,\pm2$。而 $s(\theta-\alpha)$ 平移 $\pi/n$ 后变号，故对于任何 $|k|<n$，它与 $e^{ik\theta}$ 的整周积分为零（平移后积分乘以 $-e^{ik\pi/n}\ne1$）。当偶数 $n\ge4$ 时，三个频率均被消去，分配恒公平。证毕。

## 复核与出处

证明不依赖数值计算。[check.py](check.py) 用有理数核对式 (2) 在一组圆盘及椭圆上的值，并用独立的极坐标积分检查非中心交点、边界交点与不同刀数。执行 `python3 check.py` 即可。数值试验仅用于检查公式与符号。

原题来自 [user252450，2015 年](https://math.stackexchange.com/questions/1578770/the-reverse-pizza-problem)。圆盘上的正向结论属于经典披萨定理，可参阅 [Mabry 与 Deiermann 的论文](https://lsusmath.rickmabry.org/rmabry/pizza/Pizza_Conjecture.pdf)。[Ehrenborg、Morel 和 Readdy 的推广](https://arxiv.org/abs/2105.07288)涉及具有给定对称性的集合和受轨道条件限制的交点。本题所问的是从所有交点和方向的公平性反推形状。
