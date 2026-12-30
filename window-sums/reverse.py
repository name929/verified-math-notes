"""Independent right-to-left reverse search for records.txt. Python 3.10+.

We store the small digits as bytes. The algorithm uses neither the forward
classifier nor the left-to-right enumeration. No prescribed depth is needed.
"""
from itertools import product
from pathlib import Path
from time import perf_counter


def pair_inputs(target, b):
    # Fast specialization for two digits. The final residue decides if the
    # next sum has one digit or starts with a carry of 1.
    possible = b if len(target) >= 2 and target[-2] == 1 else target[-1]+1
    for end in range(possible):
        rev = [end]
        i = len(target)
        while i:
            i -= 1
            a = target[i] - rev[-1]
            if a < 0:
                if i == 0 or target[i-1] != 1:
                    break
                i -= 1
                a += b
            rev.append(a)
        else:
            if rev[-1]:
                yield bytes(reversed(rev))


def digits(number, b):
    out = []
    while number:
        number, digit = divmod(number, b)
        out.append(digit)
    return bytes(reversed(out)) or bytes([0])


def wider_inputs(target, b, m, codes):
    for tail in product(range(b), repeat=m-1):
        # In reversed order, the last m-1 entries are known digits of
        # the next window. Its missing digit is determined modulo b.
        rev = list(tail)
        i = len(target)
        while i:
            known = sum(rev[1-m:])
            a = (target[i-1] - known) % b
            code = codes[a + known]
            if i < len(code) or target[i-len(code):i] != code:
                break
            i -= len(code)
            rev.append(a)
        else:
            if rev[-1]:
                yield bytes(reversed(rev))


def audit(b, m):
    if not (2 <= b <= 256 and 2 <= m):
        raise ValueError("digits must fit in bytes and width must be at least two")
    codes = [digits(value, b) for value in range((b-1)*m+1)]
    level = [digits(n, b) for n in range(1, b**(m-1))]
    count = longest = depth = 0
    best = None
    # Each terminating word has a unique distance and a unique successor.
    # Thus no history of previously visited words is needed.
    while level:
        next_level = []
        least = None
        for w in level:
            if len(w) >= 3 and not any(w[1:-1]):
                if len(w) >= m+2:
                    continue
            else:
                count += 1
                longest = max(longest, len(w))
                key = (len(w), w)
                if least is None or key < least:
                    least = key
            if m == 2:
                next_level.extend(pair_inputs(w, b))
            else:
                next_level.extend(wider_inputs(w, b, m, codes))
        if least is not None:
            best = depth, least[1]
        level = next_level
        depth += 1
    distance, first = best
    # Independently apply all windows to the smallest maximizer.
    word = first
    for _ in range(distance):
        assert len(word) >= m
        word = b''.join(codes[sum(word[i:i+m])] for i in range(len(word)-m+1))
    assert 0 < len(word) < m and word[0] != 0
    return count, longest, distance, first


def main():
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    start = perf_counter()
    table = Path(__file__).with_name('records.txt').read_text(encoding='ascii')
    checked = set()
    for row in table.splitlines()[1:]:
        bs, ms, ns, ls, ts, digits_csv = row.split()
        b, m = int(bs), int(ms)
        assert (b, m) not in checked
        expected = int(ns), int(ls), int(ts), bytes(map(int, digits_csv.split(',')))
        actual = audit(b, m)
        assert actual == expected, (b, m, actual, expected)
        checked.add((b, m))
        print("checked", row, flush=True)
    assert {(b, 2) for b in range(2, 21)} <= checked
    print(f"{len(checked)} records verified in {perf_counter() - start:.2f} s.")


if __name__ == '__main__':
    main()
