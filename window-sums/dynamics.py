"""Window sums on arbitrary digit tuples. Use Python 3.10+ without -O."""
import argparse
from collections import Counter


class Rule:
    def __init__(self, base, width):
        if base < 2 or width < 2:
            raise ValueError("both parameters must be at least two")
        self.b = base
        self.m = width
        self.H = 2*(base-1)*(2*width*(base-1)+width-1)
        self.cap = (width-1)*(self.H+1)+self.H//(base-1)
        self.zero = (0,)
        self.codes = [self.digits(s) for s in range(width*(base-1)+1)]

    def digits(self, n):
        if n < 0:
            raise ValueError("negative input")
        parts = []
        while n:
            n, rem = divmod(n, self.b)
            parts.append(rem)
        return tuple(reversed(parts)) or (0,)

    def step(self, w):
        if len(w) < self.m:
            return self.zero
        s = sum(w[:self.m])
        out = list(self.codes[s])
        for i in range(self.m, len(w)):
            s += w[i]-w[i-self.m]
            out.extend(self.codes[s])
        return tuple(out)

    def trim(self, w):
        weight = zeros = 0
        for i, digit in enumerate(w):
            zeros = 0 if digit else zeros+1
            if zeros == self.m:
                return w
            weight += self.b-1+digit
            if weight > self.H:
                return w[:i+1]
        return w

    def classify(self, w):
        """Return the type and the cycle. Infinite limits are encoded by heads."""
        assert w == self.zero or (w and w[0] and all(0 <= d < self.b for d in w))
        seen, path = {}, []
        w = self.trim(w)
        while w not in seen:
            seen[w] = len(path)
            path.append(w)
            w = self.trim(self.step(w))
        cycle = tuple(path[seen[w]:])
        i = cycle.index(min(cycle))
        cycle = cycle[i:] + cycle[:i]
        if w == self.zero:
            return 'zero', cycle
        if (self.b-1)*len(w) + sum(w) > self.H:
            return 'expanding', cycle
        return 'periodic', cycle

    def states(self):
        """All clean bounded words and minimal heavy heads, without recursion."""
        stack = [((), 0, 0)]
        while stack:
            w, weight, zeros = stack.pop()
            if w:
                yield w
            if weight > self.H:
                continue
            for d in range(int(not w or zeros == self.m-1), self.b):
                stack.append((w+(d,), weight+self.b-1+d, 0 if d else zeros+1))

    def census(self):
        """Every vertex in the finite graph is visited once."""
        done = set()
        cycles = {'periodic': [], 'expanding': []}
        for w in self.states():
            if w in done:
                continue
            path, index = [], {}
            while w not in done and w != self.zero:
                if w in index:
                    cycle = tuple(path[index[w]:])
                    i = cycle.index(min(cycle))
                    kind = 'expanding' if (self.b-1)*len(w)+sum(w) > self.H else 'periodic'
                    cycles[kind].append(cycle[i:] + cycle[:i])
                    break
                index[w] = len(path)
                path.append(w)
                w = self.trim(self.step(w))
            done.update(path)
        return len(done), cycles


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('base', type=int)
    parser.add_argument('width', type=int)
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument('--start', type=int, help='nonnegative initial value in decimal')
    group.add_argument('--census', action='store_true', help='enumerate the full finite graph')
    args = parser.parse_args()
    rule = Rule(args.base, args.width)
    if args.census:
        size, cycles = rule.census()
        print('states', size)
        for label, orbits in cycles.items():
            print(label, dict(sorted(Counter(map(len, orbits)).items())))
    else:
        status, orbit = rule.classify(rule.digits(args.start))
        print(status, 'period', len(orbit))
        for row in orbit:
            print(*row)
