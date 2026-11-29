# Redes de AG(2,q): r clases paralelas; los demás pares son rectas de dos puntos.
# Confirma el contraejemplo de la revisión a la Conjetura 10.2 con código propio.
# Mide, para cada u0, A(u0), B, C, b_ext y la cota nueva Lambda(u0) (suma de las u0 filas libres más largas).
import sys
from base import *

def red(q, r):
    P, lines = pg_lines(q)
    afin = [i for i, p in enumerate(P) if p[0] == 1]
    inf = [i for i, p in enumerate(P) if p[0] == 0][:r]
    pos = {g: i for i, g in enumerate(afin)}
    bl = []
    for ln in lines:
        if set(ln) & set(inf):
            aff = [pos[g] for g in ln if g in pos]
            if len(aff) == q:
                bl.append(aff)
    return q*q, lineas(q*q, bl)

def informe(q, r, detalle=False):
    m, L = red(q, r)
    L0 = next(y for y in L if len(y) == q)
    K, x, sec, b, bext = datos(m, L, L0)
    bext2 = sum(1 for y in L if len(y) == 2 and not (y & L0))
    tr = []
    ch = dprima(m, K, sec, tr)
    libres = tr[-1]["final_libres"]
    fl = pisos(m, K, ch, orden=True)
    rs = [a for c, a, U in fl]
    Us = [U for c, a, U in fl]
    vs = [min(a, c) for a, c in zip(rs, [10**9] + rs[:-1])]
    W = b - sum(libres)
    peor = None
    filas = []
    for u0 in range(1, x + 2):
        A = sum(min(v, u0) for v in vs)
        obj, B, C = objetivo(x, u0, bext)
        lam = sum(sorted(libres, reverse=True)[:u0])
        assert A >= lam
        filas.append((u0, A, B, C, bext, lam))
        if peor is None or A - obj < peor[0]:
            peor = (A - obj, u0, A, B, C, bext, lam)
    print("q=%d r=%d  m=%d K=%d x=%d b=%d b_ext=%d b2_ext=%d W=%d pérdida=%d  peor (holgura,u0,A,B,C,b_ext,Lambda)=%s"
          % (q, r, m, K, x, b, bext, bext2, W, sum(Us) - sum(vs), peor))
    if detalle:
        print("  cadenas", ch)
        print("  r_j", rs)
        print("  U_j", Us)
        print("  filas libres finales", libres)
        for f in filas[:10]:
            print("  u0=%d A=%d B=%d C=%d b_ext=%d Lambda=%d %s" % (f + ("FALLA 10.2" if f[1] < min(f[2], f[3], f[4]) else "",)))

if __name__ == "__main__":
    informe(7, 7, True)
    for q in (5, 7, 11):
        for r in range(2, q + 2):
            informe(q, r)
