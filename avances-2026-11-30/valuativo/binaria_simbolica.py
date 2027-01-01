import sympy as sp
from itertools import combinations
a1,a2,b1,b2,c1,c2,s,t = sp.symbols('a1 a2 b1 b2 c1 c2 s t')
A = a1*s + a2*t; B = b1*s + b2*t; C = c1*s + c2*t
def coefs(f):
    P = sp.Poly(sp.expand(f), s, t)
    return [P.coeff_monomial(s**(4-k)*t**k) for k in range(5)]   # s^4, s^3t, ..., t^4
rows = [coefs(A**2*B**2), coefs(A**2*C**2), coefs(B**2*C**2)]
M = sp.Matrix(rows)
res = {}
for S in combinations(range(5), 3):
    d = sp.factor(M[:, list(S)].det())
    expo = tuple(4 - k for k in S)
    res[expo] = d
    print(expo, d)
