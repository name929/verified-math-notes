# Six exclusions for adjacent prime signatures

In [Erich Friedman's February 2018 problem](https://erich-friedman.github.io/mathmagic/0218.html) a signature lists the exponents in a prime factorization, in descending order. For example, $72=2^3 3^2$ has signature 32. An arrow gives the signatures of $n$ and $n+1$, in that order. Within a number, different prime symbols below refer to distinct primes.

**No positive integer realizes any of the following pairs.**

| Pair | $n$ | $n+1$ |
|---|---|---|
|221 → 42|$p^2 q^2 r$|$u^4 v^2$|
|33 → 32|$(pq)^3$|$r^3 s^2$|
|33 → 31|$(pq)^3$|$r^3 s$|
|33 → 51|$(pq)^3$|$r^5 s$|
|2 → 51|$p^2$|$r^5 s$|
|4 → 51|$p^4$|$r^5 s$|

## 221 → 42

Set $y=u^2v$, so $n=(y-1)(y+1)$. If $y$ is odd, $8\mid n$, which is impossible. Thus the two factors are coprime. Only one prime of $n$ has odd exponent, so one factor is a square. If $y+1$ is a square, then $8\mid y$ since an odd square is 1 modulo 8. This is impossible as well. Hence $y-1=z^2$ and $y\equiv 2\pmod 8$, forcing $v=2$ and $u$ odd.

Now $z^2=2u^2-1$, giving

$$
y+1=(2u-z)(2u+z),\qquad (2u\pm z)^2-1=2(z\pm u)^2.
$$

Both factors are odd, greater than one since $z<3u/2$ and $u\ge3$, and coprime since $\gcd(u,z)=1$. If either is $w^2$, then

$$
(w^2-1)\frac{w^2+1}{2}=(z\pm u)^2.
$$

The two factors on the left are coprime, as the second is odd and their common divisors divide 2. This would make $w^2-1$ a square for $w>1$. Thus neither factor of $y+1$ is a square. Each contributes a different prime to an odd exponent in $n$, a contradiction.

## The three pairs starting with 33

Put $x=pq$, $A=x+1$ and $B=x^2-x+1=A^2-3A+3$. Then $n+1=AB$ and $\gcd(A,B)=\gcd(A,3)$.

If $3\mid A$, then $3$ divides $B$ exactly once and $B>3$. Since only two primes divide $AB$, the second must occur in $B$ alone. Thus $A$ is a power of 3. The three proposed signatures force the total exponent of 3 to be 2, 3 or 5, leaving $A=3,9,81$ respectively. None gives a product of two different primes for $x$.

Otherwise $A,B$ are coprime, both greater than one. Each must account for one prime power.

* **33 → 32.** The square cannot be $B$ since $(x-1)^2<B<x^2$. If $A=s^2$ then $s=2$ gives $x=3$ and odd $s$ gives $8\mid x$. Both contradict $x=pq$.
* **33 → 31 or 51.** Let $e=3$ or $5$. If $A=r^e$, factor $x=(r-1)(1+r+\cdots+r^{e-1})$. For $r=2$ we get 7 or 31. For odd $r$ both factors must be prime, so $r-1=2$. With $r=3$ we get either $x=26$, for which $B=651$ is composite, or $x=242=2\cdot 11^2$. If instead $B=r^e$, use the Nagell–Ljunggren result that $z^2+z+1=y^e$ with $z,y>0$ and $e\ge2$ has only $(z,y,e)=(18,7,3)$, as recorded in [Lemma 2(1), p. 431](https://doi.org/10.3836/tjm/1255958185). Taking $z=x-1$ gives $x=19$, impossible.

## 2 → 51 and 4 → 51

Let $x=p$ or $p^2$. The prime 2 yields 5 or 17 for $n+1$. For odd $p$ we have $x^2+1\equiv2\pmod8$, so the required equality is $x^2+1=2r^5$. This is an immediate application of [Störmer's 1899 theorem, p. 168](https://www.numdam.org/article/BSMF_1899__27__160_1.pdf#page=10) on odd exponents.

Here is a short direct proof for exponent five. In the Gaussian integers $\alpha=(x+i)/(1+i)$ has odd norm $r^5$. A common divisor with its conjugate divides $2i$, so the two are coprime. By unique factorization and the fact that each Gaussian unit is its own fifth power, $x+i=(1+i)(a+bi)^5$. The imaginary part yields

$$
1=(a+b)((a+b)^4-20a^2 b^2).
$$

Thus $a+b=\pm1$ and $1-20a^2b^2=\pm1$, forcing $ab=0$ and $r=a^2+b^2=1$.

## A more general restriction on cubes

For every positive integer $x$, if $x^3+1$ has exactly two distinct prime divisors, at least one has exponent one.

Check $x=1,2$ directly. Suppose $x\ge3$ and both exponents are at least two. Use $A,B$ above. In the coprime case $B$ is a perfect prime power, so the same theorem forces $x=19$, but $A=20$ is not a prime power. If $3\mid A$, the argument above again gives $A=3^j=M$ with $j\ge2$. The factor $B/3$ must be a power $t^\ell$ with $t>1$ and $\ell$ a prime dividing its exponent. Then

$$
t^\ell=M^2/3-M+1\equiv1\pmod M,\qquad 1<t<M.
$$

For $\ell=2$ the coprimality of the odd prime 3 with 2 implies $t\equiv\pm1\bmod M$, whereas $t^2<(M-1)^2$. For $\ell\ge5$ the order of $t$ modulo $M$ divides both $\ell$ and $2\cdot3^{j-1}$, forcing $t\equiv1\bmod M$. For $\ell=3$, we have $t\equiv1\bmod3$, so $t^2+t+1$ is divisible by 3 exactly once. Hence $3^{j-1}\mid t-1$ and $t^3>3^{3j-3}\ge M^2/3$. Each case contradicts the displayed conditions.

No conclusion is asserted here about numbers with three or more distinct prime divisors or about other open entries in the table.
