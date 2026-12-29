"""Determine all positive states on directed cycles for bounds 11 to 13."""
from collections import deque
from math import prod


def digit_product(x):
    return prod(map(int, str(x)))


def search(m):
    # D is the first d for which no d+1 digit integer can increase.
    d = 1
    while m*9**d >= 10**d:
        d += 1
    ceiling = m*9**d
    assert ceiling < 10**d
    products = {1}
    for _ in range(d):
        products = {p*j for p in products for j in range(1, 10) if (p*j) % 10}
    states = {p*j for p in products for j in range(1, m+1)
              if p*j <= ceiling and "0" not in str(p*j)}
    initial = len(states)
    forward = {}
    back = {x: [] for x in states}
    for x in states:
        p = digit_product(x)
        forward[x] = [(t, p*t) for t in range(1, m+1) if p*t in states]
        for _, y in forward[x]:
            back[y].append(x)
    # Removing a source or sink can never delete a cycle.
    indegree = {x: len(back[x]) for x in states}
    outdegree = {x: len(forward[x]) for x in states}
    queue = deque(x for x in states if not forward[x] or not back[x])
    while queue:
        x = queue.popleft()
        if x not in states:
            continue
        states.remove(x)
        for _, y in forward[x]:
            indegree[y] -= 1
            if indegree[y] == 0:
                queue.append(y)
        for y in back[x]:
            outdegree[y] -= 1
            if outdegree[y] == 0:
                queue.append(y)
    # Breadth-first search using nonempty paths. Record a shortest witness.
    cycles = {}
    for x in sorted(states):
        queue = deque([(x, ())])
        seen = {x}
        while queue and x not in cycles:
            y, word = queue.popleft()
            for t, z in forward[y]:
                if z == x:
                    cycles[x] = word + (t,)
                    break
                if z in states and z not in seen:
                    seen.add(z)
                    queue.append((z, word + (t,)))
    for x, word in cycles.items():
        y = x
        for t in word:
            y = digit_product(y)*t
        assert y == x
    print(m, d, initial, len(states), len(cycles), max(cycles), cycles[max(cycles)])
    return set(cycles)


def alternate(m):
    # Independent superset. For d>=47, m*9^d < 10^(d-1).
    assert m * 9**47 < 10**46
    limit = 10**46
    numbers = {1}
    for p in (2, 3, 5, 7):
        for v in tuple(numbers):
            while p*v < limit and (p*v) % 10:
                v *= p
                numbers.add(v)
    states = {v*t for v in numbers for t in range(1, m+1)
              if v*t < limit and '0' not in str(v*t)}
    transitions = {i: prod(int(a) for a in str(i)) for i in states}
    initial = len(states)
    while True:
        outputs = {k*t for k in {transitions[x] for x in states} for t in range(1, m+1)}
        smaller = {x for x in states & outputs
                   if any(transitions[x]*t in states for t in range(1, m+1))}
        if smaller == states:
            break
        states = smaller
    # Warshall transitive closure. No length-zero paths in the initial relation.
    rows = sorted(states)
    bit = {x: 1 << i for i, x in enumerate(rows)}
    reach = [sum(bit.get(transitions[x]*t, 0) for t in range(1, m+1)) for x in rows]
    for k in range(len(rows)):
        for j in range(len(rows)):
            if reach[j] >> k & 1:
                reach[j] |= reach[k]
    result = {x for i, x in enumerate(rows) if reach[i] >> i & 1}
    print("Cross-check:", m, initial, len(states), len(result), max(result))
    return result


if __name__ == "__main__":
    print("m D candidates core returning maximum multipliers")
    for m in (11, 12, 13):
        primary = search(m)
        secondary = alternate(m)
        assert primary == secondary
    print("All three sets match.")
