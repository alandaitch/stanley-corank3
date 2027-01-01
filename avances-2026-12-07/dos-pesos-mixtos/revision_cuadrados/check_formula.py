# Contraste de la fórmula por incidencias con el h-vector del dual de la expansión, por fuerza bruta.
from itertools import combinations
from math import comb
from lib import *

def h_bruteforce(npts, weights, lines):
    E = [p for p in range(npts) for _ in range(weights[p])]
    M = len(E)
    def rank(S):
        P = set(E[i] for i in S)
        if len(P) <= 2: return len(P)
        for L in lines:
            if P <= L: return 2
        return 3
    # f_i del dual: complementos de conjuntos generadores de la expansión
    span_by_size = [0] * (M + 1)
    for k in range(M + 1):
        for S in combinations(range(M), k):
            if rank(S) == 3: span_by_size[k] += 1
    r = M - 3
    f = [span_by_size[M - i] for i in range(r + 1)]
    # sum_i f_i (x-1)^{r-i} = sum_i h_i x^{r-i}
    h = [0] * (r + 1)
    for i in range(r + 1):
        # (x-1)^{r-i} = sum_k C(r-i,k) x^k (-1)^{r-i-k}
        for k in range(r - i + 1):
            # coefficient of x^{k}; h index j with r - j = k
            h[r - k] += f[i] * comb(r - i, k) * (-1) ** (r - i - k)
    return h

def h_formula(npts, weights, lines):
    M = sum(weights)
    e = expected_third_diff(weights, lines)
    h = []
    for k in range(M - 2):
        v = e[k] + (3 * h[k - 1] if k >= 1 else 0) - (3 * h[k - 2] if k >= 2 else 0) + (h[k - 3] if k >= 3 else 0)
        h.append(v)
    return h

tests = []
# Fano con pesos mixtos
fano = [frozenset((i % 7, (i + 1) % 7, (i + 3) % 7)) for i in range(7)]
tests.append(('Fano 2,1,1,...', 7, [2, 1, 1, 1, 1, 1, 1], all_lines(7, fano)))
# una recta (2,2) y una (1,3): Q={0,1}, T={2,3,4,5,6}
big = [frozenset({0, 1, 2, 3}), frozenset({0, 4, 5, 6})]
tests.append(('cuadrado+terna w=2,a=1', 7, [2, 2, 1, 1, 1, 1, 1], all_lines(7, big)))
tests.append(('cuadrado+terna w=3,a=1', 7, [3, 1, 1, 1, 1, 1, 1], all_lines(7, big)))
big2 = [frozenset({0, 1, 3, 4}), frozenset({2, 5, 6, 7}), frozenset({0, 2, 8})]
tests.append(('mixto', 9, [2, 1, 1, 1, 1, 1, 1, 1, 3], all_lines(9, big2)))
if __name__ == "__main__":
  for name, npts, wts, lines in tests:
    a = h_bruteforce(npts, wts, lines); b = h_formula(npts, wts, lines)
    print(name, a == b, a)
