# Where can the unique long monotone subsequence occur?

[WangYao's MathOverflow question 91959](https://mathoverflow.net/questions/91959/counting-selections-of-entries-such-having-an-extremal-permutation-of-length-n) of 22 March 2012 asks how many sets of $n+1$ positions in a permutation of length $n^2+1$ can support its **only** monotone subsequence of length $n+1$. A subsequence may skip positions. Both increasing and decreasing subsequences count.

Here is a criterion, a construction and a polynomial-time recurrence. The first eight answers are

| $n$ | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Position sets | 1 | 4 | 49 | 1,511 | 68,776 | 3,511,745 | 197,112,656 | 12,269,099,849 |

The proportion of all position sets that work tends to $1/2$. Section 4 gives a rational approximation with a proved error bound.

## 1. Characterization

Complementing every value of a permutation exchanges increasing and decreasing subsequences while preserving their positions. Thus for the original problem it suffices to study a unique increasing subsequence of length $n+1$ with no decreasing subsequence of that length. No factor of two is needed.

More generally, fix positive integers $m,n$. Write $N=mn+1$, $h=m+1$, and let $E=\{e_1<\cdots<e_h\}\subseteq\{1,\ldots,N\}$. Set $d_i=N+1-e_{h+1-i}$.

**Theorem.** Some permutation of length $N$ has exactly one increasing subsequence of length $h$, at $E$, and no decreasing subsequence of length $n+1$, if and only if there is an integer $1\le c\le n$ satisfying

$$
\boxed{e_i\ge ic,\qquad d_i\ge i(n+1-c) \qquad (1\le i\le m).}
$$

The original question takes $m=n$. Equality in the bounds matters. For $m=n=3$, the positions $(1,2,3,8)$ work with $c=1$, as witnessed by $(7,8,9,2,1,4,3,10,6,5)$. Replacing 8 by 9 violates the right bound at $i=1$ for the only possible rank $c=1$.

### Necessity

Call the entries at the specified positions $x_1,\ldots,x_h$. For any entry $y$, let $p(y)$ and $q(y)$ be the greatest lengths of increasing subsequences ending and starting at $y$, respectively.

A longer increasing subsequence would give multiple subsequences of length $h$. Thus $p(x_i)=i$ and $q(x_i)=h+1-i$. Also, only $x_h$ has $p=h$, and only $x_1$ has $q=h$. Entries of any fixed $p$ form a decreasing subsequence in position order, since an ascent would increase $p$. The same holds for any fixed $q$. Each class therefore contains at most $n$ entries. Since $N=mn+1$, each of the classes $p=1,\ldots,m$ has exactly $n$ entries, and likewise for $q$.

For an entry $y$ outside $E$, concatenation at $y$ gives $p(y)+q(y)-1\le m$ by uniqueness. On the other hand, summing over the $m(n-1)$ outside entries gives

$$
\sum_{y\text{ outside }E}(p(y)+q(y))=2(n-1)\sum_{i=1}^m i=m(n-1)h.
$$

Consequently every outside entry satisfies $p(y)+q(y)=h$.

Fix $1\le i\le m$. The class $p=i$ and the class $q=h-i$ share precisely the same $n-1$ outside entries. Their remaining entries are $x_i$ and $x_{i+1}$ respectively. No shared entry can lie between these two in position order, since the two decreasing classes would then force $x_i>y>x_{i+1}$. Thus the two distinguished entries have the same rank in their respective classes, with ranks read in position order.

To connect consecutive pairs, observe that any entry belonging to a decreasing subsequence of length $n$ has a fixed rank in **every** such subsequence containing it. If two ranks were $s<t$, using the prefix through rank $t$ from one subsequence and the suffix after rank $s$ from the other would give a decreasing subsequence of length $t+n-s>n$. This proves the existence of a common rank $c$ along the entire distinguished subsequence.

For $1\le i\le m$, the disjoint classes $p=1,\ldots,i$ each contribute at least $c$ entries up through position $e_i$. Similarly, $q=1,\ldots,i$ each contribute at least $n+1-c$ entries from position $e_{h+1-i}$ through the end. These are the stated bounds.

## 2. A witness for every admissible set

Reserve the positions $E$ for the middle $h$ values in increasing order. Use the other positions from left to right as follows.

1. Place the largest $m(c-1)$ values in $m$ blocks of size $c-1$.
2. Then place the smallest $m(n-c)$ values in $m$ blocks of size $n-c$.

In each family, use consecutive ranges in increasing order of their values, writing each range in decreasing order. Empty blocks are allowed. Blocks occupy successive **unreserved** slots, so the reserved entries can interrupt them.

By $e_i-i\ge i(c-1)$, the first $i$ high blocks finish before $x_i$. The right-hand bound at $m+1-i$ likewise puts low blocks $i,\ldots,m$ after $x_{i+1}$.

A decreasing subsequence uses at most one high block, one middle entry and one low block, giving length at most $(c-1)+1+(n-c)=n$.

An increasing subsequence cannot contain both high and low entries because all high positions come first among the unreserved positions. If its first high entry belongs to block $i$, it has at most $i-1$ preceding middle entries and at most $m-i+1$ high entries. If its last low entry belongs to block $i$, it has at most $i$ low entries and at most $m-i$ following middle entries. Either way the total is at most $m$. The middle entries alone give the unique increasing subsequence of length $h$. This proves sufficiency, including $m=1$ or $n=1$.

## 3. Counting each position set once

Write $F(a,b)$ for the number of sets with $e_i\ge ia$ and $d_i\ge ib$ for $1\le i\le m$, allowing the two parameters to vary independently. For a fixed set let

$$
L=\min_{1\le i\le m}\left\lfloor e_i/i\right\rfloor,\qquad
R=\min_{1\le i\le m}\left\lfloor d_i/i\right\rfloor .
$$

Both are in $[1,n]$ since $e_m,d_m\le mn$. The admissible ranks form the integer interval $[n+1-R,L]$, possibly empty. It can have several elements. For instance, when $m=n=4$, the positions $(3,6,9,12,15)$ admit both 2 and 3. Count only the largest admissible rank. The answer is

$$
\boxed{A_{m,n}=\sum_{c=1}^n\big[F(c,n+1-c)-F(c+1,n+1-c)\big].}
$$

For each pair of parameters define

$$
\ell_i=\begin{cases}ia&i\le m,\\1&i=h,\end{cases}
\qquad
u_i=\begin{cases}N&i=1,\\N+1-(h+1-i)b&i\ge2.\end{cases}
$$

Let $P_i(t)$ count length-$i$ strictly increasing prefixes with entries in $[1,t]$ satisfying $\ell_j\le e_j\le u_j$ for $1\le j\le i$. Set $P_0(t)=1$ for $0\le t\le N$, $P_i(0)=0$ for $i>0$. Separating prefixes according to whether they use $t$ gives

$$
P_i(t)=P_i(t-1)+\mathbf1_{\ell_i\le t\le u_i}P_{i-1}(t-1),\qquad F(a,b)=P_h(N).
$$

The $2n$ tables require $O(nhN)=O(m^2n^2)$ integer additions and subtractions, and two rows of $O(N)$ integers suffice. This completes the exact count.

## 4. The square case and its limiting density

This section refines the answer. Suppose $m=n\ge12$, $N=n^2+1$, $h=n+1$, $M=N+2$, $B=\binom Nh$, $B'=\binom Mh$, and $r=\lfloor n/2\rfloor$. Define

$$
D_n=\frac{n^6-4n^5+10n^4-14n^3+5n^2-10n+4}
 {2(n^2+1)(n^2-n+1)(n^2-n+2)}.
$$

Then

$$
\left|\frac{A_{n,n}}{B}-D_n\right|
\le\frac{B'}{B}\left[(n-3)\binom hr\left(\frac{2n}{M}\right)^r
 +\frac2n\left(\frac{2n}{M}\right)^h\right].
$$

The bound decays faster than every fixed geometric sequence, since $\binom hr\le2^h$ and $B'/B$ tends to 1. In particular the density is $1/2-1/n+O(1/n^2)$.

### Shifting the boundaries

The same author's [later question 104426](https://mathoverflow.net/questions/104426/an-pure-intriguing-counting-problem-of-index-sets) asks for a related count using strict inequalities. The example $(1,2,3,8)$ already shows the two problems differ. We apply the [disjoint-block method](../index-sets/README.md) in a universe enlarged by **two** positions, accounting for both endpoints below.

Let $C$ be a uniform $h$-subset of $[M]$, with increasing elements $C_i$ and right distances $D_i'=M+1-C_{h+1-i}$. Denote the events $C_i>ij$ for $1\le i\le a$ and $D_i'>ik$ for $1\le i\le b$ by $E_a$ and $H_b$, respectively, with $j,k$ positive. Then

$$
F(j,k)=B'\Pr(E_n\cap H_n).
$$

Indeed, shifting $e_i$ to $C_i=e_i+1$ adds one to both distances. Conversely the two strict tests at $i=1$ exclude both endpoints, so the shift is bijective.

In the sum in Section 3, the positive pairs have $j+k=n+1$, and the negative pairs have $j+k=n+2$. A parameter larger than $n$ gives zero. By reversal $F(j,k)=F(k,j)$. For $j=n$, the condition $C_n>n^2$ leaves only three places for the last two selections. For $k=2$ the last two places are forbidden, so $F(n,2)=0$. For $k=1$ only the final place is forbidden, and the last two selections must be $n^2+1,n^2+2$. The remaining $n-1$ selections in $[n^2]$ satisfy the left tests with conditional probability $1/n$ by the block argument below for $n$ blocks. Thus

$$
F(n,1)=\binom{n^2}{n-1}/n.
$$

### Disjoint blocks and the error term

Take $aj+bk\le M$, $a+b\ge n$ and $1\le a,b\le n$. Let $X$ and $Y$ count selected positions in the first $aj$ and last $bk$ places. Split the first region into $a$ consecutive blocks of length $j$. If their counts are $x_i$, then $E_a$ asks for strictly positive partial sums of $1-x_i$. Conditional on $X$, the blocks are cyclically exchangeable. The probability is $(1-X/a)_+$ where $u_+=\max(u,0)$.

For completeness, if the total $s=a-X$ is nonpositive, no shift works. Otherwise repeat the increments periodically in both directions, writing $W_0=0$, $W_{i+a}=W_i+s$ for the partial sums. Every integer level is visited since the walk rises by at most one per step and tends to opposite infinities at the two ends. A shift starting after $i$ works precisely at the last visit to level $W_i$. Indeed, positivity for one period implies positivity forever, and any later descent below the level would force a return. Last visits for levels differing by $s$ differ by $a$, giving exactly $s$ good shifts per period.

The analogous statement holds at the right. The two regions are conditionally independent given $X,Y$, so

$$
\Pr(E_a\cap H_b)=\mathbb E[(1-X/a)_+(1-Y/b)_+]
=Q(j,k)+U_a(j,k)+U_b(k,j),
$$

where

$$
Q(j,k)=1-\frac{h(j+k)}M+\frac{h(h-1)jk}{M(M-1)},\quad
U_a(j,k)=\mathbb E\left[(X/a-1)_+\left(1-\frac{k(h-X)}{M-aj}\right)\right].
$$

The unclipped product gives $Q$ by counting singles and ordered pairs. Since $X+Y\le h\le a+b+1$, both factors cannot be negative. The left correction uses $\mathbb E[Y/b\mid X]=k(h-X)/(M-aj)$ and is independent of $b$. In particular, $U_n(j,k)=T(j)=\binom{nj}{h}/(nB')$ since $X>n$ forces $X=h$.

Now consider the remaining pairs, taking $j\ge k$ by symmetry, $j+k=n+d$ for $d=1,2$, and $d+1\le k\le j\le n-1$. Choose

$$
a=\left\lfloor\frac{M-nk}{j}\right\rfloor,\qquad
b=\left\lfloor\frac{M-nj}{k}\right\rfloor.
$$

Here $n-4\le a\le n$ and $\lfloor n/3\rfloor\le b\le n$ by $j\ge(n+1)/2$, $k\ge d+1$. Thus $a+b\ge n$. The block formula applies at $(n,b),(a,n),(a,b)$. Adding the first two probabilities and subtracting the third cancels the truncated corrections and yields

$$
F(j,k)/B'=Q(j,k)+T(j)+T(k)+\Pr(Z),\qquad
Z=(E_a\setminus E_n)\cap(H_b\setminus H_n).
$$

On $Z$ there are $a<p\le n$ and $b<q\le n$ such that the first $pj$ and the last $qk$ places contain at least $p$ and $q$ selections respectively. Since $p+q\ge a+b+2>h$, at least $p+q-h$ selections are in their overlap. Therefore

$$
(j-1)p+(k-1)q\ge M-h=n(n-1)+2,
\qquad p+q\ge n+\frac{n(k-d)+2}{k-1},
$$

using $(j-k)p\le (j-k)n$. When $d=1$ this is impossible. When $d=2$, $k\ge3$ gives $p+q>3n/2$, hence at least $r$ selections in the fixed overlap of the first $nj$ and last $nk$ places. This overlap has size $2n-3$. Randomly ordering the selected points and taking a union bound over the choices of $r$ of them gives $\Pr(Z)\le\binom hr(2n/M)^r$.

### Summation

The $T$ terms leave only $2T(2)\le(2/n)(2n/M)^h$. The $n-3$ pairs with $d=2$ contribute the other error term. The rational part is

$$
\frac{2\binom{n^2}{n-1}}{nB}
+\frac{B'}{B}\left(
\sum_{j=2}^{n-1}Q(j,n+1-j)
-\sum_{j=3}^{n-1}Q(j,n+2-j)\right)=D_n.
$$

Indeed the bracket equals $(n^4-4n^3+9n^2-14n-4)/(2M(M-1))$ by summing the linear and quadratic terms. Substitution gives the claimed bound.

## Verification and related work

Run `python3 positions.py` to reproduce [checks.txt](checks.txt). The [program](positions.py) has no external dependencies. It independently enumerates permutation prefixes for the tested sizes up to ten entries, pruning only after a forbidden subsequence or multiple qualifying subsequences have already appeared. It checks the resulting position sets against the theorem. It tests all admissible witnesses in the listed sizes through $N=17$ by examining subsequences directly. For $m=n=5$ it checks the recurrence against all $\binom{26}6$ position sets. Larger sample values test the error bound with exact fractions. To obtain an individual count, run `python3 positions.py 10 10` with the desired $m,n$.

The original author reports having a decision algorithm for a given set. A public [Lean statement](https://github.com/lefttosolve2/open-math-agents/blob/9c0cea8fd57e51a0964133d63b2771d4e657a45c/statements/mo-91959.lean) and [proof](https://github.com/lefttosolve2/open-math-agents/blob/9c0cea8fd57e51a0964133d63b2771d4e657a45c/proofs/mo-91959.lean) treat a particular implication for $n=2$ concerning the first two positions. Searches by the original question, related terminology and initial counts did not turn up an earlier solution to the general enumeration problem. No claim of priority is made.
