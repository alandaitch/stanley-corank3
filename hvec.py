"""h-vectores de matroides de corrango 3.

N = matroide de rango 3: matroide simple S (dada por sus lineas) con clases
paralelas de tamanos a_j. M = N* (dual). corrango(M) = 3, rango r = n - 3.
Formula: sum_i h_i x^(r-i) = T_N(1, x) = sum_{J generador} prod_{j en J} (x^{a_j} - 1) / (x-1)^3.
"""
from itertools import combinations
from math import comb


def spanning_subsets(m, lines):
    """Subconjuntos J de {0..m-1} de rango 3 (no contenidos en una linea, |J|>=3)."""
    lm = [sum(1 << p for p in L) for L in lines]
    res = []
    for mask in range(1 << m):
        if bin(mask).count("1") < 3:
            continue
        if any(mask & ~l == 0 for l in lm):
            continue
        res.append(mask)
    return res


def polymul(p, q):
    r = [0] * (len(p) + len(q) - 1)
    for i, a in enumerate(p):
        if a:
            for j, b in enumerate(q):
                r[i + j] += a * b
    return r


def hvec_formula(m, lines, a):
    """Devuelve (h_0, ..., h_r) de M = N*."""
    n = sum(a)
    num = [0] * (n + 1)
    for mask in spanning_subsets(m, lines):
        p = [1]
        for j in range(m):
            if mask >> j & 1:
                f = [0] * (a[j] + 1)
                f[0] = -1
                f[a[j]] = 1
                p = polymul(p, f)
        for i, c in enumerate(p):
            num[i] += c
    # dividir por (x-1)^3
    for _ in range(3):
        # division sintetica por (x - 1)
        q = [0] * (len(num) - 1)
        carry = 0
        for i in range(len(num) - 1, 0, -1):
            carry = num[i] + carry
            q[i - 1] = carry
        assert num[0] + carry == 0, "no divisible"
        num = q
    # num[i] = coeficiente de x^i = h_{r-i}
    return num[::-1]


def hvec_bruteforce(m, lines, a):
    """Calcula el h-vector de M = N* a partir de las bases (solo para n chico)."""
    elems = []
    for j in range(m):
        for _ in range(a[j]):
            elems.append(j)
    n = len(elems)
    lset = [set(L) for L in lines]

    def is_basis_N(tri):
        pts = {elems[i] for i in tri}
        if len(pts) < 3:
            return False
        return not any(pts <= L for L in lset)
    basesM = []
    for tri in combinations(range(n), 3):
        if is_basis_N(tri):
            basesM.append(frozenset(range(n)) - frozenset(tri))
    r = n - 3
    indep = set()
    for B in basesM:
        Bl = sorted(B)
        for k in range(r + 1):
            for sub in combinations(Bl, k):
                indep.add(sub)
    f = [0] * (r + 1)
    for s in indep:
        f[len(s)] += 1
    # h a partir de f: sum f_i (x-1)^(r-i) = sum h_i x^(r-i)
    h = [0] * (r + 1)
    for i in range(r + 1):
        for k in range(r - i + 1):
            h[i + k] += f[i] * comb(r - i, k) * (-1) ** k
    return h


FANO = [(0, 1, 2), (0, 3, 4), (0, 5, 6), (1, 3, 5), (1, 4, 6), (2, 3, 6), (2, 4, 5)]

if __name__ == "__main__":
    print(hvec_formula(7, FANO, [1] * 7))
    for a in ([2, 1, 1, 1, 1, 1, 1], [2, 2, 1, 1, 1, 1, 1], [3, 1, 2, 1, 1, 1, 1]):
        hf = hvec_formula(7, FANO, a)
        hb = hvec_bruteforce(7, FANO, a)
        print(a, hf, "OK" if hf == hb else ("DIFERENCIA", hb))
    # U_{3,4} y K4
    U34 = []
    K4 = [(0, 1, 3), (0, 2, 4), (1, 2, 5), (3, 4, 5)]
    for a in ([2, 2, 1, 1], [1, 2, 3, 1]):
        print("U34", a, hvec_formula(4, U34, a), hvec_bruteforce(4, U34, a))
    for a in ([1, 1, 1, 1, 1, 1], [2, 1, 1, 2, 1, 1]):
        print("K4", a, hvec_formula(6, K4, a), hvec_bruteforce(6, K4, a))
