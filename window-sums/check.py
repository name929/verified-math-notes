"""Cross-check small graphs by indegree peeling, and test the window bounds."""
from itertools import product
from collections import Counter, deque
from dynamics import Rule
from terminate import terminating, predecessors


def raw_step(w, b, m):
    out = []
    for i in range(len(w)-m+1):
        s = sum(w[i:i+m])
        digits = [s % b]
        while s >= b:
            s //= b
            digits.append(s % b)
        out.extend(reversed(digits))
    return tuple(out) or (0,)


def no_run(w, m):
    return all(any(w[i:i+m]) for i in range(len(w)-m+1))


def weight(w, b):
    return sum(b-1+x for x in w)


def peel(b, m):
    """Build by layers. Prune only after a minimal heavy head or m zeroes."""
    limit = 2*(b-1)*(2*m*(b-1)+m-1)
    current = [(d,) for d in range(1, b)]
    edges, degree = {}, Counter()
    while current:
        layer = []
        for w in current:
            v = raw_step(w, b, m)
            while weight(v[:-1], b) > limit:
                v = v[:-1]
            edges[w] = v
            degree[v] += 1
            if weight(w, b) <= limit:
                layer += [w+(d,) for d in range(b) if any((w+(d,))[-m:]) or len(w)+1 < m]
        current = layer
    assert set(degree) <= edges.keys() | {(0,)}
    size = len(edges)
    queue = deque(w for w in edges if not degree[w])
    while queue:
        v = edges.pop(queue.popleft())
        degree[v] -= 1
        if v != (0,) and degree[v] == 0:
            queue.append(v)
    cycles = set()
    while edges:
        w = next(iter(edges))
        row = []
        while w in edges:
            row.append(w)
            w = edges.pop(w)
        assert w == row[0]
        i = row.index(min(row))
        cycles.add(tuple(row[i:] + row[:i]))
    return size, cycles


def check_graphs():
    data = [(2, 2, 42, {2:1}, {2:1}), (2, 3, 923, {1:2}, {1:2, 2:1}),
            (2, 4, 22192, {1:2}, {1:2, 3:1}), (2, 5, 514868, {}, {7:1}),
            (3, 2, 256543, {2:2}, {2:1, 4:1, 6:1})]
    for b, m, expected, regular, growing in data:
        r = Rule(b, m)
        size, c = r.census()
        assert size == expected
        assert Counter(map(len, c['periodic'])) == regular
        assert Counter(map(len, c['expanding'])) == growing
        for label, orbits in c.items():
            for orbit in orbits:
                assert r.classify(orbit[0]) == (label, orbit)
                for w, v in zip(orbit, orbit[1:] + orbit[:1]):
                    full = raw_step(w, b, m)
                    assert full[:len(v)] == v
                    if label == 'periodic':
                        assert full == v
                    else:
                        assert weight(w[:-1], b) <= r.H < weight(w, b) < weight(full, b)
        if b == 2 and m <= 4:
            assert peel(b, m) == (size, set(c['periodic'] + c['expanding']))
        print('graph', b, m, size, regular, growing, flush=True)


def check_green():
    cases = 0
    for m in range(2, 5):
        a = m-1
        for b in range(m+1, 11):
            c = b-1
            r = Rule(b, m)
            for j in (1, 2, 3):
                w = (a,) + (c,)*(j*m+1) + (c-a,)
                assert not any(predecessors(r, w))
                for left in range(len(w)):
                    for end in range(left+1, len(w)+1):
                        v = w[left:end]
                        if v != w:
                            p = next(predecessors(r, v))
                            assert raw_step(p, b, m) == v
                cases += 1
    r = Rule(2, 2)
    for j in range(2, 25):
        w = (1,) + (0,)*j + (1, 0)
        assert not any(predecessors(r, w))
        for left in range(len(w)):
            for end in range(left+1, len(w)+1):
                v = w[left:end]
                if v == w or not any(v):
                    continue
                v = v[v.index(1):]
                p = next(predecessors(r, v))
                assert raw_step(p, 2, 2) == v
        cases += 1
    assert raw_step((2,0,1,8,1,8,0), 10, 2) == (2,1,9,9,9,8)
    print(cases, 'minimal non-images checked')


def check_local():
    for b, m in [(2, 2), (2, 3), (2, 5), (2, 9), (3, 2), (3, 4), (4, 3)]:
        r = Rule(b, m)
        for s in range(1, m*(b-1)+1):
            assert m*weight(r.codes[s], b) >= m*(b-1) + s + m-1
        for n in range(2, min(m+5, 10)+1):
            for w in product(range(b), repeat=n):
                if not no_run(w, m):
                    continue
                if n >= m:
                    v = raw_step(w, b, m)
                    assert no_run(v, m)
                    assert 2*m*(b-1)*(weight(v, b)-weight(w, b)) >= (m-1)*(weight(w, b)-r.H)
                for u, endpoint in [(w+(0,)*(m-1), -1), ((0,)*(m-1)+w, 0)]:
                    if w[endpoint]:
                        v = raw_step(u, b, m)
                        assert v[endpoint] == w[endpoint]
                        assert weight(v, b) > weight(w, b) and no_run(v, m)
    for b, m in [(2, 2), (2, 3), (3, 2)]:
        r = Rule(b, m)
        small = terminating(r)
        for n in range(1, 8):
            for w in product(range(b), repeat=n):
                if not w[0] or (n >= 3 and not any(w[1:-1])):
                    continue
                assert (r.classify(w)[0] == 'zero') == (w in small)
    print('local inequalities and forward/reverse comparisons passed')


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    check_green()
    check_local()
    check_graphs()
