# The odd area of unit disks with concyclic centers

[中文证明和详细的数值界](README.md) · [Interval certificate](check.py) · [Independent check](audit.py)

**Theorem.** For an odd number of unit disks with centers on a common circle, the area covered an odd number of times is at least $\pi$. Equality holds exactly when canceling pairs of identical disks leaves one disk.

The lower bound for center-circle radius $r\le1$ is known. [Carmel and Pinchasi (2023)](https://ajc.maths.uq.edu.au/pdf/87/ajc_v87_p148.pdf) discuss the remaining $r>1$ case on p. 159. See also the [EPFL problem statement](https://www.epfl.ch/labs/disopt/wp-content/uploads/2023/01/odd_area_of_unit_disc.pdf). The hypothesis on the centers matters, as shown by [Steinerberger's counterexample for arbitrary centers](https://arxiv.org/abs/2606.08337).

## Reduction to a one-dimensional inequality

Write $a(t)$ for the measure of starting angles of half-open arcs of angular length $t$ containing an odd number of center angles, with multiplicities. This continuous function is subadditive for sums at most $2\pi$, since concatenating arcs with an odd total count requires at least one odd count. Complementary arcs have opposite parity, so $a(\pi)=\pi$ and $a(2\pi)=2\pi$. Set $D(t)=a(t)-t$.

Suppose $r>1$, and put $\alpha=\arcsin(1/r)$ and $T=2\alpha$. At radial distance $\rho\in[r-1,r+1]$, a point is covered precisely by the disks with center angles within half an arc of angular length

$$
t(\rho)=2\arccos\frac{\rho^2+r^2-1}{2r\rho}
$$

about the point's polar angle. Push the measure $2\rho\,d\rho$ forward by $t(\rho)$. Its mass above $t$ is the difference of the squares of $r\cos(t/2)\pm\sqrt{1-r^2\sin^2(t/2)}$, giving the density

$$
w(t)=-\frac d{dt}\left(4r\cos(t/2)\sqrt{1-r^2\sin^2(t/2)}\right).
$$

The total mass is $4r$, and the first moment is $2\pi$ by applying the same formula to one disk. Thus twice the excess area over $\pi$ is $\int_0^T D(t)w(t)\,dt$.

Two kinds of nonnegative densities integrate $D$ to a nonnegative value.

1. Densities symmetric about $\pi/2$ on $[0,\pi]$, by subadditivity at $\pi$.
2. Nondecreasing densities on their support $[u,v]\subset[0,\pi]$ with normalized mean $\mu$ such that $m\mu\in\{\pi,2\pi\}$ and $m\mu\le(m-1)v+u$ for an integer $m\ge2$. By [Wang and Wang, Corollary 2.9](https://sas.uwaterloo.ca/~wang/papers/2011Wang-Wang-JMVA.pdf#page=13), there is a coupling of $m$ copies of the normalized law with constant sum $m\mu$. Subadditivity gives $m\mathbb E a(X)\ge a(m\mu)=m\mu$. For unbounded densities one can first cap the density and renormalize. Capping only decreases the mean, so the coupling still applies. Pass to the limit in $m\mathbb E a(X_j)\ge a(m\mu_j)$ by continuity.

## Radii close to one

Let $1<r<\sqrt5/2$, $\tau=\pi-T=2\arccos(1/r)<0.93$, and set

$$
b=\frac{\pi+\sqrt{\pi^2-3\pi\tau+3\tau^2}}3,\quad
\lambda=\frac{12(r-1)}{\tau(b-\tau/2)},\quad
p(t)=\lambda\min(t,\tau)\mathbf1_{[0,b]}(t).
$$

Here $\pi/2\le b\le2\pi/3<T$. The mass of $p$ is $12(r-1)$ and its mean is $\pi/3$, so type 2 applies with $m=3$. Remove also the type 1 density $s(t)=(w(\min(t,\pi-t))-w(\tau))_+$ on $[0,\pi]$.

To check the remainder, put $z=r^2\sin^2(t/2)$. Differentiation gives

$$
w'(t)=r\cos(t/2)\frac{1+r^2-6z+4z^2}{(1-z)^{3/2}} .
$$

The numerator polynomial is decreasing up to $z=r^2/2<5/8$ and takes value $(r^2-1)^2$ there. Thus $w$ increases on $[0,\pi/2]$, and $s$ vanishes outside $[\tau,T]$. On $[0,\tau]$, $z\le r^2-1<1/4$ and $r\cos(t/2)\ge1$. Hence

$$
w'\ge(2-5z+4z^2)(1-z)^{-3/2}\ge (3/4)^{-3/2}>3/2>\lambda.
$$

The middle function decreases on $[0,1/4]$ by differentiation. For the last bound, use $r-1\le r\tau^2/8$, $r<1.12$, $\tau<0.93$ and $b>1.57$.

For $\pi/2\le t<T$, $w(t)-w(\pi-t)$ increases. Indeed,

$$
w(t)=2r^2\sin t\,\frac{1-y/2}{\sqrt{1-y}},\qquad y=(1-r^{-2})/\cos^2(t/2).
$$

The series of the fraction has constant 1, zero linear term and positive coefficients thereafter, by the binomial series. The constant cancels upon subtraction. Each remaining term is proportional with positive factor to
$\sin(t/2)\cos^{1-2j}(t/2)-\cos(t/2)\sin^{1-2j}(t/2)$, increasing for $j\ge2$.

Consequently $w-p-s$ increases from zero up to $\tau$, stays constant to $\pi/2$ and is nondecreasing thereafter, with an upward jump at $b$. Its mean is $\pi/2$ because $p$ and $w$ have the same integral against $t-\pi/2$, namely $-2\pi(r-1)$. Use type 2 with $m=4$, since $2\pi\le3T$.

## The remaining radii

For $r\ge\sqrt5/2$, $w$ is strictly increasing since the derivative polynomial is $4(z-3/4)^2+r^2-5/4$. Put

$$
g(u)=Tw(Tu)/(4r),\quad B=\pi/\alpha,\quad k=\lceil4r\rceil-1,\quad J=B/(4r).
$$

The probability density $g$ on $[0,1]$ has mean $B/(k+1)\le J<B/k$. Cut it horizontally at $g(x)$. Let $h(x)$ and $\ell(x)$ denote the normalized means above and below the cut, respectively. Both are continuous and nondecreasing, since successive horizontal layers are uniform on intervals $[v,1]$ of increasing mean. Take $h(0)=J$.

The finite check below gives $B<k$ and $c\in(L,1)$ for $L=\max(0,B-k+1)$ with

$$
h(L)<B/k<h(c),\qquad \ell(c)<B/(k+1).
$$

Choose $x\in(L,c)$ with $h(x)=B/k$. Mix a fraction of the upper layer into the lower until the latter has mean $B/(k+1)$, using all of it if $J=B/(k+1)$. Both pieces are nondecreasing. Returning to angles, use type 2 with $m=k+1$ on the mixture and $m=k$ on any remaining upper layer. The support conditions follow from $B<k$ and $B\le k-1+x$, respectively.

### Reproducible interval check

Set $d=\operatorname{sinc}\alpha$, $Z=x\operatorname{sinc}(\alpha x)/d$, $Y=\sqrt{1-Z^2}$ and $P=\cos(\alpha x)Y$. Here $\operatorname{sinc}(u)=\sin(u)/u$ with value 1 at zero. Then $P$ is the tail mass and $g(x)=Z(1+\sin^2\alpha(1-2Z^2))/(dY)$. The upper layer has mass $A$ and moment $H$ given by

$$
A=P-(1-x)g(x),\qquad
H=xP+\tfrac d2(\arccos Z-ZY)-\tfrac{1-x^2}2g(x).
$$

Indeed, integrating the tail uses $v=\sin(\alpha u)/\sin\alpha$ and yields $d\int_Z^1\sqrt{1-v^2}\,dv$. Thus $h=H/A$, $\ell=(J-H)/(1-A)$ and $J=\pi d/4$.

| $k$ | Closed interval for $\alpha$ | $c$ |
|---|---|---|
| 4 | $[0.9272,1.0400]$ | 0.47 |
| 4 | $[1.0400,1.1072]$ | 0.27 |
| 5 | $[0.7297,0.8440]$ | 0.47 |
| 5 | $[0.8440,0.9273]$ | 0.21 |
| 6 | $[0.6082,0.7298]$ | 0.47 |
| $\ge7$ | $[0,0.6100]$ | 0.50 |

The scripts verify coverage by bounding the sine at transition points. At $L=0$ use $h(0)=J<B/k$. For $k=7,8$ respectively, $\alpha\ge\pi/6$ and $\alpha\ge\arcsin(4/9)>\pi/7$. For $k\ge9$, $B<(k+1)\pi/4\le k-1$. The last row thus always has $L=0$ and uses $B/k<2\pi/7$ and $B/(k+1)\ge7J/8$.

Run `python3 check.py` with assertions enabled. It verifies the strict comparisons over 321 closed intervals by outward rounding at scale $10^{-22}$, using integer square roots, degree 24 cosine and sinc series on $[0,6/5]$ and 40 arcsine terms on $[0,1/2]$ after a half-angle substitution. The error bounds are $(6/5)^{26}/26!$ and $2^{-81}/(1-1/4)$, both below one unit. The independent command `python3 audit.py` uses Machin's formula, direct endpoint series and a fixed covering of 45,076 closed intervals.

## Strictness

Cancel coincident pairs. If $N\ge3$ centers remain, then $a(t)=Nt$ for all sufficiently small positive $t$. Choose $\delta$ in this range and subtract $\varepsilon t(\delta-t)\mathbf1_{[0,\delta]}$ from $w$. The removed part integrates $D$ to a strictly positive value.

For the first range take $\delta<\tau$. Keep $s$ fixed and reduce $p$ proportionally so that its integral against $t-\pi/2$ matches the modified weight. This is possible for sufficiently small positive $\varepsilon$, and the remainder is still nondecreasing by the strict derivative bound on $[0,\tau]$.

For the second range take $\delta<TJ$ small enough that $w'$ is bounded below by a positive constant on $[0,\delta]$. The modified weight remains strictly increasing. Its normalized mean after rescaling increases slightly while staying below $B/k$. Keep $B,k,L,c$ fixed. The strict comparisons for the layer means persist by continuity in $\varepsilon$ at these fixed cuts, using the overall mean at cut zero. The same decompositions prove nonnegativity for the modified weight, hence strictness for the original.

## The smaller radii

For completeness, if $0<r\le1$ the tail mass for $0\le t\le2\pi$ is $(r\cos(t/2)+\sqrt{1-r^2\sin^2(t/2)})^2$ by solving along a ray. The atom at $2\pi$ contributes nothing to the excess. Adding the tails at $t,2\pi-t$ gives $2+2r^2\cos t$. Differentiate and use $D(2\pi-t)=-D(t)$ to obtain

$$
2(\mathrm{OA}-\pi)=r^2\int_0^\pi(a(t)+a(\pi-t)-\pi)\sin t\,dt\ge0.
$$

With at least three remaining centers choose a diameter avoiding all of them and separating two. The semicircle with a positive even count can be split between its first two centers into two arcs of odd count. This persists for an open set of starting angles and split lengths, giving strict inequality. At $r=0$ all disks coincide. This completes the proof.
