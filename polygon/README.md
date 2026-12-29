# An area inequality for cyclic differences of polygon side lengths

[Đào Thanh Oai, MathOverflow question 426277, 9 July 2022](https://mathoverflow.net/questions/426277/stronger-conjectured-inequality-for-area-of-a-polygon) asks for a bound on the area of a polygon in terms of its successive side lengths. A Fourier calculation proves the conjecture, gives a larger coefficient for every $n\ge5$, and determines the best coefficient for every even $n$.

## Statement

Let $A$ be the area of a simple polygon with $n\ge3$ vertices. Number its sides cyclically, write $l_j$ for the length of side $j$, and put

$$
a=\frac{\pi}{n},\qquad S=\sum_{j=0}^{n-1} l_j^2,
\qquad V=\sum_{j=0}^{n-1}(l_{j+1}-l_j)^2.
$$

Then

$$
4\tan(a)A\le S-\frac{V}{n-2}.
$$

For a polygon of positive area, equality holds exactly for rectangles when $n=4$ and regular polygons otherwise. Convexity is unnecessary.

For $n\ge4$ the stronger bound takes the form

$$
4\tan(a)A\le S-C_n V,\qquad
C_n=\begin{cases}
1/(4\cos^2 a) & n\text{ even},\\
1/(4\cos a\cos^2(a/2)) & n\text{ odd}.
\end{cases}
$$

For even $n$ the value of $C_n$ is optimal. No optimality claim is made here for odd $n\ge5$. The argument also applies to any closed polygonal chain when $A$ denotes the absolute value of its signed area.

## A Fourier decomposition of the deficit

Orient the polygon counterclockwise and identify its vertices with complex numbers $z_j$. Let $e_j=z_{j+1}-z_j$ and $\omega=\exp(2\pi i/n)$. Expand

$$
z_j=\sum_{k=0}^{n-1} b_k\omega^{jk},\qquad
e_j=\sum_{k=0}^{n-1} c_k\omega^{jk},\qquad c_k=(\omega^k-1)b_k.
$$

In particular, $c_0=0$. Summing the geometric progression $\sum_j\omega^{(k-h)j}$ gives $n$ when $k=h$ and zero otherwise. Orthogonality and the shoelace formula therefore give

$$
S=n\sum_{k=1}^{n-1}|c_k|^2,\qquad
2A=\operatorname{Im}\sum_j\overline{z_j}z_{j+1}
=n\sum_{k=1}^{n-1}\sin(2ka)|b_k|^2.
$$

As $|\omega^k-1|^2=4\sin^2(ka)$, it follows that

$$
S-4\tan(a)A
=n\sum_{k=1}^{n-1}\big(1-\tan(a)\cot(ka)\big)|c_k|^2. \tag{1}
$$

Rotate each side through the angle $2a$ before comparing it to its successor. This choice makes the regular polygon contribute zero. The reverse triangle inequality yields

$$
V\le W:=\sum_j|e_{j+1}-\omega e_j|^2
=4n\sum_{k=1}^{n-1}\sin^2((k-1)a)|c_k|^2. \tag{2}
$$

The $k=1$ terms in (1) and (2) both vanish. For $2\le k\le n-1$ the ratio of the two coefficients is

$$
\frac{1-\tan(a)\cot(ka)}{4\sin^2((k-1)a)}
=\frac{1}{4\cos a\sin(ka)\sin((k-1)a)}.
$$

Now $2\sin(ka)\sin((k-1)a)=\cos a-\cos((2k-1)a)$. The odd multiples of $a$ closest to $\pi$ are $\pi\pm a$ for even $n$ and $\pi$ itself for odd $n$. Both alternatives occur in the stated index range for $n\ge4$. Thus the maximum sine product is $\cos a$ and $\cos^2(a/2)$ respectively. This proves

$$
S-4\tan(a)A\ge C_n W\ge C_n V.
$$

For $n=4$ the coefficient is $1/2$. For $n=5$ its reciprocal is $(5+3\sqrt5)/4<3$. For $n\ge6$ its reciprocal is strictly below $4\le n-2$. Hence the conjectured bound follows in all these cases. For $n\ge5$, equality in the conjectured bound forces $V=0$ and then $W=0$. Thus $e_{j+1}=\omega e_j$ at every step, giving precisely regular polygons.

## Triangles, quadrilaterals and optimality

For a triangle write its side lengths as $y+z,z+x,x+y$ with $x,y,z\ge0$. Then $S-V=4(xy+yz+zx)$ and Heron's formula gives $A^2=xyz(x+y+z)$. The desired inequality follows from

$$
(xy+yz+zx)^2-3xyz(x+y+z)
=\tfrac12\big((xy-yz)^2+(yz-zx)^2+(zx-xy)^2\big)\ge0.
$$

For positive area, equality requires $x=y=z$.

For a quadrilateral write its lengths as $p,q,r,s$. Then $S-V/2=(p+r)(q+s)$. The two diagonals give $2A\le pq+rs$ and $2A\le qr+sp$ by the triangle area bound, using absolute triangle areas even for a concave quadrilateral. Equality in their sum requires perpendicularity of each consecutive pair of sides, hence a rectangle. All rectangles attain equality.

For any even $n\ge4$ take

$$
e_j=\omega^j(1+\varepsilon(-1)^j),\qquad 0<\varepsilon<1.
$$

The edges close by the two geometric sums at frequencies $1$ and $1+n/2$. They form a strictly convex polygon. Indeed, measured to the left of a given directed side, the successive changes in height are positive over the next $n/2-1$ sides, zero at the opposite side, then negative until the path closes. All other vertices lie strictly to its left. Equation (2) is exact because $e_{j+1}$ and $\omega e_j$ point in the same direction. The only frequency contributing to (1) is $1+n/2$, where the coefficient ratio equals $C_n$. Since $V=4n\varepsilon^2>0$, no larger coefficient works.

## The additional identity for equiangular pentagons

For $n=5$ and equal interior angles a rotation gives $e_j=\omega^j l_j$. In the Fourier expansion of the real lengths, the coefficients at frequencies 1 and 4 vanish by closure and conjugacy. The remaining frequencies 0, 2 and 3 shift to 1, 3 and 4 for the edges, with $|c_3|=|c_4|$. Also $W=V$. When the polygon is nonregular, (1) and (2) give

$$
\frac{S-4\tan(a)A}{V}
=\frac{3+\tan(a)\cot(2a)}{8\sin^2(2a)}
=\frac1{\sqrt5}
$$

by $\cos a=(1+\sqrt5)/4$. The equivalent identity without division by $V$ holds also in the regular case.

## Relation to earlier work and verification

The [2018 question on squared lengths](https://mathoverflow.net/questions/304665) omits the difference term. A [separate 2018 question](https://mathoverflow.net/questions/299056) uses differences over all unordered pairs. B. Bogosel's [A sharp polygonal Finsler–Hadwiger inequality, Corollary 2.2 (2026)](https://arxiv.org/abs/2611.32244) provides an indirect proof of the five-sided case of the original conjecture. In fact $V\le4\sum_j(l_j-\bar l)^2=(4/n)\sum_{i<j}(l_i-l_j)^2$, and $5(1-\tan(\pi/5))/4>1/3$. For $n\ge6$ the same elementary variance estimate and the classical polygonal isoperimetric bound already give the requested coefficient. The Fourier argument above is independent and gives the optimal cyclic-difference coefficient for even $n$.

Run [polygon.py](polygon.py) with Python 3.9 or later. It compares the formulas with direct vertex computations for simple polygons, checks the spectral minimum, and tests the even-sided equality family and pentagon identity. These finite floating-point checks serve as diagnostics. The proof uses exact identities throughout.
