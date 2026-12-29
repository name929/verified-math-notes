"""Three finite witnesses for MathPages Wanted List problem 4. No dependencies."""
from pathlib import Path
from itertools import permutations, combinations
from functools import reduce

HERE = Path(__file__).resolve().parent
E = '12345'
S5 = {''.join(p) for p in permutations(E)}
A5 = {p for p in S5 if sum(a > b for a, b in combinations(p, 2)) % 2 == 0}


def mul(a, b):
    """One-line notation. Apply b first, then a."""
    return ''.join(a[int(x)-1] for x in b)


def inv(p):
    return ''.join(str(p.index(x)+1) for x in E)


def direct(row, backward=False):
    # Evaluate every product separately, from the defining equation.
    products = tuple(reduce(mul, row[i:] + row[:i]) for i in range(len(row)))
    return products[::-1] if backward else products


# Independent representation. Each tuple stores the images of 0,...,4.
def vector(row):
    return tuple(tuple(int(x)-1 for x in p) for p in row)


def step(row, backward=False):
    """Apply the first product point by point, then use successive conjugations."""
    def first(y):
        for p in reversed(row):
            y = p[y]
        return y
    start = w = tuple(first(i) for i in range(5))
    out = []
    for a in row:
        out.append(w)
        w = tuple(a.index(w[a[i]]) for i in range(5))
    assert w == start
    return tuple(reversed(out)) if backward else tuple(out)


def check(name, group, reverse, block, repeat_at, relation):
    row = tuple((HERE / (name + '.txt')).read_text().split())
    assert len(row) == len(group) and set(row) == group
    other = vector(row)
    rows = []
    for t in range(repeat_at + 1):
        assert vector(row) == other
        assert any(x != E for x in row)
        if t < repeat_at:
            assert row not in rows
        rows.append(row)
        if t != repeat_at:
            row, other = direct(row, reverse), step(other, reverse)
    assert rows[4] == rows[repeat_at]
    assert rows[4] == tuple(block.split()) * (len(row) // len(block.split()))
    t, shift, h = relation
    assert h in S5 and {mul(inv(h), mul(x, h)) for x in group} == group
    for j, x in enumerate(rows[4]):
        assert rows[t][(j+shift) % len(row)] == mul(inv(h), mul(x, h))
    print(name, 'verified. First repeated indexed row:', repeat_at, '= row 4')


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Keep Python assertions enabled.')
    check('a5', A5, False, '25413 23451 25413 35214 35421', 64, (8, 2, '51342'))
    check('s5', S5, False, '13425 13425 15243 25341 14352 15243', 16, (6, 0, '41523'))
    check('a5-backward', A5, True, '15243 25341 14352 15243 13425 13425', 16, (6, 5, '41523'))
