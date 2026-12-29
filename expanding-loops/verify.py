"""Finite certificate for the 24 expanding prefix cycles of A053392.

Run with Python 3.10+ and assertions enabled. No files are written.
"""
from collections import Counter
from functools import cache
from itertools import pairwise
from pathlib import Path

DIGITS = '0123456789'
SUM = {(a, b): str(int(a) + int(b)) for a in DIGITS for b in DIGITS}
MINIMA = [3871, 7777, 9911, 9921, 9922, 9931, 9933, 9941, 9951, 9955, 9961, 9966,
          9971, 9977, 9981, 9988, 9999, 66642, 66651, 66661, 66666, 66678, 66681, 66691]
SURVIVORS = [9, 90, 900, 6772, 13691, 7688, 2899, 1242, 574, 350, 264, 220,
             191, 167, 146, 126, 107, 90]


def step(s):
    return ''.join(map(SUM.__getitem__, pairwise(s))) if len(s) >= 2 else '0'


def read_cycles():
    lines = Path(__file__).with_name('heads.txt').read_text(encoding='ascii').splitlines()
    cycles = [row.split()[1:] for row in lines]
    words = [w for row in cycles for w in row]
    assert len(cycles) == 24 and len(set(words)) == len(words) == 160
    assert Counter(map(len, words)) == {4: 40, 5: 74, 6: 30, 7: 15, 8: 1}
    assert sorted(min(map(int, row)) for row in cycles) == MINIMA
    assert all(str(int(w)) == w and int(w) > 9 for w in words)
    assert all(not u.startswith(v) for u in words for v in words if u != v)
    # Positive total slack per circuit, no edge needs an unknown tail.
    for row in cycles:
        for a, b in zip(row, row[1:] + row[:1]):
            assert step(a).startswith(b)
        assert sum(len(step(w)) - len(w) for w in row) > 0
    return cycles


def bounded_cycles():
    # Recheck the conventional 2- and 3-cycles, used as stopping states.
    bounded = {}
    for start, p in [(str(i), 2) for i in range(991, 1000)] + [
            (str(i), 3) for i in range(33331, 33337)]:
        v = start
        for _ in range(p):
            assert v not in bounded
            bounded[v] = p
            v = step(v)
        assert v == start
    assert len(bounded) == 36
    return bounded


def verify_frontier(cycles):
    heads = {w for row in cycles for w in row}
    lengths = sorted({len(w) for w in heads})
    bounded = bounded_cycles()

    @cache
    def classify(s):
        if len(s) == 1:
            return 0, 0
        if s in bounded:
            return bounded[s], 0
        for k in lengths:
            if s[:k] in heads:
                return -1, 0
        t = step(s)
        kind, distance = classify(t[:20])
        # Discarded suffixes can certify only entry into a prefix cycle.
        assert len(t) <= 20 or kind == -1
        return kind, distance + 1

    for w in heads:
        for k in range(1, len(w)):
            assert classify(w[:k])[0] >= 0

    pool = ['']
    totals = Counter()
    visits = longest = 0
    print("length  candidates  survivors  max steps")
    for length, expected in enumerate(SURVIVORS, 1):
        next_pool = []
        tested = depth = 0
        for prefix in pool:
            for digit in (DIGITS if prefix else DIGITS[1:]):
                v = prefix + digit
                kind, dist = classify(v)
                tested += 1
                depth = max(depth, dist)
                if kind >= 0:
                    next_pool.append(v)
                    if v[1:-1].strip('0'):
                        totals[kind] += 1
        assert len(next_pool) == expected
        pool = next_pool
        visits += tested
        longest = max(longest, depth)
        print(f"{length:6} {tested:11} {len(pool):10} {depth:10}")
    assert visits == 354369
    assert set(pool) == {a + '0'*16 + b for a in DIGITS[1:] for b in DIGITS}
    assert totals == {0: 33032, 2: 733, 3: 222}
    print("tested", visits, "max steps", longest, "interior nonzero totals", dict(totals))


def distinguish(cycles):
    # Every truncated word here remains a prefix of the corresponding infinite phase.
    all_codes = []
    for row in cycles:
        for head in row:
            v = head
            for elapsed in range(128):
                if len(v) >= 60:
                    break
                v = step(v)
            else:
                raise AssertionError(head)
            # Align by moving to a multiple of the period.
            for _ in range((-elapsed) % len(row)):
                v = step(v)[:60]
            assert v.startswith(head) and len(v) >= 7
            all_codes.append(v[:7])
    assert len(set(all_codes)) == 160
    assert len({w[:6] for w in all_codes}) == 154
    print("distinct phase prefixes of lengths 6, 7:", 154, 160)


def main():
    if not __debug__:
        raise RuntimeError('Run with assertions enabled.')
    cycles = read_cycles()
    print("period distribution", dict(Counter(map(len, cycles))))
    verify_frontier(cycles)
    distinguish(cycles)
    # The two exact block identities used for the whole-term counterexample.
    for d, p, tail in [('9999', 2, '99999'), ('66666', 3, '666666')]:
        v = d
        for _ in range(p):
            v = step(v)
        assert v == tail
    print("All checks passed.")


if __name__ == '__main__':
    main()
