"""Position sets of the unique increasing (m+1)-subsequence, with no decreasing (n+1)."""

from fractions import Fraction
from itertools import combinations
from math import comb, factorial
from sys import argv


def count(m, n):
    """Number of realizable position sets in [mn+1], for positive m and n."""
    if m < 1 or n < 1:
        raise ValueError("positive parameters required")
    size = m * n + 1

    def between(a, b):
        prev = [1] * (size + 1)
        for i in range(1, m + 2):
            lo = i * a if i <= m else 1
            hi = size + 1 - (m + 2 - i) * b if i >= 2 else size
            if lo > hi:
                return 0
            row = [0] * (size + 1)
            for x in range(lo, hi + 1):
                row[x] = row[x - 1] + prev[x - 1]
            row[hi + 1:] = [row[hi]] * (size - hi)
            prev = row
        return prev[size]

    return sum(between(c, n + 1 - c) - between(c + 1, n + 1 - c)
               for c in range(1, n + 1))


def ranks(m, n, pos):
    """All admissible ranks c. Input is a sorted (m+1)-tuple, one-based."""
    size = m * n + 1
    left = min(pos[i - 1] // i for i in range(1, m + 1))
    right = min((size + 1 - pos[-i]) // i for i in range(1, m + 1))
    return range(n + 1 - right, left + 1)


def witness(m, n, pos, c):
    """Construct a permutation realizing pos, given an admissible c."""
    size = m * n + 1
    low = m * (n - c)
    perm = [0] * size
    for i, x in enumerate(pos, 1):
        perm[x - 1] = low + i
    slots = (i for i in range(size) if perm[i] == 0)
    for width, start in ((c - 1, low + m + 1), (n - c, 0)):
        for j in range(m):
            for r in range(width, 0, -1):
                perm[next(slots)] = start + j * width + r
    return tuple(perm)


def exhaustive(m, n):
    """Direct prefix enumeration, with no use of the position bounds."""
    size = m * n + 1
    seen = set()
    leaves = 0

    def visit(rem, rows, unique):
        nonlocal leaves
        if not rem:
            leaves += 1
            if unique is not None:
                seen.add(unique)
            return
        for x in rem:
            # Keep the length, multiplicity and one example for the longest
            # increasing subsequence ending at x, plus the decreasing length.
            best, ways, path, dec = 0, 1, (), 1
            for y, length, mult, example, down in rows:
                if y < x:
                    if length > best:
                        best, ways, path = length, mult, example
                    elif length == best:
                        ways += mult
                elif down >= dec:
                    dec = down + 1
            if dec > n or best > m or (best == m and (ways > 1 or unique is not None)):
                # This prefix is already impossible, whatever follows it.
                leaves += factorial(len(rem) - 1)
                continue
            path = path + (len(rows) + 1,)
            rows.append((x, best + 1, ways, path, dec))
            visit(rem - {x}, rows, path if best == m else unique)
            rows.pop()

    visit(set(range(1, size + 1)), [], None)
    assert leaves == factorial(size)
    return seen


def check(m, n):
    size = m * n + 1
    actual = exhaustive(m, n) if size <= 10 else None
    total = certificates = 0
    for pos in combinations(range(1, size + 1), m + 1):
        choices = ranks(m, n, pos)
        if actual is not None:
            assert bool(choices) == (pos in actual), (m, n, pos)
        total += bool(choices)
        for c in choices:
            certificates += 1
            if size > 17:
                continue
            perm = witness(m, n, pos, c)
            assert sorted(perm) == list(range(1, size + 1))
            for length, sign in ((m + 1, 1), (n + 1, -1)):
                for seq in combinations(range(size), length):
                    if all(sign * (perm[j] - perm[i]) > 0 for i, j in zip(seq, seq[1:])):
                        assert sign == 1 and tuple(i + 1 for i in seq) == pos
            assert all(perm[i - 1] < perm[j - 1] for i, j in zip(pos, pos[1:]))
    assert total == count(m, n)
    print(f"({m},{n})  sets={total}  (set,rank) pairs={certificates}")


def check_bound(n):
    assert n >= 12
    size = n * n + 1
    h = n + 1
    M = size + 2
    B = comb(size, h)
    R = Fraction(comb(M, h), B)
    r = n // 2
    actual = Fraction(count(n, n), B)
    approx = Fraction(n**6 - 4*n**5 + 10*n**4 - 14*n**3 + 5*n**2 - 10*n + 4,
                      2*size*(size - n)*(size - n + 1))
    q = Fraction(2*n, M)
    bound = R * ((n - 3)*comb(h, r)*q**r + Fraction(2, n)*q**h)
    assert abs(actual - approx) <= bound
    print(f"n={n}  error bound verified by exact arithmetic")


if __name__ == "__main__":
    if len(argv) > 1:
        m, n = map(int, argv[1:])
        print(count(m, n))
    else:
        if not __debug__:
            raise RuntimeError("run without -O to keep validation enabled")
        for pair in [(1, 1), (1, 4), (4, 1), (2, 2), (2, 3), (3, 2), (2, 4),
                     (4, 2), (3, 3), (4, 4), (5, 5)]:
            check(*pair)
        assert list(ranks(3, 3, (1, 2, 3, 8))) == [1]
        assert not ranks(3, 3, (1, 2, 3, 9))
        for n in range(1, 13):
            print(f"{n}  {count(n, n)} of {comb(n*n + 1, n + 1)}")
        for n in (12, 13, 20, 31, 40):
            check_bound(n)
