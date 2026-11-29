# Barrido de redes de AG(2,q): r clases paralelas, los demás pares como rectas de dos puntos.
# Para cada r mide la Conjetura 10.2 (mínimo de A - objetivo) y la 10.9.
import sys, json, itertools
from geo import pg2
from dp2 import dprima, pisos_finos
from t_conj import lineas_todas
for q in map(int, sys.argv[1:]):
    F, pts, idx, lines = pg2(q)
    inf = [i for i, p in enumerate(pts) if p[0] == 0]
    af = [i for i, p in enumerate(pts) if p[0] != 0]
    pos = {g: i for i, g in enumerate(af)}
    for r in range(2, q + 2):
        dirs = inf[:r]
        bl = [sorted(pos[g] for g in L if g in pos) for L in lines if L & set(dirs)]
        bl = [b for b in bl if len(b) == q]
        m = q * q; L = lineas_todas(m, bl); L0 = next(y for y in L if len(y) == q); x = m - q
        tam = [len(y) for y in L if y != L0]
        bext = sum(1 for y in L if y != L0 and not (y & L0))
        ch = dprima(m, q, tam)
        res = []
        for o in (False, True):
            fl = pisos_finos(m, q, ch, o)
            rs = [a for _, a, _, _ in fl]; Us = [U for _, _, U, _ in fl]
            v = [min(a, b) for a, b in zip(rs, [10 ** 9] + rs[:-1])]
            peor = min((sum(min(a, u0) for a in v) - min(sum(min(u0, i) for i in range(x)), u0 * (x // 2), bext), u0)
                       for u0 in range(1, x + 2))
            res.append((peor, sum(U - a for U, a in zip(Us, v))))
        print(json.dumps(dict(q=q, r=r, x=x, bext=bext, sin_orden=res[0], orden=res[1], x_menos_1=x - 1)), flush=True)
