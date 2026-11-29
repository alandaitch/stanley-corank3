"""Disenos transversales por un punto: p y t rectas por p de PG(2,q). Perfil numerico TD(t, g).

Compara: algoritmo T (tablero), presupuesto (B) y dominio del pegado con D'(Q).
Uso: python3 exp_td.py gmax
"""
import sys
from math import comb
import rayos as R
import pegado as P
from cobertura import hipotesis

gmax = int(sys.argv[1])
malos = []
for g in range(2, gmax + 1):
    for t in range(3, g + 2):
        # t rayos de g puntos; g^2 exteriores de t puntos.
        gL, otros, ext = g, tuple([g] * (t - 1)), tuple([t] * (g * g))
        res = R.tablero_rayos(gL, otros, ext)
        B = hipotesis(gL, otros, ext)[0]
        # pegado: Q tiene t rectas de g puntos y g^2 de t puntos.
        W = t * g
        K = max(g, t)
        k = W - K
        sec = sorted([g] * t + [t] * (g * g), reverse=True)
        sec.remove(K)
        chs, dem = P.cadenas_simple(K, k, sec)
        ok = False
        rayos = [g] * t
        for pi in P.ordenes_candidatos(rayos):
            ds = [P.diente(pi, s) for s in range(1, k + 1)]
            for ch in chs:
                tam = [(1 + sum(1 for lab in ch if lab >= s)) if ch[0] >= s else 1 for s in range(1, k + 1)]
                if all(d is not None and x >= d for x, d in zip(tam, ds)):
                    ok = True
        if res is None or not (B or ok):
            malos.append((t, g, "tablero %s" % (res is not None), "B %s" % B, "pegado %s" % ok))
print("TD(t,g) con g <= %d: casos sin (B) ni pegado, o con falla del tablero: %d" % (gmax, len(malos)))
for x in malos[:40]:
    print("  ", x)
