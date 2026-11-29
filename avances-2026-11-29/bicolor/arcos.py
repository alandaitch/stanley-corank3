# D' bicolor OE sobre perfiles de arcos maximales (Denniston) en PG(2,2^h).
# X = arco maximal de grado nn (cada recta lo corta en 0 o nn puntos); L0 en una recta exterior.
# L0: u0 unidades y a0 dobles; los otros q+1-u0-a0 puntos de la recta exterior no están en N.
import sys
from dbic import correr
def perfil(q, nn, u0, a0):
    x = q * (nn - 1) + nn; sec = x // nn
    K = u0 + 2 * a0
    mi = [nn] * (sec * u0)
    me = [nn] * (sec * a0) + [nn - 1] * (sec * (q + 1 - u0 - a0))
    masas = [2 * nn + 1] * (u0 > 0) + [2 * nn + 2] * (a0 > 0) + [2 * nn] * (q + 1 - u0 - a0 > 0)
    if any(w > K for w in masas): return None
    return x, K, mi, [m for m in me if m >= 1]
if __name__ == "__main__":
    H = int(sys.argv[1])
    for h in range(2, H + 1):
        q = 2 ** h
        for nn in [2 ** j for j in range(1, h)]:
            for u0 in range(0, q + 2):
                for a0 in range(0, q + 2 - u0):
                    P = perfil(q, nn, u0, a0)
                    if P is None: continue
                    x, K, mi, me = P
                    r = correr(x, K, mi, me, len(mi) + 2 * len(me))
                    if r[0] is None: print("FALLA", q, nn, u0, a0, "x", x, "K", K, r[1], flush=True); continue
                    co, ce = r[0]
                    if len(co) > u0: print("F4 FALLA", q, nn, u0, a0, "x", x, "K", K, "nO", len(co), flush=True)
                    nE = sum(1 for c in ce if c[0] < x)
                    if nE > len(me): print("nE>bE", q, nn, u0, a0, flush=True)
    print("fin", H)
