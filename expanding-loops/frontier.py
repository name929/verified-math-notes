"""Derive the expanding cycles without taking any candidate cycle list as input.

Python 3.10+ with assertions enabled. All calculations are exact.
"""
from collections import Counter
from itertools import pairwise
from pathlib import Path

DIGITS = '0123456789'
SUM = {(x, y): str(int(x) + int(y)) for x in DIGITS for y in DIGITS}
WIDTH = 19


def step(w):
    return ''.join(map(SUM.__getitem__, pairwise(w))) if len(w) > 1 else '0'


def bounded_certificate(w):
    # A repeat certifies boundedness. Exiting the window makes NO claim.
    seen = set()
    while len(w) <= WIDTH:
        if w in seen:
            return True
        seen.add(w)
        w = step(w)
    return False


def frontier():
    layer = {''}
    pending = set()
    for n in range(1, WIDTH + 1):
        children = (u + c for u in layer for c in (DIGITS if u else DIGITS[1:]))
        keep = set()
        for w in children:
            if bounded_certificate(w):
                keep.add(w)
            else:
                pending.add(w)
        print(n, len(keep), len(pending))
        layer = keep
    assert layer == {a + '0' * 17 + b for a in DIGITS[1:] for b in DIGITS}
    assert len(pending) == 319653
    return pending


def successor(w, pending):
    v = step(w)
    for k in range(1, min(len(v), WIDTH) + 1):
        if v[:k] in pending:
            return v[:k]
    raise ValueError("Missing successor for " + w)


def main():
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    pending = frontier()
    # The pending set is prefix-free by construction. The checks below
    # give every pending prefix a successor and certify positive growth
    # on every cycle. Failure of either test would halt the proof.
    nxt = {w: successor(w, pending) for w in pending}
    core = pending
    depth = 0
    while True:
        image = {nxt[w] for w in core}
        if image == core:
            break
        assert image < core
        core = image
        depth += 1
    assert depth == 165 and len(core) == 160
    print("Transient depth:", depth)
    sizes = Counter(map(len, core))
    assert sizes == {4: 40, 5: 74, 6: 30, 7: 15, 8: 1}
    print("Cyclic vertices by length:", dict(sorted(sizes.items())))
    unused = core.copy()
    count = 0
    edges = set()
    signatures = set()
    print("Minimum, period, total extra digits")
    while unused:
        start = min(unused, key=int)
        w = start
        extra = period = 0
        while w in unused:
            unused.remove(w)
            edges.add((w, nxt[w]))
            extra += len(step(w)) - len(nxt[w])
            w = nxt[w]
            period += 1
        assert start == w and extra > 0
        print(start, period, extra)
        count += 1
        # Truncating a prefix retains a prefix at each later step.
        v = start
        for _ in range(200):
            if len(v) >= 7 + period:
                break
            v = step(v)[:7 + period]
        for _ in range(period):
            assert len(v) >= 7
            signatures.add(v[:7])
            v = step(v)[:7 + period]
    # Only now compare the directed edges with the supplied certificate.
    rows = Path(__file__).with_name('heads.txt').read_text(encoding='ascii').splitlines()
    target = set()
    for line in rows:
        row = line.split()[1:]
        target.update(zip(row, row[1:] + row[:1]))
    assert edges == target
    assert count == 24 and len(signatures) == 160
    assert len({v[:6] for v in signatures}) == 154
    print(count, "cycles with", len(signatures), "distinct seven-digit phases")


if __name__ == '__main__':
    main()
