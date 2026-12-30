"""Two independent finite checks for the general theorem in README.md."""
from itertools import product
from pathlib import Path

from star import shapes, count

STEPS = (1, -1, 1j, -1j)


def move_to_origin(region):
    shift = min(z.real for z in region) + 1j * min(z.imag for z in region)
    return frozenset(z-shift for z in region)


def all_fixed(prev):
    return {move_to_origin(b | {u+d}) for b in prev for u in b for d in STEPS
            if u+d not in b}


def has_kernel(region):
    # Intersect inward half-planes of every exposed edge.
    return all(max((z*rot).real for z in region if z-rot.conjugate() not in region)
               <= 1 + min((z*rot).real for z in region if z+rot.conjugate() not in region)
               for rot in STEPS)


def ways(region):
    if not region:
        return 1
    z = next(iter(region))
    return sum(ways(region-{z, z+d}) for d in STEPS if z+d in region)


def symmetries(region, reflect):
    return frozenset(move_to_origin({r*z for z in b})
                     for r in STEPS
                     for b in ((region, {u.conjugate() for u in region}) if reflect else (region,)))


def independent(stop):
    prev = {frozenset([0j])}
    for size in range(2, 2*stop+1):
        prev = all_fixed(prev)
        if size % 2:
            continue
        n = size // 2
        good = {r for r in prev if has_kernel(r) and ways(r) == 1}
        listed = [move_to_origin({complex(x, y) for x, y in r}) for r in shapes(n)]
        assert len(good) == len(listed) and set(listed) == good
        counts = [len({symmetries(r, flag) for r in good}) for flag in (False, True)]
        assert count(n) == (len(good), *counts)
        print(f'n={n}: checked {len(prev)} connected shapes, found {len(good)}')


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Run with assertions enabled.')
    independent(5)
    table = Path(__file__).with_name('counts.txt').read_text(encoding='ascii').splitlines()
    for row in table[1:9]:
        n, *values = map(int, row.split())
        assert count(n) == tuple(values)
    print('Counts through n=8 agree with the saved table.')
