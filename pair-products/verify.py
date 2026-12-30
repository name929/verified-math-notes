"""Exact four-digit local certificate for the adjacent-product iteration."""
from itertools import pairwise, product

ALPHABET = '123456789'
DIGIT_PAIRS = {(a, b): str(int(a) * int(b)) for a, b in product('0' + ALPHABET, repeat=2)}


def step(s):
    return ''.join(map(DIGIT_PAIRS.__getitem__, pairwise(s))).lstrip('0') or '0'


def no_eights(s, horizon):
    for t in range(horizon + 1):
        if '888' in s:
            return False
        if s == '0' or t == horizon:
            return True
        s = step(s)


def factors(s):
    for part in s.split('0'):
        for i in range(len(part)):
            for k in range(1, min(4, len(part)-i) + 1):
                yield part[i:i+k]


def advance(pool, horizon):
    candidates = pool | {s + a for s in pool if len(s) == 4
                         for a in ALPHABET if s[1:] + a in pool}
    result = set()
    for w in candidates:
        if no_eights(w, horizon):
            result.update(factors(step(w)))
    return result


def check():
    if not __debug__:
        raise RuntimeError('Use Python with assertions enabled.')
    pool = {''.join(d) for k in range(1, 5) for d in product(ALPHABET, repeat=k)}
    pool = {s for s in pool if '111' not in s and no_eights(s, 23)}
    counts = []
    for t in range(24):
        print(t, len(pool), *(sum(len(s) == k for s in pool) for k in range(1, 5)))
        counts.append(len(pool))
        if t < 23:
            pool = advance(pool, 23 - t)
    assert not pool
    print('Window counts:', *counts)
    v = '3178'
    for _ in range(23):
        assert v != '0' and '888' not in v
        v = step(v)
    assert v == '0'
    for i in range(166):
        v = str(i)
        for _ in range(23):
            v = step(v)
        assert v == "0"
    assert step(step(step('166'))) == '888'
    print('Certificate verified. First divergent start 166. Sharp example 3178.')


if __name__ == '__main__':
    check()
