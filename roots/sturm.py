"""Integer Sturm count. Lists are in descending order of degree."""
from math import gcd


def negative_remainder(p, q):
    # Multiplying by |lead(q)| preserves all signs. Reduce the content
    # after each step. Return a positive multiple of -(p mod q).
    while p and len(p) >= len(q):
        scale = abs(q[0])
        c = p[0] * (1 if q[0] > 0 else -1)
        p = [scale*v for v in p]
        for i, x in enumerate(q):
            p[i] -= c*x
        while p and not p[0]:
            p.pop(0)
        if p:
            g = gcd(*p)
            p = [x//g for x in p]
    return [-x for x in p]


def changes(signs):
    return sum(x*y < 0 for x, y in zip(signs, signs[1:]))


def roots(p):
    """Number of real roots, counting multiplicity."""
    assert p and p[0]
    total = 0
    while len(p) > 1:
        derivative = [c*(len(p)-1-i) for i, c in enumerate(p[:-1])]
        chain = [p, derivative]
        while True:
            r = negative_remainder(chain[-2], chain[-1])
            if not r:
                break
            chain.append(r)
        at_plus = [f[0] for f in chain]
        at_minus = [f[0]*(-1)**(len(f)-1) for f in chain]
        total += changes(at_minus) - changes(at_plus)
        p = chain[-1]  # a nonzero scalar times gcd(p, derivative)
    return total
