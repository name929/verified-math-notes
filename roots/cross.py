"""Optional second pass. Requires SymPy."""
from collections import Counter
from tempfile import TemporaryDirectory
import sympy as sp
from verify import build_and_run


def cross():
    with TemporaryDirectory() as folder:
        unresolved, report = build_and_run("refine.cpp", folder)
    count = Counter()
    for line in report:
        if line.startswith("N "):
            n = int(line.split()[1].rstrip(","))
        if "exact survivors" in line:
            count[n] += int(line.split()[-1])
    x = sp.Symbol("x")
    hist = Counter()
    for line in unresolved:
        n, upper, *p = map(int, line.split())
        assert len(p) == n
        assert upper == {9:4, 10:5, 11:4, 12:5}[n]
        number = sum(k for _, k in sp.Poly.from_list(p, x).intervals())
        assert number <= upper
        hist[n, number] += 1
        if number == upper:
            count[n] += 1
    result = {n: 2*v for n, v in count.items()}
    print("Cross-check, unresolved classes by actual count:", sorted(hist.items()))
    print("Cross-check, maximizing permutations:", result)
    assert result == {9:448, 10:4, 11:168984, 12:24718}


if __name__ == "__main__":
    cross()
