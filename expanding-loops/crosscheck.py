"""Rebuild the certificate from just the 24 proposed minima, without verify.py."""
from collections import Counter
from pathlib import Path

CANDIDATES = """3871 7777 9911 9921 9922 9931 9933 9941 9951 9955 9961 9966
9971 9977 9981 9988 9999 66642 66651 66661 66666 66678 66681 66691""".split()
DIGITS = "0123456789"


def advance(word):
    out = []
    for a, b in zip(word, word[1:]):
        s = ord(a) + ord(b) - 96
        if s >= 10:
            out.append("1")
        out.append(DIGITS[s % 10])
    return "".join(out) or "0"


def discover_period(seed):
    v = seed
    for p in range(1, 100):
        v = advance(v)[:31]
        if len(v) > len(seed) and v.startswith(seed):
            return p
    raise AssertionError(seed)


def trajectory(s):
    """Return 0 for growth, and the cycle length for a bounded trajectory."""
    path = {}
    truncated = False
    while s not in path:
        if s in known:
            outcome = known[s]
            break
        if s[:4] in seeds or s[:5] in seeds:
            outcome = 0
            break
        path[s] = len(path)
        s = advance(s)
        truncated |= len(s) > 31
        s = s[:31]
    else:
        outcome = len(path) - path[s]
        assert outcome in (1, 2, 3)
        assert (s == "0") == (outcome == 1)
    assert not truncated or outcome == 0
    for w in path:
        known[w] = outcome
    return outcome


def rebuild(seed, p):
    v = seed
    shortest = {}
    for t in range(500):
        if len(v) >= 19 and t % p not in shortest:
            for k in range(2, 20):
                if trajectory(v[:k]) == 0:
                    shortest[t % p] = v[:k]
                    break
            else:
                raise AssertionError((seed, v))
        if len(shortest) == p:
            return tuple(shortest[i] for i in range(p))
        v = advance(v)[:31]
    raise AssertionError(seed)


def rotate(row):
    k = min(range(len(row)), key=lambda i: int(row[i]))
    return row[k:] + row[:k]


def sweep():
    pool = ['']
    total = Counter()
    for length in range(1, 20):
        survivors = []
        for root in pool:
            for d in (DIGITS if root else DIGITS[1:]):
                v = root + d
                kind = trajectory(v)
                if kind:
                    survivors.append(v)
                    if any(c != '0' for c in v[1:-1]):
                        total[kind] += 1
        pool = survivors
    assert set(pool) == {a + '0'*17 + b for a in DIGITS[1:] for b in DIGITS}
    assert total == {1: 33032, 2: 733, 3: 222}


known = {}
seeds = set(CANDIDATES)
if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled.")
    periods = {seed: discover_period(seed) for seed in CANDIDATES}
    assert len(periods) == 24 and sum(periods.values()) == 160
    sweep()
    actual = {rotate(rebuild(s, p)) for s, p in periods.items()}
    rows = Path(__file__).with_name("heads.txt").read_text(encoding="ascii").splitlines()
    assert len(actual) == 24
    assert actual == {rotate(tuple(line.split()[1:])) for line in rows}
    print("Rebuilt all 24 cycles and 160 shortest prefixes using a 31-digit cutoff.")
