# Subestructuras al azar del contraejemplo de PG(2,8): subconjunto del arco de 28 puntos y de L0, unidades al azar en L0.
# Mide: filas de OE, (B3), (B3*), y verifica la pila contra h cuando hay pocos puntos.
import sys, random, itertools
from collections import Counter
from math import comb
import denniston8 as D
from dbic import correr, verificar
sys.path.insert(0, "../../avances-2026-11-28/pesos-uno-y-dos")
from arena import pila_arena
rng = random.Random(int(sys.argv[1])); N = int(sys.argv[2]); st = Counter()
el = D.elems; dot = D.dot; P = D.P
while st["instancias"] < N:
    L0i = rng.sample(range(9), rng.randint(2, 9)); Xi = rng.sample(range(9, 37), rng.randint(4, 28))
    pts = L0i + Xi; m = len(pts); u0 = rng.randint(0, len(L0i))
    w = [1 if i < u0 else 2 for i in range(len(L0i))] + [2] * len(Xi)
    lines = []
    for Q in P:
        S = frozenset(j for j, i in enumerate(pts) if dot(el[i], Q) == 0)
        if len(S) >= 2: lines.append(S)
    L0s = frozenset(range(len(L0i)))
    if L0s not in lines or any(len(S) == m for S in lines): continue
    masas = {S: sum(w[j] for j in S) for S in lines}; K = masas[L0s]
    if max(masas.values()) > K: continue
    st["instancias"] += 1
    x = len(Xi); sec = [S for S in lines if S != L0s]
    imp = [S for S in sec if any(w[j] == 1 for j in S)]; par = [S for S in sec if S not in imp]
    mi = [len(S) - 1 for S in imp]; me = [len(S) - 1 for S in par]
    r = correr(x, K, mi, me, len(mi) + 2 * len(me))
    if r[0] is None: st["SIN FILAS"] += 1; print("SIN FILAS", L0i, Xi, u0, r[1], flush=True); continue
    co, ce = r[0]
    st["(B3) falla"] += len(co) > u0
    Pi = sum(1 for s in range(1, x + 1) if (K + sum(1 for c in co if c[0] >= s)) % 2)
    st["(B3*) falla"] += Pi > len(mi)
    st["nE>bE"] += sum(1 for c in ce if c[0] < x) > len(me)
    n = sum(w); cad = co + ce; marca = [[1] * (x + 2) for _ in co] + [[0] * (x + 2) for _ in ce]
    pisos, why = pila_arena(n, K, x, cad, marca, len(mi), len(me))
    if pisos is None: st["pila falla"] += 1; print("PILA FALLA", L0i, Xi, u0, why, flush=True); continue
    if n <= 45:
        ok, _ = verificar(pisos, D.h_lineas(w, lines)); st["verificada" if ok else "VERIFICADOR"] += 1
    else: st["pila sin verificar"] += 1
print(dict(st))
