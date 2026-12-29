"""Cyclic dinner assignments. Python 3.9+, standard library only.

Run python table.py to check sample sizes, or python table.py N for a seating.
Meal labels in the output start at 1.
"""
from itertools import combinations, product
from collections import defaultdict, Counter
from sys import argv


def capacity(m):
    if m < 3:
        raise ValueError("This capacity applies to m >= 3")
    return m*m*(m+1)//2 - (m if m % 2 == 0 else 0)


def minimum(n):
    if n < 3:
        raise ValueError("The table must have at least three guests")
    m = 3
    while capacity(m) < n:
        m += 1
    return m


def euler(adj, start):
    # Consume the directed multigraph by Hierholzer's algorithm.
    path, out = [start], []
    while path:
        v = path[-1]
        if adj[v]:
            path.append(adj[v].pop())
        else:
            out.append(path.pop())
    out.reverse()
    assert out[0] == out[-1] and not any(adj.values())
    return out[:-1]


def arrange(n):
    m = minimum(n)
    if n < 6:
        return {3:[1,2,3], 4:[1,1,2,3], 5:[1,2,3,1,2]}[n]
    labels = range(1,m+1)
    pairs = list(combinations(labels,2))
    graph = {a:set() for a in labels}
    for a,b in pairs:
        if m % 2 == 0 and a % 2 == 1 and b == a+1:
            continue
        graph[a].add(b)
        graph[b].add(a)
    # Remove an undirected edge at both ends when traversed.
    stack, tour = [1], []
    while stack:
        a = stack[-1]
        if graph[a]:
            b = graph[a].pop()
            graph[b].remove(a)
            stack.append(b)
        else:
            tour.append(stack.pop())
    assert tour[0] == tour[-1] and not any(graph.values())
    base = [a for a in tour[:-1] for _ in range(2)]
    edges = defaultdict(list)
    def add(word):
        q = len(word)
        for i,b in enumerate(word):
            edges[word[i-1], b].append((b, word[(i+1) % q]))
    add(base)
    gap = n - len(base)
    assert gap >= 0
    for a,b,c in combinations(labels,3):
        if gap < 3:
            break
        if not any(x in edges for x in [(a,b),(b,c),(c,a)]):
            assert any(x in edges for x in [(a,c),(c,b),(b,a)])
            b,c = c,b
        add([a,b,c])
        gap -= 3
    else:
        for a,b in pairs:
            if gap < 2:
                break
            assert (a,b) in edges or (b,a) in edges
            add([a,b])
            gap -= 2
    assert 0 <= gap <= m
    for a in range(1,gap+1):
        add([a])
    circuit = euler(edges,(1,1))
    return [a for a,b in circuit]


def signatures(word):
    return [(center, tuple(sorted((word[i-1], word[(i+1) % len(word)]))))
            for i,center in enumerate(word)]


def check(n):
    m = minimum(n)
    word = arrange(n)
    observed = set(signatures(word))
    assert len(word) == len(observed) == n
    assert set(word) == set(range(1,m+1))
    if n == capacity(m):
        assert len(set(Counter(word).values())) == 1
        universe = {(b,(a,c)) for a in range(1,m+1) for b in range(1,m+1)
                    for c in range(a,m+1)}
        missing = universe-observed
        expected = set() if m%2 else {(b,(a,a+1)) for a in range(1,m,2)
                                     for b in [a,a+1]}
        assert missing == expected
    return word


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Please run without -O")
    if len(argv) > 1:
        n = int(argv[1])
        print("minimum meals",minimum(n))
        print(*check(n))
    else:
        for n in range(3,13):
            assert all(len(set(signatures(w)))<n for w in product((1,2),repeat=n))
        sizes = set(range(3,501))
        for m in range(3,21):
            sizes.update([capacity(m)-1,capacity(m),capacity(m)+1])
        for n in sorted(sizes):
            check(n)
        print("Verified",len(sizes),"cyclic assignments, largest size",max(sizes))
        print("Binary words checked exhaustively for 3 <= n <= 12.")
        for n in (18,36,40):
            print(n,minimum(n),''.join(map(str,check(n))))
