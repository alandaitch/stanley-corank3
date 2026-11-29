"""Experimento 4. Perfiles de planos proyectivos y afines de orden q, para todo q hasta qmax.

El perfil solo usa el orden q. No pide que exista el plano.
PG: q+1 rayos de q puntos; q^2 exteriores de q+1 puntos.
AG, p afin: q+1 rayos de q-1 puntos; q^2-1 exteriores de q puntos.
AG mas el punto del infinito de una clase, p ese punto: q rayos de q puntos; q^2 exteriores de q puntos.
Uso: python3 exp_planos_perfil.py qmax
"""
import sys
import rayos as R

qmax = int(sys.argv[1])
mal = []
for q in range(2, qmax + 1):
    casos = {
        "PG": (q, tuple([q] * q), tuple([q + 1] * (q * q))),
        "AG afin": (q - 1, tuple([q - 1] * q), tuple([q] * (q * q - 1))),
        "AG infinito": (q, tuple([q] * (q - 1)), tuple([q] * (q * q))),
    }
    for nombre, (gL, otros, ext) in casos.items():
        if gL < 1 or not otros or min(otros) < 1:
            continue
        for modo in ("comprimido", "original"):
            est = {}
            res = R.tablero_rayos(gL, otros, ext, modo, est)
            if res is None:
                mal.append((q, nombre, modo, est.get("falla")))
    if q % 10 == 0 or q == qmax:
        print("q <= %d: fallas %s" % (q, mal), flush=True)
