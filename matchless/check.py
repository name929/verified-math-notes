"""Exact integer checks for the no-match probability problem.
Run python3 check.py counts.txt after compiling and running rows.cpp.
A generic cell-by-cell counter is also exposed through --count W H Q.
"""
from collections import defaultdict
from fractions import Fraction
from functools import lru_cache
from itertools import product
from math import isqrt
from pathlib import Path
import sys


def count(width, height, q):
    """A reference algorithm for positive W,H,q. Runtime grows rapidly with width."""
    if min(width, height, q) < 1:
        raise ValueError('positive dimensions and colors required')
    w, h = sorted((width, height))
    # Most recent cells first. A negative label means that this cell
    # already has an equal neighbor. Absolute values identify colors.
    table = {(): 1}
    for r, c in product(range(h), range(w)):
        near = []
        if c:
            near.append(0)                 # left
        if r:
            near.append(w-1)               # up
            if c:
                near.append(w)             # upper left
            if c+1 < w:
                near.append(w-2)           # upper right
        new = defaultdict(int)
        for old, ways in table.items():
            k = max(map(abs, old), default=0)
            for z in range(1, min(k+1, q)+1):
                hits = [j for j in near if abs(old[j]) == z]
                if len(hits) > 1 or hits and old[hits[0]] < 0:
                    continue
                cells = [z, *old]
                if hits:
                    cells[0] *= -1
                    cells[1+hits[0]] *= -1
                names = {}
                key = []
                for v in cells[:w+1]:
                    label = names.setdefault(abs(v), len(names)+1)
                    key.append(label if v > 0 else -label)
                new[tuple(key)] += ways * (q-k if z == k+1 else 1)
        table = new
    return sum(table.values())


def below_threshold(width, height, threshold=Fraction(1, 10**9)):
    """Finite general algorithm. For the large example use the faster proof below."""
    if not 0 < threshold < 1 or min(width, height) < 1:
        raise ValueError('invalid arguments')
    threshold = Fraction(threshold)
    triples = 0
    for r, c in product(range(height), range(width)):
        d = ((1 + (r > 0) + (r+1 < height)) *
             (1 + (c > 0) + (c+1 < width)) - 1)
        triples += d*(d-1)//2
    # If q^2 >= triples/(1-threshold), the union bound excludes q.
    lim = triples / (1-threshold)
    last = isqrt(max(0, (lim.numerator-1)//lim.denominator))
    for q in range(1, last+1):
        if Fraction(count(width, height, q), q**(width*height)) < threshold:
            yield q


def strip_bounds(q, height):
    """8 columns. Return a count for the first strip and a bound per later strip."""
    @lru_cache(None)
    def go(left, prev, already, first):
        if left == 0:
            return 1
        # Future choices may be permuted, since the top colors are
        # minimized over all lists of at least the guaranteed size.
        scores = [0]*q
        for col in product(range(q), repeat=height):
            previous = list(already)
            occupied = [0]*height
            for i, color in enumerate(col):
                if i and color == col[i-1]:
                    occupied[i] += 1
                    occupied[i-1] += 1
                for j in range(max(0, i-1), min(height, i+2)):
                    if color == prev[j]:
                        previous[j] += 1
                        occupied[i] += 1
            if max(previous + occupied) > 1:
                continue
            names = {}
            key = tuple(names.setdefault(v, len(names)) for v in col)
            scores[col[0]] += go(left-1, key, tuple(occupied), first)
        m = q if first else q - (2 if left in (1, 8) else 3)
        return sum(sorted(scores)[:m])
    return tuple(go(8, (-1,)*height, (0,)*height, first) for first in (True,False))


def brute(w, h, q):
    """Independent check on small boards, using all eight neighbors literally."""
    neighbors = [[j for j in range(w*h)
                  if max(abs(i//w-j//w), abs(i%w-j%w)) == 1] for i in range(w*h)]
    return sum(all(sum(c[i] == c[j] for j in nb) < 2
                   for i, nb in enumerate(neighbors))
               for c in product(range(q), repeat=w*h))


def verify(path):
    lines = [tuple(map(int,line.split())) for line in Path(path).read_text().splitlines()]
    expected = [
        (6, 6, 4, 781301238794304),
        (8, 8, 1, 0),
        (8, 8, 2, 0),
        (8, 8, 3, 24744),
        (8, 8, 4, 8784197795627124418672056),
        (8, 8, 5, 824862890686496064804687949689252360),
    ]
    assert lines == expected
    for dims in [(1,4,3), (2,3,4), (3,3,3), (4,3,2)]:
        assert brute(*dims) == count(*dims)
    assert count(6,6,4) == expected[0][3]
    for w,h,q,n in lines:
        p = Fraction(n,q**(w*h))
        print(w,h,q,'exact',p,'approx',float(p))
        if w == 8:
            assert (10**9*n < q**64) == (q <= 4)
    for q in range(6,13):
        h = 4 if q == 6 else 2
        first, later = strip_bounds(q,h)
        n = first * later**(8//h-1)
        assert 10**9*n > q**64
        print('colors',q,'strip height',h,'first',first,'later',later,
              'lower bound approx',float(Fraction(n,q**64)))
    bound = Fraction(12**7 * 11**7 * 10**7 * 9**42, 13**63)
    assert 10**9 * bound > 1
    print('13 and up, lower bound approx',float(bound))
    print('Largest palette below one in a billion: 4')


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('run without -O so checks are active')
    if len(sys.argv) == 5 and sys.argv[1] == '--count':
        print(count(*map(int,sys.argv[2:])))
    elif len(sys.argv) == 2:
        verify(sys.argv[1])
    else:
        raise SystemExit('python3 check.py counts.txt  OR  python3 check.py --count W H Q')
