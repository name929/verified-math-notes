"""Reverse search for all terminating words except those with only end digits."""
from itertools import product
from collections import deque
import sys
from dynamics import Rule


def hollow(w):
    return len(w) >= 3 and not any(w[1:-1])


def predecessors(rule, target):
    b, m = rule.b, rule.m
    # First m-1 digits are free, with no leading zero.
    for lead in range(1, b):
        for more in product(range(b), repeat=m-2):
            stack = [((lead,) + more, 0)]
            while stack:
                w, i = stack.pop()
                if i == len(target):
                    yield w
                    continue
                old = sum(w[-(m-1):])
                s = 0
                for j in range(i, len(target)):
                    if j > i and target[i] == 0:
                        break
                    s = b*s + target[j]
                    if s >= old+b:
                        break
                    if s >= old:
                        stack.append((w+(s-old,), j+1))


def terminating(rule):
    """Distance to first length < m, for all positive non-hollow starts."""
    b, m = rule.b, rule.m
    steps = {}
    queue = deque()
    for length in range(1, m):
        for d in range(1, b):
            for rest in product(range(b), repeat=length-1):
                w = (d,) + rest
                steps[w] = 0
                queue.append(w)
    while queue:
        target = queue.popleft()
        for w in predecessors(rule, target):
            if len(w) >= m+2 and hollow(w):
                continue
            assert rule.step(w) == target and w not in steps and len(w) <= rule.cap
            steps[w] = steps[target]+1
            queue.append(w)
    return {w:t for w, t in steps.items() if not hollow(w)}


def describe(rule):
    steps = terminating(rule)
    time = max(steps.values())
    first = min((w for w in steps if steps[w] == time), key=lambda w: (len(w), w))
    longest = max(map(len, steps))
    print(rule.b, rule.m, len(steps), longest, time, ','.join(map(str, first)), flush=True)


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    print('base width count length time smallest-maximizer')
    if len(sys.argv) > 1:
        describe(Rule(int(sys.argv[1]), int(sys.argv[2])))
    else:
        for base in range(2, 21):
            describe(Rule(base, 2))
        for base, width in ((2, 3), (2, 4), (2, 5), (3, 3), (4, 3), (5, 3)):
            describe(Rule(base, width))
