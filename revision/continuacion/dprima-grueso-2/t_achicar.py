# Busca contraejemplos chicos a la Conjetura 10.2: borra puntos de una red de AG(2,q) mientras la falla siga.
# Evalúa toda recta máxima y todo u0, con D' propio, sin y con la regla de orden 10.3.
import sys, json, random
from geo import pg2
from dp2 import dprima, pisos_finos
from t_conj import lineas_todas, todas_L0

def peor(m, bloques):
    L = lineas_todas(m, bloques)
    if any(len(y) == m for y in L): return None
    best = None
    for L0 in todas_L0(m, L):
        x = m - len(L0); tam = [len(y) for y in L if y != L0]
        bext = sum(1 for y in L if y != L0 and not (y & L0))
        ch = dprima(m, len(L0), tam)
        if ch is None: continue
        for o in (False, True):
            fl = pisos_finos(m, len(L0), ch, o)
            rs = [a for _, a, _, _ in fl]; v = [min(a, b) for a, b in zip(rs, [10 ** 9] + rs[:-1])]
            for u0 in range(1, x + 2):
                d = sum(min(a, u0) for a in v) - min(sum(min(u0, i) for i in range(x)), u0 * (x // 2), bext)
                if best is None or d < best[0]: best = (d, u0, sorted(L0), o)
    return best

def red(q, r):
    F, pts, idx, lines = pg2(q)
    inf = [i for i, p in enumerate(pts) if p[0] == 0]
    af = [i for i, p in enumerate(pts) if p[0] != 0]
    pos = {g: i for i, g in enumerate(af)}
    bl = [sorted(pos[g] for g in L if g in pos) for L in lines if L & set(inf[:r])]
    return q * q, [b for b in bl if len(b) == q]

rng = random.Random(int(sys.argv[1]))
q, r = int(sys.argv[2]), int(sys.argv[3])
m, bl = red(q, r)
pts = list(range(m)); cur = peor(m, bl); print("inicio", m, cur, flush=True)
mejor = (m, bl, cur)
for paso in range(3000):
    if len(pts) <= 11: break
    p = rng.choice(pts); nuevos = [y for y in pts if y != p]
    pos = {g: i for i, g in enumerate(nuevos)}
    nb = [[pos[g] for g in b if g in pos] for b in [[pts[i] for i in b] for b in bl]]
    nb = [b for b in nb if len(b) >= 2]
    res = peor(len(nuevos), nb)
    if res is not None and res[0] < 0:
        pts = nuevos; bl = nb; pts = list(range(len(pts)))
        mejor = (len(pts), bl, res)
        print("m", len(pts), res, flush=True)
print(json.dumps(dict(m=mejor[0], peor=mejor[2], bloques=sorted(b for b in mejor[1] if len(b) >= 3))))
