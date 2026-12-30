"""Independent orbit enumeration, then finite-difference tests of both formulas."""

from functools import reduce
from operator import xor
from itertools import combinations_with_replacement, permutations
from fractions import Fraction
from math import factorial, lcm
from bags import table


def brute(n, kmax):
    # Use subsets of [n] as bitmasks, with no forest representation.
    full = (1 << n) - 1
    masks = [m for m in range(1, full + 1) if bin(m).count("1") % 2]
    actions = [
        {m: sum(1 << perm[j] for j in range(n) if (m >> j) & 1)
         for m in masks}
        for perm in permutations(range(n))
    ]
    covered = set()
    out = []
    for k in range(kmax + 1):
        types = 0
        for family in combinations_with_replacement(masks, k):
            if family in covered:
                continue
            union = 0
            for a in family:
                union |= a
            if union != full:
                continue
            if any(a & b not in (0, a, b) for a in family for b in family):
                continue
            types += 1
            covered.update(tuple(sorted(g[a] for a in family)) for g in actions)
        out.append(types)
    return out


def brute_marbles(n, k):
    # Quotient first by marbles, then by permutations of the bags.
    full = (1 << k) - 1
    masks = range(1, full + 1)
    actions = [
        {m: sum(1 << perm[j] for j in range(k) if (m >> j) & 1)
         for m in masks}
        for perm in permutations(range(k))
    ]
    types = set()
    for assignment in combinations_with_replacement(masks, n):
        if reduce(xor, assignment, 0) != full:
            continue
        sets = [sum(1 << i for i, m in enumerate(assignment) if (m >> j) & 1)
                for j in range(k)]
        if any(a & b not in (0, a, b) for a in sets for b in sets):
            continue
        types.add(min(tuple(sorted(g[m] for m in assignment)) for g in actions))
    return len(types)


def finite_differences(values, degree, step, leading):
    # Values on one residue class, starting at its first admissible integer.
    assert len(values) >= degree + 3
    for _ in range(degree):
        values = [b - a for a, b in zip(values, values[1:])]
    assert all(a == leading * factorial(degree) * step**degree for a in values)


def verify():
    f = table(30, 30)
    for n in range(7):
        assert brute(n, 5) == f[n][:6]
    assert f[9][4] == brute_marbles(9, 4) == 88 and f[30][30] == 1375393791855699304
    print("All 42 direct orbit counts agree, including empty cases.")

    print("Direct membership counts give 88 for (9, 4).")
    for n in range(1, 6):
        step = lcm(*range(1, n + 1))
        i = (n - (1 if n % 2 else 2)) // 2
        degree = n + i - 1
        leading = Fraction(1, factorial(n) * factorial(i) * 6**i)
        row = table(n, step * (degree + 3))[n]
        for k in range(1, step + 1):
            finite_differences(row[k::step], degree, step, leading)
    print("Fixed n = 1..5, all residue classes pass.")

    for k in range(1, 6):
        step = 2 * lcm(*range(1, k + 1))
        col = [row[k] for row in table(step * (k + 2) - 1, k)]
        for n in range(step):
            leading = Fraction((k+1)**(k-1) - (-1)**n * (k-1)**(k-1),
                               2**k * factorial(k) * factorial(k-1))
            finite_differences(col[n::step], k-1, step, leading)
    print("Fixed k = 1..5, all residue classes pass.")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled.")
    verify()
