"""Independent integer-only certificate with five-digit windows.

Only the initial filtering and first three transitions use look-ahead.
"""
from functools import cache


def times(n):
    rev = 0
    scale = 1
    n, b = divmod(n, 10)
    while n:
        n, a = divmod(n, 10)
        term = a * b
        rev += scale * term
        scale *= 10 if term < 10 else 100
        b = a
    return rev


@cache
def hit(w):
    for t in range(24):
        if not w:
            break
        if '888' in str(w):
            return t
        if t < 23:
            w = times(w)
    return 24


def subwords(w):
    while w:
        num = w
        for power in (10, 100, 1000, 10000, 100000):
            if not num or num % 10 == 0:
                break
            yield w % power
            num //= 10
        w //= 10


def main():
    if not __debug__:
        raise RuntimeError('Use Python with assertions enabled.')
    alive = {x for x in range(1, 100000) if '0' not in str(x) and
             '111' not in str(x) and hit(x) > 23}
    assert len(alive) == 14966
    sizes = [len(alive)]
    for t in range(23):
        extra = {10*x + a for x in alive if x >= 10000 for a in range(1, 10)
                 if 10*(x % 10000) + a in alive}
        alive = {u for w in alive | extra if t >= 3 or hit(w) > 23 - t
                 for u in subwords(times(w))}
        sizes.append(len(alive))
    assert not alive
    print('Five-digit counts:', *sizes)
    order = '266 268 282 284 286 288 444 448 464 466 468 484 486 488 646 662 664 666 668 682 684 686 688 826 828 848 862 864 866 868 882 884 886 888'
    markers = set(map(int, order.split()))
    assert len(markers) == 34 and max(map(hit, markers)) == 13
    origin = 320000185495
    assert times(origin) == 600000840203645
    assert times(times(origin)) == 320000182420
    assert times(times(times(origin))) == 600000816880
    assert hit(origin) == 15
    for r in range(1, 25):
        x = int('32000018549' + '1'*r + '5')
        y = int('60000084020369' + '1'*(r-1) + '5')
        assert times(x) == y
        if r >= 2:
            assert times(y) == int('32000018549' + '1'*(r-2) + '5')
    print('All markers lead to 888. Delay identities checked.')


if __name__ == '__main__':
    main()
