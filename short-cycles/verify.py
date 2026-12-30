"""Exact prefix search for periods 1, 2, 3, independent of the case proof."""
from itertools import pairwise


def step(word, base):
    out = []
    for a, b in pairwise(word):
        if a + b >= base:
            out.extend((1, a + b - base))
        else:
            out.append(a + b)
    return tuple(out)


def scan(base, period):
    """Search all positive words of unrestricted length in this base."""
    frontier = {(d,) for d in range(1, base)}
    solutions = set()
    depth = 0
    while frontier:
        depth += 1
        following = set()
        for prefix in frontier:
            value = prefix
            possible = False
            for _ in range(period):
                if len(value) < 2 or value[0] + value[1] >= base:
                    possible = True
                value = step(value, base)
            if possible and prefix[:len(value)] == value:
                if prefix == value:
                    solutions.add(value)
                following.update(prefix + (d,) for d in range(base))
        frontier = following
    return solutions, depth


def predicted(base, period):
    h = base - 1
    if period == 1:
        return set()
    if period == 2:
        return {(h, h, m) for m in range(1, base)} | {
            (1, h - 1, 1, m - 1) for m in range(1, base)}
    if base == 5:
        return {(2, 3, 3, 1), (1, 0, 1, 1, 4), (1, 1, 2, 1, 0)}
    if h % 3:
        return set()
    c = h // 3
    return {(2*c, 2*c, 2*c, m) for m in range(c+1, base)} | {
        (1, c-1, 1, c-1, 1, m-c-1) for m in range(c+1, base)} | {
        (c, c, c, c, m-c) for m in range(c+1, base)}


def main():
    if not __debug__:
        raise RuntimeError("Use Python with assertions enabled.")
    for b in range(2, 13):
        results = []
        for k in (1, 2, 3):
            actual, depth = scan(b, k)
            assert actual == predicted(b, k)
            results.append((len(actual) // k, depth))
        print('base', b, '(cycles, depth)', *results, flush=True)


if __name__ == '__main__':
    main()
