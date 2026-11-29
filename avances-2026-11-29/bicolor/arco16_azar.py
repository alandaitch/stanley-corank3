# Arcos de Denniston en PG(2,16) y subestructuras al azar. L0 dentro de la recta z=0 (exterior al arco).
# Uso: python3 arco16_azar.py semilla N grado
import sys, random, itertools
from collections import Counter
from dbic import correr, verificar
from denniston8 import h_lineas
sys.path.insert(0, "../../avances-2026-11-28/m-arriba"); sys.path.insert(0, "../../avances-2026-11-28/pesos-uno-y-dos")
from arena import pila_arena
def mul(a, b):                      # GF(16), x^4 = x + 1
    r = 0
    for i in range(4):
        if b >> i & 1: r ^= a << i
    for i in (6, 5, 4):
        if r >> i & 1: r ^= 0b10011 << (i - 4)
    return r
inv = {a: next(b for b in range(1, 16) if mul(a, b) == 1) for a in range(1, 16)}
def norm(v):
    c = next(c for c in v if c); return tuple(mul(inv[c], z) for z in v)
P = sorted(set(norm(v) for v in itertools.product(range(16), repeat=3) if any(v)))
dot = lambda a, b: mul(a[0], b[0]) ^ mul(a[1], b[1]) ^ mul(a[2], b[2])
beta = next(b for b in range(1, 16) if all(mul(t, t) ^ mul(b, t) ^ 1 for t in range(16)))
seed, N, grado = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
A = {0}
for g in (1, 2, 4, 8):
    if len(A) >= grado: break
    A |= {a ^ g for a in A}
F = lambda x, y: mul(x, x) ^ mul(beta, mul(x, y)) ^ mul(y, y)
arco = [(x, y, 1) for x in range(16) for y in range(16) if F(x, y) in A]
assert len(arco) == 16 * (grado - 1) + grado
for l in P:
    k = sum(1 for p in arco if dot(l, p) == 0); assert k in (0, grado)
linf = [p for p in P if p[2] == 0]
inc = {l: None for l in P}
rng = random.Random(seed); st = Counter()
while st["instancias"] < N:
    L0p = rng.sample(linf, rng.randint(2, 17)); lo = int(sys.argv[4]) if len(sys.argv) > 4 else 4; Xp = rng.sample(arco, rng.randint(lo, min(len(arco), max(lo, 60) if lo == 4 else len(arco))))
    pts = L0p + Xp; m = len(pts); u0 = rng.randint(0, len(L0p))
    w = [1 if i < u0 else 2 for i in range(len(L0p))] + [2] * len(Xp)
    lines = []
    for l in P:
        S = frozenset(j for j, p in enumerate(pts) if dot(l, p) == 0)
        if len(S) >= 2: lines.append(S)
    L0s = frozenset(range(len(L0p)))
    if any(len(S) == m for S in lines): continue
    mas = {S: sum(w[j] for j in S) for S in lines}; K = mas[L0s]
    if max(mas.values()) > K: continue
    st["instancias"] += 1
    x = len(Xp); sec = [S for S in lines if S != L0s]
    imp = [S for S in sec if any(w[j] == 1 for j in S)]; par = [S for S in sec if S not in imp]
    mi = [len(S) - 1 for S in imp]; me = [len(S) - 1 for S in par]
    r = correr(x, K, mi, me, len(mi) + 2 * len(me))
    if r[0] is None: st["SIN FILAS"] += 1; print("SIN FILAS", grado, L0p, Xp, u0, r[1], flush=True); continue
    co, ce = r[0]
    st["(B3) falla"] += len(co) > u0
    Pi = sum(1 for s in range(1, x + 1) if (K + sum(1 for c in co if c[0] >= s)) % 2)
    if Pi > len(mi): st["(B3*) falla"] += 1; print("B3* FALLA", grado, L0p, Xp, u0, flush=True)
    st["nE>bE"] += sum(1 for c in ce if c[0] < x) > len(me)
    n = sum(w); cad = co + ce; marca = [[1] * (x + 2) for _ in co] + [[0] * (x + 2) for _ in ce]
    pisos, why = pila_arena(n, K, x, cad, marca, len(mi), len(me))
    if pisos is None: st["pila falla"] += 1; print("PILA FALLA", grado, L0p, Xp, u0, why, flush=True); continue
    if n <= 40:
        ok, _ = verificar(pisos, h_lineas(w, lines)); st["verificada" if ok else "VERIFICADOR"] += 1
    else: st["pila sin verificar"] += 1
print(grado, dict(st))
