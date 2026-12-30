"""Rigorous closed-interval certificate. Only Python integer operations."""
from collections import Counter
from math import comb, factorial, isqrt

Q = 10**22


def interval(x):
    if isinstance(x, I):
        return x
    assert type(x) is int
    return I(x*Q, x*Q)


class I:
    def __init__(self, a, b):
        assert type(a) is int and type(b) is int and a <= b
        self.a, self.b = a, b

    def __add__(self, other):
        y = interval(other)
        return I(self.a+y.a, self.b+y.b)

    __radd__ = __add__

    def __neg__(self):
        return I(-self.b, -self.a)

    def __sub__(self, other):
        return self + (-other)

    def __rsub__(self, other):
        return -self + other

    def __mul__(self, other):
        y = interval(other)
        p = [u*v for u in (self.a, self.b) for v in (y.a, y.b)]
        return I(min(p)//Q, -(-max(p)//Q))

    __rmul__ = __mul__

    def __truediv__(self, other):
        y = interval(other)
        assert y.a > 0
        p = [(u*Q, v) for u in (self.a, self.b) for v in (y.a, y.b)]
        return I(min(a//b for a, b in p), max(-(-a//b) for a, b in p))

    def __rtruediv__(self, other):
        return interval(other) / self

    def sqrt(self):
        assert self.a >= 0
        return I(isqrt(self.a*Q), isqrt(self.b*Q)+1)

    def __lt__(self, other):
        return self.b < interval(other).a


# At 0 <= x <= 6/5, degree 24 even Taylor series for cosine and sinc
# have truncation errors bounded by (6/5)^26 / 26! < 1/Q.
assert 6**26 * Q < 5**26 * factorial(26)
COEFFICIENTS = [[interval((-1)**j)/factorial(2*j+k) for j in range(13)]
                for k in (0, 1)]


def trigonometric(x, kind):
    assert 0 <= x.a <= x.b <= 6*Q//5
    y = x*x
    coeff = COEFFICIENTS[kind]
    p = coeff[-1]
    for c in reversed(coeff[:-1]):
        p = c + p*y
    return p + I(-1, 1)


def sinc(x):
    return trigonometric(x, 1)


def sin(x):
    return x*sinc(x)


def cos(x):
    return trigonometric(x, 0)


# At 0 <= x <= 1/2, the omitted asin terms are at most
# (1/2)^81 / (1 - 1/4) < 1/Q.
assert 4*Q < 3*2**81
ASIN = [interval(comb(2*j, j))/(4**j*(2*j+1)) for j in range(40)]


def arcsin_small(x):
    assert 0 <= x.a <= x.b <= Q//2
    y = x*x
    p = ASIN[-1]
    for c in reversed(ASIN[:-1]):
        p = c + p*y
    return x*p + I(0, 1)


PI = 6*arcsin_small(interval(1)/2)


def point(v):
    """Return v/10000."""
    return interval(v)/10000


def stats(alpha, x):
    """Mass A and first moment H of (g - g(x))_+ on [0,1]."""
    assert 0 <= x.a <= x.b < Q
    beta = alpha*x
    d = sinc(alpha)
    z = x*sinc(beta)/d
    y = (1-z*z).sqrt()
    arc = PI/2 - 2*arcsin_small(z/(2+2*y).sqrt())
    g = z*(1 + sin(alpha)*sin(alpha)*(1-2*z*z))/(d*y)
    tail = cos(beta)*y
    A = tail - (1-x)*g
    H = x*tail + d*(arc-z*y)/2 - (1-x*x)*g/2
    return A, H


# The ranges deliberately overlap at the transitions. A row k=7
# covers every k >= 7 and also the removable boundary alpha=0.
ROWS = [
    (4, 9272, 10400, 4700),
    (4, 10400, 11072, 2700),
    (5, 7297, 8440, 4700),
    (5, 8440, 9273, 2100),
    (6, 6082, 7298, 4700),
    (7, 0, 6100, 5000),
]


def verify_endpoints():
    assert 2/interval(5).sqrt() < sin(point(11072))
    for a, k, b in [(9272, 5, 9273), (7297, 6, 7298), (6082, 7, 6100)]:
        assert sin(point(a)) < interval(4)/k < sin(point(b))
    # For k=8, alpha>=asin(4/9)>pi/7. For k>=9, pi(k+1)/4 <= k-1.
    assert sin(PI/7) < interval(4)/9 and PI*10 < 32


def prove_box(k, alpha, c):
    mean = PI*sinc(alpha)/4
    if k == 7:
        # B/k < 2*pi/7, B/(k+1) >= (7/8) mean, L=0.
        upper = 2*PI/7
        lower = 7*mean/8
    else:
        B = PI/alpha
        if not B < k:
            return False
        upper = B/k
        lower = B/(k+1)
        t = B-k+1
        if t.b > 0:
            x = I(max(0, t.a), t.b)
            if not x < c:
                return False
            A, H = stats(alpha, x)
            if not (interval(0) < A and H < upper*A):
                return False
    A, H = stats(alpha, c)
    return (interval(0) < A < 1 and upper*A < H
            and mean-H < lower*(1-A))


def visit(k, alpha, c, depth, counts):
    if prove_box(k, alpha, c):
        counts[depth] += 1
        return
    assert depth < 16, (k, alpha.a, alpha.b, c.a)
    m = (alpha.a + alpha.b)//2
    visit(k, I(alpha.a, m), c, depth+1, counts)
    visit(k, I(m, alpha.b), c, depth+1, counts)


def main():
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    verify_endpoints()
    total = 0
    for k, a, b, c in ROWS:
        counts = Counter()
        visit(k, I(point(a).a, point(b).b), point(c), 0, counts)
        total += sum(counts.values())
        print((k, a, b, c), "boxes", sum(counts.values()), "max depth", max(counts))
    print("All interval checks passed:", total, "boxes")


if __name__ == "__main__":
    main()
