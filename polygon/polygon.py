"""Fourier checks for the cyclic side-difference inequality.

Python 3.9+ standard library only. These tests supplement the proof in README.md.
"""
from cmath import exp
from math import sin,cos,tan,pi,sqrt,isclose
from random import Random
from fractions import Fraction as Q


def same(a,b):
    assert isclose(a,b,rel_tol=3.e-9,abs_tol=3.e-9), (a,b)


def constant(n):
    t = pi/n
    return 1/(4*cos(t)*(cos(t) if n%2==0 else cos(t/2)**2))


def inspect(vertices):
    # Shoelace formula, ordinary lengths and cyclic length differences.
    n = len(vertices)
    t = pi/n
    z = list(vertices)
    if sum((u.conjugate()*v).imag for u,v in zip(z,z[1:]+z[:1])) < 0:
        z.reverse()
    area = sum((u.conjugate()*v).imag for u,v in zip(z,z[1:]+z[:1]))/2
    e = [v-u for u,v in zip(z,z[1:]+z[:1])]
    L = [abs(v) for v in e]
    S = sum(y*y for y in L)
    D = sum((a-b)**2 for a,b in zip(L,L[1:]+L[:1]))
    gap = S - 4*tan(t)*area
    assert gap >= D/(n-2) - 3.e-9
    if n==3:
        return gap,D
    # Independent discrete Fourier check.
    w = exp(2j*t)
    c = [sum(v*w**(-j*k) for j,v in enumerate(e))/n for k in range(n)]
    same(abs(c[0]),0)
    same(4*area,n*sum(abs(c[k])**2/tan(k*t) for k in range(1,n)))
    W = sum(abs(b-w*a)**2 for a,b in zip(e,e[1:]+e[:1]))
    same(W,4*n*sum(sin((k-1)*t)**2*abs(c[k])**2 for k in range(1,n)))
    assert W >= D - 3.e-9
    assert gap >= constant(n)*W - 3.e-9
    return gap,D


def edges_to_points(lengths):
    v = [0j]
    for j,a in enumerate(lengths):
        v.append(v[-1]+a*exp(2j*pi*j/len(lengths)))
    same(abs(v[-1]),0)
    return v[:-1]


def main():
    rng = Random(426277)
    # cos(pi/5)=(1+sqrt(5))/4, 4*cos(t)*cos(t/2)^2=(5+3*sqrt(5))/4 < 3.
    assert Q(5) < Q(7,3)**2
    samples = 0
    for n in range(3,51):
        w = exp(2j*pi/n)
        same(inspect([w**j for j in range(n)])[0],0)
        for _ in range(16):
            # Polar order and positive radii produce a simple polygon.
            z = [(0.1+2*rng.random())*w**j for j in range(n)]
            inspect(z)
            samples += 1
        if n>=4:
            t=pi/n
            finite=min(1/(4*cos(t)*sin(k*t)*sin((k-1)*t)) for k in range(2,n))
            same(finite,constant(n))
            if n>=5:
                assert constant(n)>1/(n-2)
        if n%2==0:
            for delta in (0.03,0.2,0.49,0.93):
                gap,D=inspect(edges_to_points([1+delta*(-1)**j for j in range(n)]))
                assert D>0
                same(gap/D,constant(n))
    for _ in range(50):
        phase=2*pi*rng.random()
        L=[1+0.7*cos(4*pi*j/5+phase) for j in range(5)]
        gap,D=inspect(edges_to_points(L))
        same(gap/D,1/sqrt(5))
    print("Passed",samples,"simple polygons and 48 regular polygons.")
    print("Even equality examples: 96. Equiangular pentagons: 50.")
    print("Spectral minima verified for 4 <= n <= 50.")


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError("Please run without -O")
    main()
