# Counting index sets between two moving barriers

[WangYao's MathOverflow question 104426](https://mathoverflow.net/questions/104426/an-pure-intriguing-counting-problem-of-index-sets), posted on 10 August 2012, asks for the number of index sets satisfying three strict inequalities for a common integer parameter. The question also asks for their proportion among all index sets of the same size.

Write $N=n^2+1$, $h=n+1$, and $B=\binom Nh$. Let $A_n$ be the number of $h$-subsets of $\{1,\ldots,N\}$ with increasing enumeration $C_1,\ldots,C_h$ for which there exists a single $j\in\{1,\ldots,n\}$ satisfying

$$
\begin{aligned}
j&<C_1<(j-1)n+1,\\
ij&<C_i<(j-1)n+i+(i-2)(n-j) &&(2\le i\le n),\\
nj+1&<C_h<(j-1)n+n+1+(n-1)(n-j).
\end{aligned}
$$

The inequalities define the enumeration problem. Whether a given set can occur as the positions of a unique monotone subsequence is a separate question.

For $n=1$ there is no admissible set, directly from the first inequality. The recurrence includes this case.

**Result.** The recurrence below gives $A_n$ exactly in $O(n^4)$ integer additions and subtractions. For $n\ge12$ and $r=\lceil n/2\rceil-1$,

$$
\boxed{\left|\frac{A_n}{B}-\left(\frac12-\frac{2n^2-1}{n(n^2+1)}\right)\right|
 \le 2n\binom{n+1}{r}\left(\frac{2n}{n^2+1}\right)^r.}
$$

In particular, the proportion tends to $1/2$. The displayed bound on the error in the rational approximation decays faster than any fixed geometric sequence, by $\binom{n+1}{r}\le 2^{n+1}$ and $r\ge n/2-1$.

## 1. Exact answer

Set $D_i=N+1-C_{h+1-i}$ and $k=h-j$. The inequalities become

$$
C_i>ij,\qquad D_i>ik\qquad(1\le i\le n).
$$

Indeed, the original upper bounds for $2\le i\le h$ are $N+1-(h+1-i)k$. The lower bound at $h$ follows from $C_h>C_n>nj$ by integrality. Likewise, $C_1<C_2<(j-1)n+2$ implies $C_1<(j-1)n+1$.

Let $F(j,k)$ count sets satisfying the two barriers even when $j+k$ differs from $h$. For a fixed set the largest allowed left and right parameters are

$$
L=\min_{1\le i\le n}\left\lfloor\frac{C_i-1}{i}\right\rfloor,
\qquad
R=\min_{1\le i\le n}\left\lfloor\frac{D_i-1}{i}\right\rfloor.
$$

Both lie between $0$ and $n-1$, since $C_n,D_n\le N-1$. The valid integers form the interval $h-R\le j\le L$. Counting a nonempty interval exactly once by its largest element gives

$$
\boxed{A_n=\sum_{j=1}^{n}\left[F(j,h-j)-F(j+1,h-j)\right].}
$$

To evaluate $F(j,k)$, let $P_i(x)$ count valid choices of the first $i$ elements with the last at most $x$, imposing just the barriers at these $i$ positions. Put $P_0(x)=1$ for $0\le x\le N$, and $P_i(0)=0$ for $i>0$. Use the bounds

$$
\ell_i=\begin{cases}ij+1&i\le n,\\1&i=h,\end{cases}
\qquad
u_i=\begin{cases}N&i=1,\\N-(h+1-i)k&i\ge 2.\end{cases}
$$

Separating choices that use $x$ from those that omit it gives

$$
P_i(x)=P_i(x-1)+\mathbf 1_{\ell_i\le x\le u_i}P_{i-1}(x-1),\qquad F(j,k)=P_h(N).
$$

This takes $O(hN)$ additions per pair and two rows of storage. The first values are

| $n$ | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| $A_n$ | 0 | 0 | 0 | 96 | 17,750 | 1,604,704 | 115,651,074 | 8,117,712,308 |

## 2. A counting identity for disjoint blocks

Take a uniformly random $h$-subset. Let $E_a(j)$ be the event that $C_i>ij$ for $1\le i\le a$, and $H_b(k)$ the event that $D_i>ik$ for $1\le i\le b$. Suppose $1\le a,b\le n$, $j,k$ are positive integers, $aj+bk\le N$ and $a+b\ge n$. Let $X$ count selections among the first $aj$ positions and $Y$ among the last $bk$.

Partition the first region into $a$ consecutive blocks of size $j$ from left to right. If block $i$ has count $x_i$, the event $E_a(j)$ means the partial sums of $1-x_i$ are all strictly positive. Conditional on $X$, this has probability $(1-X/a)_+$, where $z_+=\max(z,0)$.

Here is a proof of the cycle lemma used in this step. For integer increments at most $1$ with total $s\le0$, no cyclic shift has all partial sums positive. If $s>0$, extend the increments periodically to both directions and form the walk $W$ with $W_0=0$ and $W_{i+a}=W_i+s$. Every integer level is visited, since the walk tends to opposite infinities at its two ends and can rise by at most $1$. The shift starting after position $i$ has positive partial sums precisely when $i$ is the last visit to $W_i$. Indeed, positivity for one period implies positivity for all later times relative to $W_i$, and any later descent below $W_i$ forces a return to that level. The last visit to level $v+s$ is $a$ steps after the last visit to $v$, so exactly $s$ of the $a$ indexed cyclic shifts work. Apply this with $s=a-X$ and use invariance under cyclic shifts conditional on $X$. For background see [Dershowitz and Zaks, *The Cycle Lemma and Some Applications* (1990)](https://www.cs.tau.ac.il/~nachumd/papers/CL.pdf).

Given $X,Y$, the two subsets in the disjoint regions are independent and uniform. Applying the same argument from the right yields

$$
\Pr(E_a(j)\cap H_b(k))=\mathbb E[(1-X/a)_+(1-Y/b)_+].
$$

Replacing both positive parts by their arguments gives

$$
Q(j,k)=1-\frac{h(j+k)}N+\frac{h(h-1)jk}{N(N-1)}
$$

by counting ordered pairs of selected positions, one in each region. Since $X+Y\le h\le a+b+1$, one cannot have both $X>a$ and $Y>b$. The two correction terms therefore give

$$
\Pr(E_a(j)\cap H_b(k))=Q(j,k)+U_a(j,k)+U_b(k,j),
$$

where

$$
U_a(j,k)=
\mathbb E\left[(X/a-1)_+\left(1-\frac{k(h-X)}{N-aj}\right)\right].
$$

Indeed, conditional on $X$, the expected value of $Y/b$ is $k(h-X)/(N-aj)$. The key point is that $U_a(j,k)$ is independent of $b$. In particular,

$$
U_n(j,k)=T(j):=\frac{\binom{nj}{h}}{nB},
$$

since $X>n$ then forces $X=h$.

## 3. Intersecting blocks and an exceptional event

We may assume $n\ge12$. In the exact sum, $F(j,k)$ vanishes when $j$ or $k$ is at least $n$. Thus the first sum uses $j+k=n+1$ with $2\le j,k\le n-1$, and the second uses $j+k=n+2$ with $3\le j,k\le n-1$.

Fix such a pair and, by reversal, label the larger parameter $j$ and the smaller $k$. Write $j+k=n+d$, $d\in\{1,2\}$. Choose

$$
a=\left\lfloor\frac{N-nk}{j}\right\rfloor,\qquad b=\left\lfloor\frac{N-nj}{k}\right\rfloor .
$$

These are at most $n$, with $a\ge n-4$ and $b\ge\lfloor n/3\rfloor$, since $a=\lfloor n-(nd-1)/j\rfloor$, $j\ge(n+1)/2$ and $k\ge d+1$. Therefore $a+b\ge n$. All three pairs of block counts $(n,b)$, $(a,n)$ and $(a,b)$ satisfy the disjointness conditions of Section 2.

For brevity write $E_i=E_i(j)$ and $H_i=H_i(k)$. The event of failing both barriers after passing the truncated tests is

$$
Z=(E_a\setminus E_n)\cap(H_b\setminus H_n).
$$

Expanding its indicator gives

$$
\Pr(E_n\cap H_n)=
\Pr(E_n\cap H_b)+\Pr(E_a\cap H_n)-\Pr(E_a\cap H_b)+\Pr(Z).
$$

The two truncated corrections cancel. Consequently,

$$
\frac{F(j,k)}B=Q(j,k)+T(j)+T(k)+\Pr(Z).
$$

On $Z$ there are indices $p>a$ and $q>b$ up to $n$ such that the first $pj$ positions contain at least $p$ selections and the last $qk$ contain at least $q$. Since $p+q\ge a+b+2>h$, the intervals share at least $p+q-h$ selected points. In particular,

$$
pj+qk-N\ge p+q-h,\qquad
(j-1)p+(k-1)q\ge n(n-1).
$$

Using $j\ge k$ and $p\le n$ now gives

$$
(k-1)(p+q)+(j-k)n\ge n(n-1),\qquad
p+q\ge n+\frac{n(k-d)}{k-1}\ge\frac{3n}{2}.
$$

Thus at least $r=\lceil n/2\rceil-1$ selections lie in the fixed overlap of the first $nj$ and last $nk$ positions. Its size is $nd-1<2n$. Give the $h$ selected positions a uniformly random order. For each particular choice of $r$ indices the chance all lie in this overlap is at most $(2n/N)^r$, by sampling without replacement. The union bound gives

$$
0\le\Pr(Z)\le\binom hr(2n/N)^r.
$$

A useful exact check occurs when $d=1$. The inequality forces $p=q=n$, so all $n-1$ positions in the overlap must be selected, together with one point to its left and one to its right. The left point can be any integer from $j+1$ to $nj-n+1$, with the analogous range for the right distance using $k$. Indeed, for $2\le i<n$ the left position $C_i=nj-n+i$ exceeds $ij$ by $(n-i)(j-1)$, and likewise on the right. Hence $B\Pr(Z)=(n-1)^2(j-1)(k-1)$ in this case.

## 4. Summation

Summing over the two ranges in Section 3, the $T$ terms cancel except for $2T(2)$, which is at most $(2/n)(2n/N)^h$. There are $2n-5$ exceptional probabilities. Their total absolute contribution, including $2T(2)$, is bounded by the right-hand side of the stated result.

For the main term, use $\sum_{j=1}^{m-1}j(m-j)=(m^3-m)/6$. One may add the endpoints $j=1,n$ to the first sum and $j=2,n$ to the second, since $Q(1,n)=Q(2,n)$ and $Q$ is symmetric. The difference is

$$
\sum_{j=1}^{n}Q(j,n+1-j)-\sum_{j=2}^{n}Q(j,n+2-j)
=\frac12-\frac{2n^2-1}{n(n^2+1)}.
$$

This proves the approximation with the claimed bound.

## Reproduction

Run [count.py](count.py) with Python 3.9 or later. With no arguments it compares against the literal inequalities by enumerating every subset for $n\le5$, checks the exact exceptional count for $d=1$ and tests the error bound for the larger sample values recorded in [checks.txt](checks.txt). Passing one or more positive integers prints the exact counts and reduced fractions.

The original question has comments pointing to related enumeration methods. No answer was visible there when checked. Searches using the title, post number, author, monotone subsequence constraints and initial counts did not uncover a prior public solution. This cannot establish priority.

