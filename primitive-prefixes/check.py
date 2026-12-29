"""Finite sanity checks. See README.md for the proof for every k >= 2."""
from itertools import pairwise


def step(s):
    return ''.join(str(int(a) + int(b)) for a, b in pairwise(s)) or '0'


def has_predecessor(word):
    # Try all possible leading digits, then all adjacent sums as one or two digits.
    states = [set() for _ in range(len(word) + 1)]
    states[0].update(range(1, 10))
    for i in range(len(word)):
        for a in states[i]:
            for b in range(10):
                u = str(a + b)
                if word.startswith(u, i):
                    states[i + len(u)].add(b)
    return bool(states[-1])


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError("Run with assertions enabled.")
    assert has_predecessor("161616")
    for k in range(2, 301):
        w = '16' * k + '1'
        assert not has_predecessor(w)
        v = w
        for j in range(9):
            if j:
                assert not v.startswith(w)
            v = step(v)
        assert v == '16' * (8*k - 13) and v.startswith(w) and v != w
    print('All 299 sample words have no predecessor and strictly extend after 9 steps.')
