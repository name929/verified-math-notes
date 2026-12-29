# Two optimal recurrences for the row sums of A142243

The row sums of [OEIS A142243](https://oeis.org/A142243) coincide with [A243585](https://oeis.org/A243585) after reversing the summation index.

$$
s_n=\sum_{k=0}^n\binom{2n}{n-k}\binom{2k}{k},\qquad (s_n)_{n\ge0}=(1,4,20,106,580,3244,\ldots).
$$

Consider a nonzero relation $\sum_{j=0}^r P_j(n)s_{n-j}=0$ valid for all sufficiently large integers $n$, with complex polynomial coefficients and $P_0P_r\ne0$. Call $r$ its span and $d=\max_j \deg P_j$ its degree.

* At least three different indices are needed, even if gaps are allowed.
* Minimum span is 2. At span 2 the minimum degree is 3.
* Minimum degree is 2. At degree 2 the minimum span is 3.
* The four polynomials printed in the 2013 row-sum conjecture work under exactly one uniform shift of the sequence indices, namely $+1$.

These are statements about this particular sequence. [A December 2026 problem note](https://github.com/oneski/left-to-solve-dossiers/blob/8c022bca41f69da5937c6c706f566da53e48851f/dossiers/oeis-a243585.md#L26) suggested investigating minimality.

## 1. Generating function

Write $x=t/(1+t)^2$ with $t(0)=0$ and define $F(x)=\sum_{n\ge0}s_nx^n$. Then

$$
F(x)=\frac{1+t}{(1-t)\sqrt{1-4t}},\qquad
D=x\frac{d}{dx}=\frac{t(1+t)}{1-t}\frac{d}{dt}.
$$

Indeed $dx/x=(1-t)dt/(t(1+t))$. Applying this substitution in Cauchy's coefficient formula for the proposed expression gives the coefficient of $t^n$ in $(1+t)^{2n}/\sqrt{1-4t}$, which is the displayed sum. For earlier formulas see [Cheon, Kim and Shapiro, p. 6](https://arxiv.org/pdf/1410.1249#page=6) and the OEIS references.

Put $U_k=D^kF/F$. Direct differentiation gives

$$
U_0=1,\qquad U_1=\frac{2t(t^2+4t-2)}{(t-1)^2(4t-1)},\qquad
U_{k+1}=D U_k+U_1U_k .
$$

In particular all $U_k$ are rational in $t$. The function $F$ is not, since its square has a simple pole at $t=1/4$.

## 2. Lower bounds

Set $\sum_k L_k(x)Z^k=\sum_j x^jP_j(Z+j)$. Summing the recurrence yields $\sum_k L_kD^kF=W(x)$, with a polynomial $W$ accounting for finitely many exceptions. For the rational function $G(t)=\sum L_k U_k$ this gives $F G=W$. Irrationality forces $W=G=0$. In particular degree zero is impossible, as $L_0$ would vanish identically.

Near $t=1$ the leading exponent of $F$ is $-1$, and applying $D$ lowers it by two. Near $t=1/4$ the exponent is $-1/2$, and applying $D$ lowers it by one. The leading terms cannot cancel under differentiation since these exponents stay negative. Thus $U_k$ has respective pole orders $2k,k$ for $k>0$. The highest-order term of $G$ forces $L_d$ to vanish at both corresponding values of $x$, namely $1/4$ and $4/25$. A nonzero polynomial with at most two monomials cannot vanish at two distinct positive arguments. Consequently any recurrence uses at least three indices.

Degree one would imply $U_1=-L_0/L_1$, a rational function of $x$. Substitution $t\mapsto1/t$ fixes $x$ but changes $U_1$, whose values at zero and infinity are 0 and $1/2$. This excludes degree one for **every** finite span.

## 3. Sharpness and uniqueness

Use

$$
\begin{aligned}
A&=4-81x+510x^2-1000x^3,\\
B&=-2+19x+250x^2-1500x^3,\\
C&=-8x+40x^2-500x^3.
\end{aligned}
$$

Substitution of $U_2=DU_1+U_1^2$ gives $AU_2+BU_1+C=0$ by clearing denominators. Thus extracting coefficients of $(AD^2+BD+C)F$ gives a degree-two recurrence of span three. Any other degree-two differential identity eliminates against it to give an identity of degree at most one, which must vanish coefficientwise by Section 2. Hence the new triple is a rational-function multiple of $(A,B,C)$. Since their gcd is 1, that multiplier is a polynomial in $x$. The span is the highest $x$-degree of the triple, at least three.

For clarity, the three-term relation in A243585 has left side

$$
\begin{aligned}
R_n={}&2n(2n-1)(3n-5)s_n\\
&+(-123n^3+328n^2-249n+60)s_{n-1}\\
&+50(n-1)(2n-3)(3n-2)s_{n-2}.
\end{aligned}
$$

Let $H_n$ denote the coefficient of $x^n$ in $(AD^2+BD+C)F$. Expanding gives $(3n-5)H_n=R_n-10R_{n-1}$ for $n\ge3$. Since $R_2=0$ and $H_n=0$, this also proves $R_n=0$ for $n\ge2$. Any other span-two relation eliminates against $R_n$ to give at most two terms. Section 2 rules that out unless every coefficient vanishes. The three coefficients of $R_n$ are coprime, so all such relations are polynomial multiples of this one, establishing the degree-three lower bound at span two.

## 4. The indexing correction and earlier work

Let

$$
(c_0,c_1,c_2,c_3)(n)=\big(2(n+1)(2n+1),-81n^2+19n-8,10(51n^2-77n+30),-500(n-1)(2n-3)\big).
$$

The printed expression $\sum_j c_j(3)s_{3-j}$ equals $-344$. The corrected identity is $\sum_j c_j(n)s_{n+1-j}=H_{n+1}=0$ for $n\ge2$. If a different uniform shift $h$ worked eventually, aligning both relations at $s_m$ and subtracting would give coefficients $c_j(m-h)-c_j(m-1)$ of degree at most one. The coefficient of $m$ in the leading one is $8(1-h)\ne0$. This contradicts Section 2.

The correction and both recurrences have precedents. See the [numerical indexing observation](https://github.com/lefttosolve2/open-math-agents/pull/43866#issuecomment-7246145331), [corrected four-term proof](https://github.com/lefttosolve2/open-math-agents/issues/129620#issuecomment-7282483766), and [three-term proof](https://github.com/lefttosolve2/open-math-agents/pull/24275). The arguments here stand independently of those code submissions.

## Verification

Run `python3 check.py` with SymPy 1.14.0. It checks the rational identity, both polynomial gcds, the link between the recurrences, and the applicable rows through 200. The pole argument and minimality proof apply to infinitely many indices without numerical extrapolation.
