# 圆形台球桌上，反弹多少次才回到出发点？

[Sean Eberhard 在 2015 年 8 月 22 日的提问](https://math.stackexchange.com/questions/1405746/trajectories-on-a-circular-billiards-table)给定单位圆内的出发点 $C=(c,0)$，$0<c<1$，问出发后恰经 $n$ 次反弹再经过 $C$ 的轨道数。按照原帖，按初速度区分轨道，**仅计向上出发的方向**。上下反射的一对只数其中一条。这里给出两种读法的精确公式。

- $F_n(c)$ 数在第 $n$ 次反弹之后、第 $n+1$ 次反弹之前经过 $C$ 的方向，允许此前也经过 $C$。
- $G_n(c)$ 另要求这次是出发后第一次经过 $C$。

原帖评论用正五边形和五角星举例，提醒人们注意重复周期及自交。两个问题的区别确实影响答案。例如 $F_6(1/2)=3$，$G_6(1/2)=2$。

**主要结果。** 以下均是从开区间内取的单侧极限。以 $\varphi$ 表示欧拉函数，方括号表示事件的指示数。

$$
\lim_{c\to0^+}F_n(c)=\lim_{c\to0^+}G_n(c)=[n\text{ 为偶数}].
$$

$$
\lim_{c\to1^-}F_n(c)=2n-3\quad(n\ge2),\qquad
\lim_{c\to1^-}G_n(c)=\varphi(n)+n-1-[n\text{ 为奇数}]\quad(n\ge3).
$$

$F_1=G_1=0$，$F_2=G_2=1$。特别地，五次反弹在靠近圆心时两种计数均为 0，靠近边界时均为 7。第 2、3 节处理每个 $c$，含恰好相切或同时满足多种返回条件的例外值。

**已有工作。** Brack 与 Roccia 在 [2009 年的圆形台球论文](https://arxiv.org/abs/0905.0347) 第 3 节已经给出闭合轨道分类、周期轨道和非周期轨道的方程以及分岔分析，见式 (27)–(32)、(45)–(46)。该文第 3.1 节还指出某些孤立半径会出现重复通过。本文沿用这一区分，重点在给出无须逐支解方程的计数、排除先前返回的精确规则以及两端极限。不主张闭合轨道分类本身是新发现。

## 1. 用有向弦表示运动

写初速度 $v=(-\sin\theta,\cos\theta)$，其中 $-\pi/2<\theta<\pi/2$。弦的右法向为 $u=(\cos\theta,\sin\theta)$。记

$$
x=c\cos\theta,\qquad \alpha=\arccos x,\qquad 0<\alpha<\pi/2.
$$

初始弦的方程为 $u\cdot X=x$，沿运动方向的两个端点极角依次为 $\theta-\alpha,\theta+\alpha$。关于撞击点的法线对称地反射，下一条弦的两个端点极角变成 $\theta+\alpha,\theta+3\alpha$。所以第 $n$ 次反弹后法向旋转了 $2n\alpha$，弦到圆心的距离仍为 $x$。由于 $C$ 严格位于圆内，它在这条直线上就必在该段运动中被经过。因此返回的充要条件是

$$
\cos(\theta+2n\alpha)=\cos\theta
\quad\Longleftrightarrow\quad
\begin{cases}
P_n:\ n\alpha\in\pi\mathbb Z,\quad\text{或}\\
S_n:\ \theta+n\alpha\in\pi\mathbb Z .
\end{cases}
$$

$P_n$ 意味着有向弦回到初始状态。两条件同时成立当且仅当 $\theta=0$ 且 $n\arccos c\in\pi\mathbb Z$。这种竖直方向只计入 $S_n$。水平的两个方向不在本题计数内。若要数所有初速度，普通返回为 $2F_n+2$，首次返回为 $2G_n+2[n=1]$。

## 2. 任意半径的普通返回

置 $L=(n-1)/2$，$R=(n+1)/2$。令 $s_n$ 为 $S_n$ 的方向数。定义

$$
g(\theta)=\frac{\theta+n\arccos(c\cos\theta)}{\pi}.
$$

其左右端点极限为 $L,R$，两端不取。直接求导得

$$
\pi g'=1+\frac{nc\sin\theta}{\sqrt{1-c^2\cos^2\theta}},\qquad
\pi g''=\frac{nc(1-c^2)\cos\theta}{(1-c^2\cos^2\theta)^{3/2}}>0.
$$

当 $nc\le1$ 时，$g$ 在开区间上严格递增，因此 $s_n=[n\text{ 为偶数}]$。即使 $nc=1$，左端也仍然排除。

当 $nc>1$ 时，唯一极小点及极小值为

$$
\theta_*=-\arcsin\frac{\sqrt{1-c^2}}{c\sqrt{n^2-1}},\qquad m=g(\theta_*).
$$

两条单调支的值域为 $[m,L)$ 和 $[m,R)$。计算其中整数个数，且在 $m$ 本身为整数时仅计一次，得到

$$
s_n=\lceil L\rceil+\lceil R\rceil-2\lceil m\rceil-[m\in\mathbb Z].
$$

对 $P_n$，取 $\alpha=k\pi/n$。只有 $1\le k<n/2$ 可用。令

$$
K_n(c)=\{k\in\mathbb Z:1\le k<n/2,\ \cos(k\pi/n)<c\}.
$$

严格小于时有两个非零方向。等号对应的竖直方向已计入 $s_n$。因此

$$
\boxed{F_n(c)=s_n+2\,|K_n(c)|.}
$$

## 3. 任意半径的首次返回

**先从 $S_n$ 剔除较早返回。** 若同一个 $\theta$ 同时满足 $S_n$ 和 $S_j$，其中 $0<j<n$，两式相减即得 $P_{n-j}$。所以在 $S_n$ 中，较早返回等价于存在较早的 $P_p$。取最小这样的 $p$，则 $\alpha=k\pi/p$，$\gcd(k,p)=1$。反过来每个这样的既约角，在 $S_n$ 中至多对应一个 $\theta$，因为 $\theta\equiv-n\alpha\pmod\pi$，而允许区间长度为 $\pi$ 且不取端点。它存在恰当且仅当

$$
c\,|\cos(nk\pi/p)|=\cos(k\pi/p).
$$

右边为正，故绝无水平端点混入。令 $E_n(c)$ 为满足此等式、$3\le p<n$、$1\le k<p/2$、$\gcd(k,p)=1$ 的整数对数。既约表示唯一，所以一条轨道即使多次提前返回，也只扣一次。

**再处理 $P_n$ 的非竖直方向。** 对 $k\in K_n(c)$，若 $\gcd(k,n)>1$，有向弦已经提前回到初态。其余情形中，较早返回必须是 $S_j$，即 $\theta\equiv-jk\pi/n\pmod\pi$。因为 $k$ 与 $n$ 互素，当 $1\le j<n$ 时，$jk$ 模 $n$ 取遍所有非零剩余类。两个相反符号的 $\theta$ 要么都被排除，要么都保留。由于 $0<|\theta|<\alpha$，恰应排除 $|\theta|=\ell\pi/n$ 且 $1\le\ell<k$ 的情况。因此令

$$
K_n^*(c)=\left\{k\in K_n(c):
\gcd(k,n)=1,\quad
c\cos(\ell\pi/n)\ne\cos(k\pi/n)\ \text{对所有整数 }1\le\ell<k
\right\}.
$$

合并这两个不交的部分便有

$$
\boxed{G_n(c)=s_n-E_n(c)+2\,|K_n^*(c)|.}
$$

例如在 $n=6,c=1/2$ 时，$s_6=3$，$K_6$ 为空。唯一剔除项为 $(p,k)=(3,1)$，即竖直方向。

## 4. 极限和最大值

固定 $n$，当 $c$ 足够小时，$nc\le1$，且所有涉及的有限个正余弦阈值都尚未达到。因此只剩一个偶数次方向或零个奇数次方向。

当 $c\to1^-$ 且 $n\ge2$ 时，$\theta_*\to0$，$m\to0$。对 $c<1$ 有 $\alpha>|\theta|$，故 $m>0$，最终 $0<m<1$。于是 $s_n=n-1-[n\text{ 为奇数}]$，且 $|K_n(c)|=\lfloor(n-1)/2\rfloor$。首次返回公式中需要检验的等式只涉及有限个固定半径，故在 1 的某个左邻域内没有例外。若 $n\ge3$，小于 $n/2$ 的既约分子恰有 $\varphi(n)/2$ 个，这是把 $k$ 与 $n-k$ 配对所得。代回便得开头的两个极限。

它们也是对应计数在开区间内的最大值。因为 $m>0$ 时两个单调支能取到的整数个数不超过 $0<m<1$ 时的数目，单调的 $nc\le1$ 情形也不超过这一数目，且两类 $K$ 的基数各自不超过上段的满额。$c=0$ 时所有方向首次反弹便回到圆心，$c=1$ 时出发点落在边界，两者都不能直接代替单侧极限。

## 5. 不用浮点数判特殊角

[check.py](check.py) 支持任意有理数 $q=c^2\in(0,1)$。两种方法均只对多项式做有理运算。先去重根，再用 Sturm 定理数实根，按规定单独处理端点。第一种方法把初速度方向编码为

$$
t=\tan\theta\cot\alpha=\frac{c\sin\theta}{\sqrt{1-c^2\cos^2\theta}}\in(-c,c),\qquad
x^2=\frac{q-t^2}{1-t^2}.
$$

$t$ 严格递增且遍历该开区间，这也可由 $g''>0$ 看出。令 $d=\lfloor n/2\rfloor$，

$$
A_n(t)=\sum_{j=0}^d\binom n{2j+1}(q-1)^j(q-t^2)^{d-j},\qquad
B_n(t)=\sum_{j=0}^d\binom n{2j}(q-1)^j(q-t^2)^{d-j}.
$$

越界二项式系数取零。展开 $(\cos\alpha+i\sin\alpha)^n$，将 $x\sin(n\alpha)/\sin\alpha$ 和 $\cos(n\alpha)$ 都乘以正数 $(1-t^2)^d/x^{n-2d}$，即分别得到 $A_n,B_n$。所以 $P_n$ 对应 $A_n=0$，$S_n$ 对应 $A_n+tB_n=0$。积的不同根给出普通返回，去掉与所有更小下标对应的公共根便是首次返回。即使 $c$ 无理，代入端点所得 $a+b\sqrt q$ 的符号也可用有理数比较确定。

第二种方法取 $u=x^2\in(0,q]$，用切比雪夫多项式 $T_n(x)=\cos(n\alpha)$、$U_{n-1}(x)=\sin(n\alpha)/\sin\alpha$。$P_n$ 的非竖直部分对应 $U_{n-1}(x)=0$ 在 $0<u<q$ 的根，去掉可能的 $x$ 因子后可写为 $u$ 的多项式。每根计两次。$S_n$ 对应 $qT_n(x)^2-u=0$ 在 $0<u\le q$ 的不同根。每个这种根恰给出一个方向，因为 $\theta\equiv-n\alpha\pmod\pi$。按第 3 节的排除规则，$S_n$ 只需去掉早先的 $P_j$，而 $P_n$ 非竖直部分要去掉早先的两类根。即使早先的 $S_j$ 只直接排除一个符号，另一符号也满足 $S_{n-j}$。

运行 `python3 check.py` 会比对 132 组参数，涵盖竖直方向、首次与普通返回不同、临界相切等情形。运行 `python3 check.py 6 1/4` 会返回 `(3, 2)`。例如 $n=5,c=4/5$ 时极小点为 $t=-1/5$，恰为 $A_5+tB_5$ 的重根，两套方法都只计一次，答案是 `(4, 4)`。
