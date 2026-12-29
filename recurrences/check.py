"""Exact finite checks and rational identities for OEIS A142243, no floats."""
import sympy as sp
from math import comb
s = [sum(comb(2*m,k)*comb(2*m-2*k,m-k) for k in range(m+1)) for m in range(201)]
def E(n,h):
    return (2*(n+1)*(2*n+1)*s[n+h]+(-81*n*n+19*n-8)*s[n+h-1]
            +10*(51*n*n-77*n+30)*s[n+h-2]-500*(n-1)*(2*n-3)*s[n+h-3])
print('E(3..9,0):',[E(n,0) for n in range(3,10)])
assert all(E(n,1)==0 for n in range(2,len(s)-1))
assert all(E(n,0)>0 for n in range(7,len(s)))

t,n,z=sp.symbols('t n z')
x=t/(1+t)**2
D=lambda f: sp.factor(t*(1+t)/(1-t)*sp.diff(f,t))
F=(1+t)/(1-t)/sp.sqrt(1-4*t)
R=sp.factor(D(F)/F)
V=sp.factor(D(R)+R**2)
A=4-81*x+510*x**2-1000*x**3
B=-2+19*x+250*x**2-1500*x**3
C=-8*x+40*x**2-500*x**3
assert sp.cancel(A*V+B*R+C)==0
print('R=',R,'V=',V)

assert sp.cancel(R-2*t*(t**2+4*t-2)/((t-1)**2*(4*t-1)))==0
assert sp.cancel(R.subs(t,1/t)-R)!=0
assert sp.cancel(x.subs(t,1/t)-x)==0
assert [sp.expand(c) for c in [4*(n+1)**2-2*(n+1),-81*n**2+19*n-8,510*(n-1)**2+250*(n-1)+40,-1000*(n-2)**2-1500*(n-2)-500]] == [sp.expand(c) for c in [2*(n+1)*(2*n+1),-81*n**2+19*n-8,10*(51*n**2-77*n+30),-500*(n-1)*(2*n-3)]]
print('All symbolic identities and the row checks through index 200 passed.')
u=sp.Symbol("u")
a=[4-81*u+510*u**2-1000*u**3,-2+19*u+250*u**2-1500*u**3,-8*u+40*u**2-500*u**3]
r=[2*n*(2*n-1)*(3*n-5),-123*n**3+328*n**2-249*n+60,50*(n-1)*(2*n-3)*(3*n-2)]
assert sp.gcd_list(a)==sp.gcd_list(r)==1
assert sum(c.subs(n,2)*s[2-j] for j,c in enumerate(r))==0
for j,(p,q) in enumerate(zip(r+[sp.Integer(0)],[sp.Integer(0)]+r)):
    hc = sum(term.expand().coeff(u,j)*(n-j)**(2-i) for i,term in enumerate(a))
    assert sp.expand((3*n-5)*hc - p + 10*q.subs(n,n-1))==0
print("Both gcds and the three-term reduction passed.")
