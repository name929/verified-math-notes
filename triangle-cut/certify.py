"""Certified probability for Math Stack Exchange 1690448. Python 3 standard library."""
from fractions import Fraction as Q
from math import comb

N = 112
DIGITS = 30

def root(f, left, right):
    """Bisection at points with bounded denominators, returning the lower bound."""
    assert f(left) < 0 < f(right)
    for _ in range(N):
        mid = (left + right) / 2
        if f(mid) < 0:
            left = mid
        else:
            right = mid
    return left


def add(p, q):
    r = [Q(0)] * max(len(p), len(q))
    for poly in (p, q):
        for i, c in enumerate(poly):
            r[i] += c
    return r


def mul(p, q):
    r = [Q(0)] * (len(p) + len(q) - 1)
    for i, a in enumerate(p):
        if a:
            for j, b in enumerate(q):
                if b:
                    r[i + j] += a * b
    return r


def horner(coeffs, p):
    """Return sum coeffs[i] * p(r)**i as a polynomial in ascending order."""
    result = [Q(0)]
    for c in reversed(coeffs):
        result = mul(result, p)
        result[0] += c
    return result


def integral(p, x, y):
    def primitive(t):
        v = Q(0)
        for j in reversed(range(len(p))):
            v = t * (v + Q(p[j], j + 1))
        return v
    return primitive(y) - primitive(x)


def enclosure():
    a = root(lambda r: r**3-r**2+3*r-1, Q(1, 3), Q(2, 5))
    b = root(lambda r: r**4-r**3+2*r-1, Q(1, 2), Q(3, 5))
    c = root(lambda r: r**2-(1-r+r**2)**3, Q(7, 10), Q(3, 4))
    z = [0, 1, -1]
    d = [Q(comb(2*k, k), 4**k) for k in range(N+1)]
    # D = 1-z.  A approximates D^(-3/2).
    A = horner([(2*k+1)*d[k] for k in range(N)], z)
    B = horner([Q(1, 2)]*N, [Q(1, 2), 0, Q(-1, 2)])
    S = horner([1] + [-d[k]/(2*k-1) for k in range(1, N)], [0, 0, Q(3, 4)])
    T = horner([1]*N, [0, 0, 1])
    U = horner([1-d[k+1] for k in range(N)], z)
    first = mul(mul([0, Q(3, 2)], A), B)
    second = mul(mul([0, Q(3, 2)], A), mul(add(S, [0, Q(-1, 2)]), T))
    third = mul([Q(3, 2)], U)
    estimate = (integral(first, Q(0), a) + integral(second, a, b)
                + integral(third, b, c) + integral(first, c, Q(1)))
    error = Q(50, 2**N)
    return estimate - error, estimate + error


if __name__ == "__main__":
    lo, hi = enclosure()
    scale = 10**DIGITS
    prefix = int(lo * scale)
    assert 0 < lo < hi < 1 and prefix < lo * scale < hi * scale < prefix + 1
    print(f'0.{prefix:0{DIGITS}d} < P < 0.{prefix + 1:0{DIGITS}d}')
