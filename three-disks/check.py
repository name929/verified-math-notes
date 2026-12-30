"""Exact geometric checks. Run with Python 3, no dependencies."""

from collections import Counter
from itertools import combinations, product


def area(centers, w, h):
    xs, ys = zip(*centers)
    return max(0, w - max(xs) + min(xs)) * max(0, h - max(ys) + min(ys))


def check_rectangle(centers, w, h):
    # Unit grid cells tile rectangles with integral vertices modulo their edges.
    cells = Counter((a+i, b+j) for a, b in centers
                    for i in range(w) for j in range(h))
    counts = Counter(cells.values())
    pairs = sum(area(pair, w, h) for pair in combinations(centers, 2))
    triple = area(centers, w, h)
    assert counts[2] == pairs - 3*triple
    assert counts[1] == 3*w*h - 2*pairs + 3*triple
    delta = counts[1] - counts[2]
    assert delta == 3*(w*h - pairs + 2*triple) and delta >= 0

    # A non-axis direction has a point as a supporting chord at a corner.
    xs, ys = zip(*centers)
    equality = (len(set(centers)) < 3 or
                (max(xs) == min(xs) and max(ys) - min(ys) <= h) or
                (max(ys) == min(ys) and max(xs) - min(xs) <= w))
    assert (delta == 0) == equality


def shift(shape, center):
    a, b = center
    return {(a+x, b+y) for x, y in shape}


def check_lattice(centers, shape):
    # Lattice version of the injection. Test a ray at integer steps only.
    # Convexity still forbids integer hits in both directions from x outside A.
    a, b, c = centers
    if b == c:
        return
    A, B, C = (shift(shape, v) for v in centers)
    dx, dy = c[0] - b[0], c[1] - b[1]
    negative_half = {(a[0] + i*dx, a[1] + i*dy)
                     for a in A for i in range(13)}
    # All source and target lattice points are in [-6,6]^2.
    # A nonzero displacement has an integer component of magnitude at least 1.
    images = set()
    for x, y in (B & C) - A:
        v = b if (x, y) in negative_half else c
        image = (a[0] + v[0] - x, a[1] + v[1] - y)
        assert image in A and image not in B and image not in C
        assert image not in images
        images.add(image)


def main():
    grid = list(product(range(-3, 4), repeat=2))
    shapes = [{(x, y) for x, y in grid if x*x + y*y <= 9},
              {(x, y) for x, y in grid if abs(x) + abs(y) <= 3},
              {(x, y) for x, y in grid if abs(x-y) <= 2}]
    for b, c in product(grid, repeat=2):
        centers = ((0, 0), b, c)
        for w, h in [(1, 1), (2, 3), (4, 2), (6, 6)]:
            check_rectangle(centers, w, h)
        for shape in shapes:
            check_lattice(centers, shape)
    print(f"OK: {4*len(grid)**2} rectangle cases, "
          f"{len(shapes)*len(grid)*(len(grid)-1)} lattice injections")


if __name__ == "__main__":
    main()
