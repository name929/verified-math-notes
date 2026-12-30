"""Rigorous 3-4-5 limit. Only integer operations, including in log()."""
from math import isqrt

Q = 10**300


def interval(x):
    return x if isinstance(x, I) else I(x*Q, x*Q)


class I:
    def __init__(self, lo, hi):
        assert type(lo) is int and type(hi) is int and lo <= hi
        self.lo, self.hi = lo, hi

    def __add__(self, x):
        x = interval(x)
        return I(self.lo+x.lo, self.hi+x.hi)

    __radd__ = __add__

    def __neg__(self):
        return I(-self.hi, -self.lo)

    def __sub__(self, x):
        return self + (-x)

    def __rsub__(self, x):
        return -self + x

    def __mul__(self, x):
        x = interval(x)
        vals = [a*b for a in (self.lo, self.hi) for b in (x.lo, x.hi)]
        return I(min(vals)//Q, -(-max(vals)//Q))

    __rmul__ = __mul__

    def __truediv__(self, x):
        x = interval(x)
        assert x.lo > 0
        vals = [(a*Q, b) for a in (self.lo, self.hi) for b in (x.lo, x.hi)]
        return I(min(a//b for a, b in vals), max(-(-a//b) for a, b in vals))

    def sqrt(self):
        return I(isqrt(self.lo*Q), isqrt(self.hi*Q)+1)


def log(x):
    for _ in range(5):
        x = x.sqrt()
    r = (x-1)/(x+1)
    assert 0 <= r.lo <= r.hi < Q//16
    rr = r*r
    s, power = interval(0), r
    for k in range(96):
        s += power/(2*k+1)
        power *= rr
    rest = power/(1-rr)
    return 64*(s+I(0, rest.hi))


D = interval(1)/3 + log(interval(3))/4


def distance(x, y, z):
    t = (x*x + z*z - y*y)/(2*z)
    v = z-t
    h2 = x*x - t*t
    assert h2.lo > 0
    return (t*x + v*y + h2*log((x+t)*(y+v)/h2))/(3*z*D)


def step(a, b, c):
    assert 0 < a.lo and a.hi < b.lo and b.hi < c.lo and a.lo+b.lo > c.hi
    return distance(b, a, c), distance(a, c, b), distance(c, b, a)


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Run with assertions enabled')
    a, b, c = map(interval, (3, 4, 5))
    for _ in range(200):
        a, b, c = step(a, b, c)
    x, _, z = step(a, b, c)
    S = 20*((1-a/c)+(1-x/z))
    assert 0 <= S.lo <= S.hi < Q
    error = (S/(1-S)).hi
    limit = c*I(Q-error, Q+error)
    unit = Q//10**16
    expected = 39975950855238902
    assert expected*unit < limit.lo <= limit.hi < (expected+1)*unit
    print('3.9975950855238902 < limit < 3.9975950855238903')
