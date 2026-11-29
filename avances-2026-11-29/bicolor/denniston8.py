# Espacio real del contraejemplo: PG(2,8), arco maximal de grado 4 (28 puntos) y L0 en una recta exterior.
# Construcción dual: el arco es el conjunto de rectas exteriores a un hiperóvalo O; L0 son las 9 rectas por un punto P de O.
# Puntos de N: rectas de PG(2,8). Rectas de N: puntos de PG(2,8) con al menos dos de esas rectas.
import itertools, sys
from math import comb
sys.path.insert(0, "../../avances-2026-11-28/m-arriba"); sys.path.insert(0, "../../avances-2026-11-28/pesos-uno-y-dos")
from dbic import correr, verificar
def mul(a, b):                     # GF(8) con x^3 = x + 1
    r = 0
    for i in range(3):
        if b >> i & 1: r ^= a << i
    for i in (4, 3):
        if r >> i & 1: r ^= 0b1011 << (i - 3)
    return r
def norm(v):
    for c in v:
        if c:
            inv = next(y for y in range(1, 8) if mul(c, y) == 1)
            return tuple(mul(inv, z) for z in v)
P = sorted(set(norm(v) for v in itertools.product(range(8), repeat=3) if any(v)))
assert len(P) == 73
dot = lambda a, b: mul(a[0], b[0]) ^ mul(a[1], b[1]) ^ mul(a[2], b[2])
O = [norm((1, t, mul(t, t))) for t in range(8)] + [(0, 0, 1), (0, 1, 0)]   # cónica y núcleo
for a, b, c in itertools.combinations(O, 3):     # hiperóvalo: no hay tres alineados
    assert not any(all(dot(l, p) == 0 for p in (a, b, c)) for l in P)
ext = [l for l in P if not any(dot(l, p) == 0 for p in O)]
assert len(ext) == 28
Pp = O[0]; L0 = [l for l in P if dot(l, Pp) == 0]
elems = L0 + ext; w = [1] * 9 + [2] * 28; m = len(elems)
lines = []
for Q in P:
    S = frozenset(i for i, l in enumerate(elems) if dot(l, Q) == 0)
    if len(S) >= 2: lines.append(S)
cub = set()
for S in lines:
    for a, b in itertools.combinations(sorted(S), 2): assert (a, b) not in cub; cub.add((a, b))
assert len(cub) == comb(m, 2)
masas = sorted((sum(w[i] for i in S) for S in lines), reverse=True)
print("n =", sum(w), "puntos =", m, "rectas =", len(lines), "masas:", {v: masas.count(v) for v in set(masas)})
L0s = frozenset(range(9)); assert L0s in lines
def h_lineas(w, lines):
    # generadores de N por complemento: k-subconjuntos de rango <= 2 vía puntos y rectas
    n = sum(w); s = []
    for k in range(n + 1):
        bad = (k == 0) + (sum(comb(a, k) for a in w) if k >= 1 else 0)
        if k >= 2: bad += sum(comb(sum(w[i] for i in S), k) - sum(comb(w[i], k) for i in S) for S in lines)
        s.append(comb(n, k) - bad)
    T = [0] * (n - 2)
    for k in range(3, n + 1):
        e = k - 3
        for j in range(e + 1): T[j] += s[k] * comb(e, j) * (-1) ** (e - j)
    h = [T[n - 3 - i] for i in range(n - 2)]
    while h and h[-1] == 0: h.pop()
    return h
if __name__ == "__main__":
    x = m - 9; K = 9
    sec = [S for S in lines if S != L0s]
    imp = [S for S in sec if S & L0s]; par = [S for S in sec if not S & L0s]
    mi = [len(S) - 1 for S in imp]; me = [len(S) - 1 for S in par]
    print("x =", x, "K =", K, "impares:", len(mi), set(mi), "pares:", len(me))
    r = correr(x, K, mi, me, len(mi) + 2 * len(me))
    co, ce = r[0]
    DO = sum(x - c[0] for c in co); bO = len(mi)
    print("cadenas impares:", len(co), co)
    print("u0 = 9, D_O =", DO, "b_O =", bO, "(B3) vale:", DO <= bO)
    from arena import pila_arena
    cad = co + ce; marca = [[1] * (x + 2) for _ in co] + [[0] * (x + 2) for _ in ce]
    h = h_lineas(w, lines)
    for regla in ["busqueda", "derecha"]:
        pisos, why = pila_arena(sum(w), K, x, cad, marca, len(mi), len(me), regla=regla)
        print("pila", regla, why, verificar(pisos, h) if pisos else "")
    if pisos:
        print("pisos (espesor, composición):"); [print(" ", p) for p in pisos]
