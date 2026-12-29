# A minimax problem for neighbouring ratios

[The question from December 2020](https://mathoverflow.net/questions/378400/minimization-of-a-palindromic-like-sequence-and-asymptotics) has two readings. Take $n\ge3$, $x_i\in[0,1]$, with every denominator positive. The interior ratios are $(x_{i-1}+x_{i+1})/x_i$ and the last one is $x_{n-1}/x_n$.

| First ratio | Minimum of the largest ratio |
|---|---|
|$x_1/x_2$ as printed|$2\cos(\pi/n)$|
|$x_2/x_1$ for reversal symmetry|$2\cos(\pi/(n+1))$|

This is a path-graph application of the classical [Collatz–Wielandt formula](https://www.stat.uchicago.edu/~lekheng/courses/309/books/Meyer.pdf#page=676) and the [path spectrum](https://aeb.win.tue.nl/2WF02/spectra.pdf#page=19). A direct proof follows.

Take $m$ positive entries $y_i$ with $y_0=y_{m+1}=0$. Write $\theta=\pi/(m+1)$ and $v_i=\sin(i\theta)$. Weight the $m$ ratios by $v_i y_i>0$. Their average is

$$
\frac{\sum_{i=1}^m v_i(y_{i-1}+y_{i+1})}{\sum_{i=1}^m v_i y_i}
=\frac{\sum_{i=1}^m (v_{i-1}+v_{i+1}) y_i}{\sum_{i=1}^m v_i y_i}
=2\cos\theta .
$$

The maximum is at least this average. Taking $y_i=c v_i$ with $0<c\le1$ attains it. Conversely, equality forces all ratios to coincide, determining the sequence up to a common scale by the second-order recurrence and $y_0=0$.

In the printed version lower $x_1$ to zero and use the argument on $x_2,\ldots,x_n$. A positive $x_1$ strictly increases the weighted average for those $n-1$ entries, so if all entries have to be positive, the displayed value is only an infimum, approached as $x_1$ decreases to zero. In the symmetric version use all $n$ entries.

In either reading the optimal value $M_n$ obeys $n^2(2-M_n)\to\pi^2$ by $2-2\cos t=4\sin^2(t/2)$.
