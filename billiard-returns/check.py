"""Exact circle billiard return counts, Python 3.10+ standard library.

python3 check.py                   # compare two algebraic approaches
python3 check.py 10 3/4            # n = 10, c squared = 3/4
"""
from fractions import Fraction as Q
from math import comb, gcd, lcm
import sys

# Coefficients are in increasing order. The zero polynomial is ().
X = (0, 1)
ONE = (1,)


def trim(p):
    p = list(p)
    while p and not p[-1]:
        p.pop()
    return tuple(p)


def plus(p, q):
    r = [0]*max(len(p), len(q))
    for f in (p, q):
        for i, a in enumerate(f):
            r[i] += a
    return trim(r)


def times(p, q):
    r = [0]*(len(p)+len(q)-1)
    for i, a in enumerate(p):
        if a:
            for j, b in enumerate(q):
                r[i+j] += a*b
    return trim(r)


def power(p, n):
    r = ONE
    for _ in range(n):
        r = times(r, p)
    return r


def primitive(p):
    # Clear denominators by a positive factor, preserving the Sturm signs.
    if not p:
        return ()
    scale = lcm(*(x.denominator for x in p))
    v = tuple(int(x * scale) for x in p)
    g = gcd(*v)
    return tuple(a//g for a in v)


def divide(p, q):
    assert q
    r = [0]*max(0, len(p)-len(q)+1)
    while len(p) >= len(q):
        i = len(p)-len(q)
        a = Q(p[-1], q[-1])
        r[i] = a
        p = plus(p, (0,)*i + tuple(-a*b for b in q))
    return trim(r), p


def remove(p, q):
    """Remove gcd(p,q) from p, up to a nonzero scalar."""
    a, b = primitive(p), primitive(q)
    while b:
        a, b = b, primitive(divide(a, b)[1])
    quotient, remainder = divide(p, a)
    assert not remainder
    return primitive(quotient)


def squarefree(p):
    assert p
    return remove(p, trim(i*p[i] for i in range(1, len(p))))


def evaluate(p, x):
    r = 0
    for a in reversed(p):
        r = r*x + a
    return r


def sign(x):
    return (x > 0)-(x < 0)


def at_radical(p, q, side):
    # Exact sign at side * sqrt(q).
    a, b = evaluate(p[::2], q), side*evaluate(p[1::2], q)
    if a*b >= 0:
        return sign(a) or sign(b)
    return sign(a)*sign(a*a-q*b*b)


def variations(row):
    s = [a for a in row if a]
    return sum(a != b for a, b in zip(s, s[1:]))


def nroots(p, left, right):
    # p squarefree and neither endpoint a root.
    if len(p) <= 1:
        return 0
    assert left(p) and right(p)
    seq = [p, primitive(tuple(i*p[i] for i in range(1, len(p))))]
    while len(seq[-1]) > 1:
        rem = primitive(divide(seq[-2], seq[-1])[1])
        assert rem
        seq.append(tuple(-a for a in rem))
    return variations(map(left, seq))-variations(map(right, seq))


def signed_pair(n, q):
    # Polynomials in t from the real and imaginary parts of exp(i*n*alpha).
    p, r = (), ()
    for j in range(n//2+1):
        term = times(((q-1)**j,), power((q, 0, -1), n//2-j))
        p = plus(p, times(term, (comb(n, 2*j+1),)))
        r = plus(r, times(term, (comb(n, 2*j),)))
    return primitive(p), primitive(plus(p, times(X, r)))


def signed_counts(n, q):
    p, s = signed_pair(n, q)
    whole = squarefree(times(p, s))
    # Endpoint roots correspond to excluded horizontal directions.
    whole = remove(whole, (-q, 0, 1))
    first = whole
    for j in range(1, n):
        for f in signed_pair(j, q):
            first = remove(first, f)
    def number(f):
        return nroots(f, lambda h: at_radical(h, q, -1), lambda h: at_radical(h, q, 1))
    return number(whole), number(first)


def unsigned_pair(n, q):
    # Ordinary Chebyshev recurrences in x. Then pass to u=x^2.
    def advance(a, b):
        return plus(times((0, 2), b), tuple(-z for z in a))
    a, b = ONE, X
    c, d = (), ONE
    for _ in range(n-1):
        a, b = b, advance(a, b)
        c, d = d, advance(c, d)
    p = d[(n-1) % 2::2]
    s = plus(times((q,), times(b, b)), (0, 0, -1))[::2]
    return primitive(p), primitive(s)


def unsigned_counts(n, q):
    p, s = map(squarefree, unsigned_pair(n, q))
    p = remove(p, (0, -q, 1))   # endpoints 0 and q
    s = remove(s, X)             # endpoint 0 only
    def number(a, b):
        def interior(f):
            return nroots(f, lambda h: sign(h[0]), lambda h: sign(evaluate(h, q)))
        return 2*interior(a)+interior(remove(b, (-q, 1)))+int(evaluate(b, q) == 0)
    total = number(p, s)
    for j in range(1, n):
        oldp, olds = unsigned_pair(j, q)
        p = remove(remove(p, oldp), olds)
        s = remove(s, oldp)
    return total, number(p, s)


def count(n, q):
    if n < 1 or not isinstance(q, Q) or not 0 < q < 1:
        raise ValueError("Use n >= 1 and a rational squared radius in (0,1).")
    a = signed_counts(n, q)
    b = unsigned_counts(n, q)
    assert a == b and 0 <= a[1] <= a[0], (n, q, a, b)
    return a


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError("Enable assertions")
    if len(sys.argv) == 3:
        print("all, first =", count(int(sys.argv[1]), Q(sys.argv[2])))
    else:
        sample = [Q(t) for t in ('1/10000','1/25','1/9','1/4','1/3','1/2','16/25',
                                  '3/4','4/5','9/10','9999/10000')]
        for n in range(1, 13):
            cases = [count(n, q) for q in sample]
            print(n, *cases)
            assert cases[0] == (1-n%2,)*2
            if n >= 3:
                phi = sum(gcd(k, n) == 1 for k in range(1, n))
                assert cases[-1] == (2*n-3, phi+n-1-n%2)
        assert count(5, Q(16, 25)) == (4, 4)
        print("All 132 comparisons passed.")
