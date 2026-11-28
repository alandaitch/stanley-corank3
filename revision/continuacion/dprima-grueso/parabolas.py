# Tarea 4: parábolas en AG(2,q), q = 7, 8, 9, 11 y 13, con todas las cantidades de unidades.
# Construcción propia de F6, verificación contra h calculado desde la geometría.
import json, random, sys
from geo import pg2, h_dual, datos
from f6rev import parabola, hipotesis, construir
from pve import ideal, verificar, ventanas_ok

def lema_N(E):
    for p in range(E.m):
        g = sorted((E.wl(L) - E.w[p] for L in E.lines if p in L), reverse=True)
        if len(g) < 2 or g[1] < 4: return False
    return True

rng = random.Random(7)
qs = [int(a) for a in sys.argv[1:]] or [7, 8, 9, 11]
for q in qs:
    pg = pg2(q)
    for u0 in range(1, q + 1):
        for modo in ("primeras", "azar"):
            U = list(range(u0)) if modo == "primeras" else rng.sample(range(q), u0)
            E, L0 = parabola(q, set(U), pg)
            D = datos(E, L0)
            hip = hipotesis(E, L0); hipsinC = hipotesis(E, L0, exigir_C=False)
            res = {"q": q, "u0": u0, "modo": modo, "n": E.n, "K": D["K"], "bp": D["bp"], "sigma": D["sigma"],
                   "F6": hip, "F6_sin_C": hipsinC, "lemaN": lema_N(E),
                   "max_otra": max(E.wl(L) for L in E.lines if L != L0)}
            if hipsinC:
                pis, why = construir(E, L0)
                res["voraz"] = why
                if pis:
                    res["ventanas"] = ventanas_ok(E.n, pis)
                    res["verif"] = verificar(ideal(E.n, pis), h_dual(E))[1]
            print(json.dumps(res), flush=True)
