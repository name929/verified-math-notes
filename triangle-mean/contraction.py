"""Integer certificate for the global two-step relative-spread bound."""
from collections import Counter
from math import isqrt

Q = 1 << 18
N = 128


def ceil_div(num, den):
    assert den > 0
    return -(-num // den)


def enclose(box):
    """Bound the next shape and the spread multiplier. Endpoints have scale Q."""
    a0, a1, b0, b1 = box
    assert 0 <= a0 <= a1 <= Q and Q//2 <= b0 <= b1 <= Q
    d = 2*N
    radius = Q//d
    assert d*radius == Q
    U0 = V0 = W0 = U1 = V1 = W1 = P1 = 0
    for k in range(1, d, 2):
        j = d-k

        def floor_at_midpoint(x, y, z):
            s = d*(j*x*x + k*y*y) - j*k*z*z
            return isqrt(max(0, s)) // d

        # Endpoint substitution at fixed t, then the norm's Lipschitz bound.
        u = floor_at_midpoint(b0, Q, a1) - radius
        v = max(0, floor_at_midpoint(Q, a0, b1) - radius)
        w = max(0, floor_at_midpoint(b0, a0, Q) - radius)
        assert u > 0
        U0 += u
        V0 += v
        W0 += w
        U1 += floor_at_midpoint(b1, Q, a0) + 1 + radius
        V1 += floor_at_midpoint(Q, a1, b0) + 1 + radius
        W1 += floor_at_midpoint(b1, a1, Q) + 1 + radius
        # q(t)=t(2-t) has its maximum at the right endpoint.
        P1 += ceil_div(Q*Q*(k+1)*(2*d-k-1), d*d*(u+w))
    # All sums have scale N*Q. A normalized middle side is at least 1/2.
    image = (Q*W0//U1, min(Q, ceil_div(Q*W1, U0)),
             max(Q//2, Q*V0//U1), min(Q, ceil_div(Q*V1, U0)))
    return image, ceil_div((Q+a1)*P1, U0)


def visit(box, depth, counts):
    a, b, c, d = box
    if a > d or b + d < Q:
        return
    image, first = enclose(box)
    _, second = enclose(image)
    if 10*first*second < 9*Q*Q:
        counts[depth] += 1
        return
    assert depth < 8, ("unresolved box", box)
    x, y = (a+b)//2, (c+d)//2
    for lo, hi in [(a, x), (x, b)]:
        for lower, upper in [(c, y), (y, d)]:
            visit((lo, hi, lower, upper), depth+1, counts)


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError("Run with Python assertions enabled")
    counts = Counter()
    visit((0, Q, Q//2, Q), 0, counts)
    assert counts == {3: 1, 4: 98, 5: 135, 6: 136, 7: 95}
    print("Certified boxes by depth:", dict(sorted(counts.items())))
    print("Certified boxes:", sum(counts.values()))
