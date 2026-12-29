"""Exact counts and independent checks for MathOverflow question 104426.

Run with Python 3.9+ and no arguments for the checks, or give n values
as positional arguments to print their counts and exact ratios.
"""
from fractions import Fraction
from itertools import combinations
from math import comb
import sys


def joint(n, j, k):
    """Count h-subsets meeting both barriers of slopes j and k."""
    N, h = n*n + 1, n + 1
    prev = [1]*(N+1)
    for i in range(1, h+1):
        low = i*j + 1 if i <= n else 1
        high = N - (h+1-i)*k if i >= 2 else N
        if low > high:
            return 0
        prefix = 0
        current = [0]*low
        for x in range(low, high+1):
            prefix += prev[x-1]
            current.append(prefix)
        prev = current + [prefix]*(N-high)
    return prev[N]


def count(n):
    if n < 1:
        raise ValueError("n must be positive")
    return sum(joint(n, j, n+1-j) - joint(n, j+1, n+1-j)
               for j in range(1, n+1))


def raw(n, C, j):
    """Use all three inequalities in the question, before simplification."""
    return (j < C[0] < (j-1)*n + 1 and
            all(i*j < C[i-1] < (j-1)*n + i + (i-2)*(n-j)
                for i in range(2, n+1)) and
            n*j+1 < C[n] < (j-1)*n+n+1+(n-1)*(n-j))


def direct(n):
    N, h = n*n+1, n+1
    total = 0
    for C in combinations(range(1, N+1), h):
        valid = [j for j in range(1, n+1) if raw(n, C, j)]
        left = min((C[i-1]-1)//i for i in range(1, n+1))
        right = min((N-C[h-i])//i for i in range(1, n+1))
        assert valid == list(range(h-right, left+1))
        total += bool(valid)
    return total


def main_term(n):
    return Fraction(1, 2) - Fraction(2*n*n-1, n*(n*n+1))


def error_bound(n):
    assert n >= 12
    r, N = (n+1)//2-1, n*n+1
    return 2*n*comb(n+1, r)*Fraction(2*n, N)**r


def check(n):
    N, h = n*n+1, n+1
    B = comb(N, h)
    value = count(n)
    if n <= 5:
        assert value == direct(n)
    if n >= 12:
        assert abs(Fraction(value, B)-main_term(n)) <= error_bound(n)
        d = Fraction(0)
        for c in (1, 2):
            for j in range(c+1, n):
                k = n+c-j
                base = B - (j+k)*comb(N-1, h-1) + j*k*comb(N-2, h-2)
                excess = joint(n, j, k) - base - Fraction(comb(n*j,h)+comb(n*k,h), n)
                assert excess >= 0 and excess.denominator == 1
                if c == 1:
                    assert excess == (n-1)**2 * (j-1)*(k-1)
                d += excess if c == 1 else -excess
        assert value-B*main_term(n) == d + Fraction(2*comb(2*n,h), n)
    print(n, value)


if __name__ == "__main__":
    if len(sys.argv) == 1:
        for n in list(range(1, 21)) + [25, 36, 52]:
            check(n)
        print("All checks passed.")
    else:
        for n in map(int, sys.argv[1:]):
            value = count(n)
            print(n, value, Fraction(value, comb(n*n+1,n+1)))
