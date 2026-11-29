# Arcos maximales: D' bicolor OE, pila de arena.py y verificación contra h del perfil.
import sys, pickle
from math import comb
sys.path.insert(0, "../../avances-2026-11-28/m-arriba"); sys.path.insert(0, "../../avances-2026-11-28/pesos-uno-y-dos")
from dbic import correr, verificar
from arcos import perfil
from arena import pila_arena
def h_perfil(w_pts, lineas_w):
    # w_pts: pesos de los puntos; lineas_w: lista de listas de pesos de cada recta
    n = sum(w_pts); s = []
    for k in range(n + 1):
        bad = (k == 0) + (sum(comb(a, k) for a in w_pts) if k >= 1 else 0)
        if k >= 2: bad += sum(comb(sum(L), k) - sum(comb(a, k) for a in L) for L in lineas_w)
        s.append(comb(n, k) - bad)
    T = [0] * (n - 2)
    for k in range(3, n + 1):
        e = k - 3
        for j in range(e + 1): T[j] += s[k] * comb(e, j) * (-1) ** (e - j)
    h = [T[n - 3 - i] for i in range(n - 2)]
    while h and h[-1] == 0: h.pop()
    return h
H = int(sys.argv[1]); verif = int(sys.argv[2]) if len(sys.argv) > 2 else 60
from collections import Counter
st = Counter()
for h in range(2, H + 1):
    q = 2 ** h
    for nn in [2 ** j for j in range(1, h)]:
        for u0 in range(0, q + 2):
            for a0 in range(0, q + 2 - u0):
                if u0 + a0 < 2: continue
                Pf = perfil(q, nn, u0, a0)
                if Pf is None: continue
                x, K, mi, me = Pf
                st["perfiles"] += 1
                r = correr(x, K, mi, me, len(mi) + 2 * len(me))
                if r[0] is None: st["OE sin filas"] += 1; print("SIN FILAS", q, nn, u0, a0); continue
                co, ce = r[0]
                b3 = len(co) <= u0
                st["(B3) vale" if b3 else "(B3) falla"] += 1
                n = u0 + 2 * a0 + 2 * x
                cad = co + ce; marca = [[1] * (x + 2) for _ in co] + [[0] * (x + 2) for _ in ce]
                pisos, why = pila_arena(n, K, x, cad, marca, len(mi), len(me))
                if pisos is None:
                    st["pila falla"] += 1; print("PILA FALLA", q, nn, u0, a0, "x", x, "K", K, "nO", len(co), why, flush=True); continue
                if n <= verif:
                    sec = x // nn
                    lw = [[1] * u0 + [2] * a0] + [[1] + [2] * nn] * (sec * u0) + [[2] + [2] * nn] * (sec * a0) + [[2] * nn] * (sec * (q + 1 - u0 - a0))
                    ok, w2 = verificar(pisos, h_perfil([1] * u0 + [2] * (a0 + x), lw))
                    st["verificada" if ok else "verificador: " + w2] += 1
                    if not b3: print("B3 falla, pila verificada:" if ok else "B3 falla, VERIF " + w2, q, nn, u0, a0, "x", x, "K", K, "nO", len(co), flush=True)
                else: st["pila sin verificar (n grande)"] += 1
print(dict(st))
