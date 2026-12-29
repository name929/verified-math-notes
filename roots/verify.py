"""Run from this directory using Python 3.9+ and a C++17 compiler."""
from collections import Counter
from math import factorial
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory

from sturm import roots


def build_and_run(source, folder):
    exe = str(Path(folder) / "count")
    subprocess.run(["g++", "-std=c++17", "-O3", source, "-o", exe], check=True)
    result = subprocess.run([exe], check=True, capture_output=True, text=True)
    return result.stdout.splitlines(), result.stderr.splitlines()


def main():
    with TemporaryDirectory() as folder:
        candidates, report = build_and_run("bounds.cpp", folder)
    hist = Counter()
    for line in report:
        n, bound, count = map(int, line.split())
        hist[n, bound] += count
    print("Upper bounds by reversal class:", sorted(hist.items()), flush=True)
    sizes = {11: 4, 12: 5}
    for n, target in sizes.items():
        assert sum(c for (m, _), c in hist.items() if n == m) == factorial(n)//2
        assert max(b for (m, b) in hist if n == m) == target
    assert len(set(candidates)) == len(candidates)
    exact = Counter()
    for line in candidates:
        # C++ uses ascending order. Reversing it preserves the root count.
        p = [ord(c)-96 for c in line]
        n = len(p)
        assert p[0] > p[-1] and sorted(p) == list(range(1, n+1))
        exact[n, roots(p)] += 2
    for n, target in sizes.items():
        assert sum(c for (m, _), c in exact.items() if n == m) == 2*hist[n, target]
        assert max(b for (m, b) in exact if n == m) == target
    print("Exact counts among survivors, both orientations:", sorted(exact.items()))
    print("Maximizers:", [(n, exact[n, t]) for n, t in sizes.items()])
    assert exact[11,4] == 168984 and exact[12,5] == 24718
    assert roots([1,4,5,11,10,6,7,3,8,9,2]) == 4
    assert roots([1,6,10,5,8,9,4,11,3,7,12,2]) == 5
    if "--cross" in sys.argv:
        from cross import cross
        cross()


if __name__ == "__main__":
    main()
