"""Small independent check using likelihood vectors and no state merging by labels."""
import csv
from fractions import Fraction
from functools import lru_cache
from itertools import combinations, permutations
from math import factorial
from pathlib import Path
import subprocess
import tempfile


def independent(k, n):
    rankings = list(permutations(range(k)))
    winners = [[order.index(a)<order.index(b) for order in rankings]
               for a,b in combinations(range(k), 2)]

    @lru_cache(None)
    def visit(weights, left):
        if not left:
            totals = [0] * k
            for order, w in zip(rankings, weights):
                totals[order[0]] += w
            return max(weights), max(totals)
        full = top = 0
        for pattern in winners:
            p = visit(tuple(w*(1+v) for w,v in zip(weights, pattern)),left-1)
            q = visit(tuple(w*(2-v) for w,v in zip(weights, pattern)),left-1)
            full = max(full,p[0]+q[0])
            top = max(top,p[1]+q[1])
        return full,top

    result = tuple(Fraction(v, factorial(k)*3**n) for v in visit((1,)*len(rankings),n))
    visit.cache_clear()
    return result


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError("Please run without -O")
    base = Path(__file__).resolve().parent
    with tempfile.TemporaryDirectory() as tmp:
        exe = str(Path(tmp) / 'rank')
        subprocess.run(['g++','-std=c++17','-O3',str(base / 'rank.cpp'),'-o',exe], check=True)
        with (base / 'tournaments.csv').open() as f:
            table = {(int(k),int(n)):(Fraction(a),Fraction(b))
                     for k,n,a,b,_ in list(csv.reader(f))[1:]}
        tested = 0
        for k,end in [(3,8),(4,6),(5,4)]:
            for n in range(end+1):
                p = subprocess.check_output([exe,str(k),str(n)],text=True).strip().split(',')
                v = (Fraction(p[2]),Fraction(p[3]))
                assert v == independent(k,n)
                if (k,n) in table:
                    assert table[k,n] == v
                tested += 1
        print("Exact agreement on both objectives for",tested,"small tournaments.")
