"""Star-convex polyominoes with a unique domino tiling, translation classes.

No non-standard Python packages are used. The generator 'shapes(n)' yields
sets of lower-left corners of the 2n cells. Orientations are distinguished.
"""
from argparse import ArgumentParser
from collections import deque
from itertools import product

STEP = ((1, 0), (0, 1), (-1, 0), (0, -1))


def parts(size, cap):
    if not size:
        yield ()
    else:
        for top in range(min(size, cap), 0, -1):
            for rest in parts(size - top, top):
                yield (top,) + rest


def diagrams(size):
    """Partition, height, width, black minus white starting with a black corner."""
    for p in parts(size, size):
        imbalance = sum((-1)**i for i, row in enumerate(p) if row % 2)
        yield p, len(p), p[0] if p else 0, imbalance


def cells(a, b, c, d):
    for y in range(-max(c[1], d[1]), max(a[1], b[1])):
        l, r, k = (b, a, y) if y >= 0 else (c, d, -1-y)
        x0 = -l[0][k] if k < l[1] else 0
        x1 = r[0][k] if k < r[1] else 0
        for x in range(x0, x1):
            yield x, y


def unique(board):
    """Peel forced dominoes. Return True exactly for one tiling."""
    edges = {u: {(u[0]+dx, u[1]+dy) for dx, dy in STEP} & board for u in board}
    queue = deque(u for u in board if len(edges[u]) == 1)
    while queue:
        u = queue.popleft()
        if u not in edges:
            continue
        if not edges[u]:
            return False
        v = next(iter(edges[u]))
        del edges[u]
        for w in edges.pop(v):
            if w != u:
                edges[w].remove(v)
                if len(edges[w]) == 1:
                    queue.append(w)
    return not edges


def shapes(n):
    if n < 1:
        raise ValueError('positive n required')
    size = 2*n
    choices = [list(diagrams(k)) for k in range(size+1)]
    for i in range(size+1):
        for j in range(size+1-i):
            for k in range(size+1-i-j):
                l = size-i-j-k
                if (not i and not k and j and l) or (not j and not l and i and k):
                    continue
                for a, b, c, d in product(choices[i], choices[j], choices[k], choices[l]):
                    if a[1] <= b[1] and d[1] <= c[1]:
                        continue
                    if a[2] <= d[2] and b[2] <= c[2]:
                        continue
                    if a[3] + c[3] != b[3] + d[3]:
                        continue
                    board = frozenset(cells(a, b, c, d))
                    if unique(board):
                        yield board


def normal(board):
    xmin = min(x for x, y in board)
    ymin = min(y for x, y in board)
    return tuple(sorted((x-xmin, y-ymin) for x, y in board))


def orbit(board):
    """Four rotations then four reflected rotations, translated to the axes."""
    for _ in range(2):
        for _ in range(4):
            yield normal(board)
            board = [(y, -x) for x, y in board]
        board = [(x, -y) for x, y in board]


def count(n):
    fixed = one_sided = free = 0
    for board in shapes(n):
        images = list(orbit(board))
        fixed += 1
        one_sided += images[0] == min(images[:4])
        free += images[0] == min(images)
    return fixed, one_sided, free


if __name__ == '__main__':
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('limit', type=int, nargs='?', default=8)
    args = parser.parse_args()
    print('n  fixed  one-sided  free')
    for n in range(1, args.limit+1):
        print(n, *count(n), flush=True)
