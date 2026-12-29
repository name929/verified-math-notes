"""Diagnostics for the reverse pizza theorem. Python 3, standard library only."""

from fractions import Fraction as Q
from math import comb, cos, sin, pi, fsum, sqrt


def moment_table(a, b, x, limit):
    """Exact M_{2m}(x)/pi on the ellipse of semiaxes a+b, a-b.

    The boundary is w = a*u + b/u on |u|=1.  Since |x| < a+b and
    0 <= b < a, both roots of a*u**2 - x*u + b lie inside the circle.
    Indeed they start there at x=0 and cannot cross the boundary.
    With t=1/u, C_j(x+h) is the coefficient of t**j in
        (a-b*t**2)*(b+a*t**2)**j / (a-(x+h)*t+b*t**2).
    Compute the C_j Taylor coefficients before applying equation (2).
    """
    a, b, x = map(Q, (a, b, x))
    assert 0 <= b < a and abs(x) < a + b
    inv, c = {}, {}
    for r in range(limit + 2):
        for d in range(r + 1):
            inv[r, d] = (int(r == d == 0)
                         + x * inv.get((r - 1, d), 0)
                         + inv.get((r - 1, d - 1), 0)
                         - b * inv.get((r - 2, d), 0)) / a
    for j in range(limit + 2):
        for d in range(j + 1):
            c[j, d] = sum(
                comb(j, k) * b**(j-k) * a**k
                * (a * inv.get((j-2*k, d), 0)
                   - b * inv.get((j-2*k-2, d), 0))
                for k in range((j-d)//2 + 1)
            )
    return {
        m: sum(comb(m+1, j) * (-x)**(m+1-j) * c[j, m-1]
               for j in range(m-1, m+2)) / (m+1)
        for m in range(1, limit + 1)
    }


def radius_sq(A, B, x, angle):
    """Solve the ellipse equation along the ray from (x,0)."""
    u, v = cos(angle), sin(angle)
    p = (u/A)**2 + (v/B)**2
    q = x*u/A**2
    return ((sqrt(q*q + p*(1 - (x/A)**2)) - q)/p)**2


def radial_moment(A, B, x, k, steps=8192):
    # Reflection about the x-axis kills the imaginary part.
    return fsum(radius_sq(A, B, x, t)*cos(k*t)
                for t in (2*pi*i/steps for i in range(steps))) / steps


def imbalance(A, B, x, n, alpha, steps=2048):
    """Midpoint integration on each slice separately, normalized by pi."""
    delta = pi/(n*steps)
    return fsum((-1)**j * fsum(
        radius_sq(A, B, x, alpha + (steps*j+i+0.5)*delta)
        for i in range(steps)) for j in range(2*n)) / (2*n*steps)


def main():
    for a, b in [(1, 0), (3, 0), (3, 1), (4, 3), (7, 2)]:
        # At the center, map the uniform disk via w=a*u+b*conj(u).
        # The angle average of ((b+a*t)/(a+b*t))**m with t=exp(-2i theta)
        # is its constant term (b/a)**m. The Jacobian is a**2-b**2.
        for m, y in moment_table(a, b, 0, 20).items():
            assert y == (a*a-b*b)*Q(b, a)**m
        for x in [Q(a+b, 3), -Q(4*(a+b), 5)]:
            for m, y in moment_table(a, b, x, 12).items():
                if b == 0:
                    assert y == (x*x/2 if m == 1 else 0)
                direct = radial_moment(a+b, a-b, float(x), 2*m)
                assert abs(float(y) - direct) < 1e-10
    for n in [4, 6, 8, 10, 12]:
        for x in [0.0, 0.5, 0.99, 1.0]:
            for alpha in [0.0, 0.157, pi/(2*n)]:
                assert abs(imbalance(1, 1, x, n, alpha)) < 1e-12
    for n in [1, 2, 3, 5, 7, 9]:
        assert abs(imbalance(1, 1, 0.9, n, pi/(2*n))) > 1e-5
    for n in [4, 6, 8]:
        assert abs(imbalance(3, 1, 0.0, n, pi/(2*n))) > 0.1
    print("Reverse pizza diagnostics passed (exact ellipse identities and numerical slices).")


if __name__ == "__main__":
    main()
