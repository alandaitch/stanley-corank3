# Una N real cuyo S' es la red de 7 clases de AG(2,7) y con E = u0 * 21 secantes.
# Muestra que el criterio de colas del Teorema 9.1 falla con D' (u0 = 4 y 5).
# Corre además el Teorema 10.7 sobre la misma N y verifica contra h.
import sys, json, itertools
from collections import Counter
from geo import pg2, Esp, h_dual
from t_teo import instancia, datos
F, pts, idx, lines = pg2(7)
inf = [i for i, p in enumerate(pts) if p[0] == 0]
af = [i for i, p in enumerate(pts) if p[0] != 0]
pos = {g: i for i, g in enumerate(af)}
d8 = inf[0]; dirs = inf[1:]
red = [sorted(pos[g] for g in L if g in pos) for L in lines if L & set(dirs)]
red = [b for b in red if len(b) == 7]
ocho = [sorted(pos[g] for g in L if g in pos) for L in lines if d8 in L]
ocho = [b for b in ocho if len(b) == 7]
L0p = red[0]
def factor(i, P):          # 1-factorización de K6: P[5] es el punto infinito
    return [(P[5], P[i]), (P[(i + 1) % 5], P[(i - 1) % 5]), (P[(i + 2) % 5], P[(i - 2) % 5])]
for u0 in (4, 5):
    U = list(range(49, 49 + u0)); m = 49 + u0
    bl = [b for b in red if b != L0p] + [L0p + U]
    usados = set()
    for k, u in enumerate(U):
        for O in ocho:
            P = [y for y in O if y not in L0p]
            assert len(P) == 6
            for a, b in factor(k, P):
                bl.append([u, a, b]); usados.add(frozenset((a, b)))
    w = [2] * 49 + [1] * u0
    E = Esp(m, bl, w)
    L0 = next(y for y in E.lines if y == frozenset(L0p + U))
    d = datos(E, L0)
    print(f"u0={u0}: n={E.n} K={E.wl(L0)} x={d['x']} E={d['E']} a0={d['a0']} b_ext={d['bext']} b2ext={d['b2ext']}")
    st = Counter(); tes = []
    instancia(E, L0, st, tes)
    print(json.dumps(dict(sorted(st.items())), ensure_ascii=False))
    # criterio del Teorema 9.1 con D' de S'
    from dp2 import dprima, pisos_finos
    tam = [len(T) for T in d["traz"]]
    for o in (False, True):
        ch = dprima(49, 7, tam); fl = pisos_finos(49, 7, ch, o)
        rs = [r for _, r, _, _ in fl]; v = [min(r, rp) for r, rp in zip(rs, [10 ** 9] + rs[:-1])]
        print(f"   9.1 orden10={o}: suma min(r_j,r_(j-1),u0) = {sum(min(a, u0) for a in v)}  E = {d['E']}")
    for t in tes: print("   ", json.dumps(t, default=str)[:300])
