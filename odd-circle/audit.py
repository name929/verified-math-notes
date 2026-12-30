"""Second certificate for the inequalities in Section 5.

Fixed grid in alpha. All bounds are integers in units of 10^-16.
Use direct scalar series at endpoints, with no interval-arithmetic package.
"""
from fractions import Fraction
from functools import lru_cache
from math import comb, factorial, isqrt, prod

R = 10**16
UNIT = R // 10000


def down(*xs):
    return prod(xs) // R**(len(xs)-1)


def up(*xs):
    return down(*xs) + 1


def quotient(a, b):
    assert b > 0
    return R*a // b


# Machin's identity. The 14-term and 15-term partial sums bracket arctan(1/n).
def atan_sum(n, terms):
    return sum(Fraction((-1)**j, (2*j+1)*n**(2*j+1)) for j in range(terms))


P0 = (16*atan_sum(5, 14) - 4*atan_sum(239, 15))*R // 1
P1 = (16*atan_sum(5, 15) - 4*atan_sum(239, 14))*R // 1 + 1


# Factorial denominators for direct cosine and sinc sums through degree 22.
# The next term is smaller than one unit. For each of 12 terms we round
# toward minus infinity, so the total error of rounding is below 12 units.
assert R*6**24 < 5**24*factorial(24)
DEN = [[R**(2*j)*factorial(2*j+k) for j in range(12)] for k in (0, 1)]


@lru_cache(maxsize=8192)
def trig(x, k):
    assert 0 <= x <= 6*R//5
    numerator = R
    v = 0
    for den in DEN[k]:
        v += numerator // den
        numerator *= -x*x
    return v-1, v+13


# Use the direct series for arcsin(z) up to degree 79, including z > 1/2.
# The positive tail is at most (3/5)^81 / (1 - (3/5)^2) < 1/R.
assert R*3**81*25 < 5**81*16
COEFF = [(comb(2*j, j), (2*R)**(2*j)*(2*j+1)) for j in range(40)]


def asin_floor(z):
    assert 0 <= z <= 3*R//5
    power = z
    v = 0
    for a, b in COEFF:
        v += a*power // b
        power *= z*z
    return v  # upper bound is v+41


def bounds(a, b, l, h):
    """Bounds on A and H on [a,b] x [l,h], keeping all digits scaled."""
    assert 0 <= l <= h < R
    # sinc and cos are decreasing. sin(alpha) = alpha * sinc(alpha).
    d0, d1 = trig(b, 1)[0], trig(a, 1)[1]
    s0, s1 = down(a, d0), up(b, d1)
    t0, t1 = down(a, l), up(b, h)
    z0 = quotient(down(l, trig(t1, 1)[0]), d1)
    z1 = quotient(up(h, trig(t0, 1)[1]), d0) + 1
    assert 0 <= z0 <= z1 <= 3*R//5
    y0, y1 = isqrt(R*R-z1*z1), isqrt(R*R-z0*z0)+1
    f0, f1 = R-up(2*z1, z1), R-down(2*z0, z0)
    assert 0 < f0 <= f1
    g0 = quotient(down(z0, R+down(s0, s0, f0)), up(d1, y1))
    g1 = quotient(up(z1, R+up(s1, s1, f1)), down(d0, y0)) + 1
    p0, p1 = down(trig(t1, 0)[0], y0), up(trig(t0, 0)[1], y1)
    a0, a1 = p0-up(R-l, g1), p1-down(R-h, g0)
    # arccos(z)-z*sqrt(1-z^2) decreases and its two summands
    # can alternatively be bounded separately, as done here.
    u0 = P0//2 - asin_floor(z1) - 41 - up(z1, y1)
    u1 = P1//2 + 1 - asin_floor(z0) - down(z0, y0)
    assert 0 < u0 <= u1
    twice_lo = 2*down(l, p0) + down(d0, u0) - up(R-down(l, l), g1)
    twice_hi = 2*up(h, p1) + up(d1, u1) - down(R-up(h, h), g0)
    return a0, a1, twice_lo//2, twice_hi//2+1


def sin_bounds(t):
    d0, d1 = trig(t, 1)
    return down(t, d0), up(t, d1)


def verify():
    assert sin_bounds(11072*UNIT)[0] > 0
    assert 5*sin_bounds(11072*UNIT)[0]**2 > 4*R*R
    for k, a, b in [(5, 9272, 9273), (6, 7297, 7298), (7, 6082, 6100)]:
        assert k*sin_bounds(a*UNIT)[1] < 4*R < k*sin_bounds(b*UNIT)[0]
    assert 9*sin_bounds(P1//7+1)[1] < 4*R and 10*P1 < 32*R
    rows = [(4, 9272, 10400, 4700), (4, 10400, 11072, 2700),
            (5, 7297, 8440, 4700), (5, 8440, 9273, 2100),
            (6, 6082, 7298, 4700), (7, 0, 6100, 5000)]
    margins = [R, R, R, R]
    count = 0
    for k, lo, hi, split in rows:
        c = split*UNIT
        grid = 10 if k <= 5 else 1
        step = UNIT // grid
        for i in range(lo*grid, hi*grid):
            count += 1
            a, b = i*step, (i+1)*step
            j0 = down(P0, trig(b, 1)[0])//4
            j1 = up(P1, trig(a, 1)[1])//4 + 1
            if k == 7:
                upper = 2*P1//7 + 1
                lower = 7*j0//8
            else:
                B0, B1 = quotient(P0, b), quotient(P1, a)+1
                assert B1 < k*R
                upper, lower = B1//k+1, B0//(k+1)
                l = max(0, B0-(k-1)*R)
                h = max(0, B1-(k-1)*R)
                assert h < c
                if h:
                    a0, _, _, h1 = bounds(a, b, l, h)
                    assert a0 > 0 and h1 > 0
                    margins[0] = min(margins[0], c-h)
                    margins[1] = min(margins[1], B0//k - quotient(h1, a0) - 1)
            a0, a1, h0, h1 = bounds(a, b, c, c)
            assert 0 < a0 <= a1 < R and 0 < h0 <= h1 < j0
            margins[2] = min(margins[2], quotient(h0, a1) - upper)
            margins[3] = min(margins[3], lower - quotient(j1-h0, R-a1) - 1)
    print("Fixed grid boxes:", count)
    print("Lower bounds in units of 10^-16 for c-L and B/k-h(L) where L>0,")
    print("and for h(c)-B/k and B/(k+1)-ell(c) everywhere:", *margins)
    assert count == 45076 and min(margins) > 28*UNIT


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError("Use Python with assertions enabled")
    verify()
