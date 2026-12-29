"""Dimension-only proof for cube side 24 and n in {7,8}. Standard Python."""
from itertools import permutations, product
from math import prod, isqrt

P = 211
SIDE = 24
OTHERS = (3, 5, 7)


def sizes(k):
    vals = range(k, SIDE + 1, k)
    return (d for d in product(vals, repeat=3) if min(d) == k)


def signature(d, k):
    # Product of the two evaluations using inverse roots. Denominators
    # depend only on the chosen orders, so both sides may omit them.
    def factor(length, order):
        e = (P - 1) // order * length
        return (1 - pow(2, e, P)) * (1 - pow(2, -e % (P - 1), P))
    triple = (2,) + tuple(q for q in OTHERS if q != k)
    return tuple(prod(factor(u, q) for u, q in zip(d, orders)) % P
                 for orders in permutations(triple))


def check():
    assert all(P % i for i in range(2, isqrt(P) + 1))
    assert min(i for i in range(1, P) if pow(2, i, P) == 1) == P - 1
    index = {k: {} for k in OTHERS}
    for k in OTHERS:
        for d in sizes(k):
            index[k].setdefault(signature(d, k), []).append(d)
    candidates = []
    for d in sizes(1):
        if list(d) != sorted(d):
            continue
        lists = [index[k].get(signature(d, k), []) for k in OTHERS]
        for other in product(*lists):
            candidates.append((d,) + other)
    assert len(candidates) == 2
    for odd in candidates:
        total = sum(map(prod, odd))
        if (SIDE**3 - total) % 8:
            print(odd, "excluded by volume mod 8")
            continue
        areas = [y*z for x, y, z in odd if x % 2]
        assert all(sum(row) != 0 for row in product(*[(v, -v) for v in areas]))
        print(odd, "excluded by alternating x-slices")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O.")
    check()
