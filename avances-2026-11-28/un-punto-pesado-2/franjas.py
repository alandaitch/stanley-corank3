"""Familia de frontera F(m,q): m filas paralelas de AG(2,q) y p el punto del infinito de las columnas.

Rayos: q columnas de m puntos (cortos). Exteriores: m filas de q puntos (largas) y transversales.
Variantes: puntos sueltos agregados (semilla). Mide 10.1', T, TX', criterio M e I1.
Uso: python3 franjas.py QS [extra]
"""
import json
import random
import sys
import time

import grandes as G
import nucleo as K
import torres_ext as X
import torres_flex as T
from caza import decide
from cobertura import cond_101p_general
from marcas_milp import buscar_marcas, verificar_marcas


def franja(q, m, extra, rng):
    pts, R = G.pg(q)
    M = len(pts)
    # afines (x, y, 1): filas y = cte; p = (1, 0, 0) punto del infinito de las filas?
    # columnas x = cte pasan por (0, 1, 0). Tomamos p = (0, 1, 0).
    idx = {P: i for i, P in enumerate(pts)}
    filas = rng.sample(range(q), m)
    sub = [idx[(x, y, 1)] for y in filas for x in range(q)]
    p = idx[(0, 1, 0)]
    resto = [i for i in range(M) if i not in sub and i != p]
    sub += rng.sample(resto, extra)
    sub = sorted(set(sub + [p]))
    mm, R2 = G.restringir(M, R, sub)
    return mm, R2, sub.index(p)


def main():
    qs = [int(x) for x in sys.argv[1].split(",")]
    extra_max = int(sys.argv[2]) if len(sys.argv) > 2 else 0
    rng = random.Random(7)
    out = []
    for q in qs:
        for m in range(3, q - 1):
            for extra in range(0, extra_max + 1):
                mm, R, p = franja(q, m, extra, rng)
                rayos, ext = K.perfil(mm, R, p)
                et = [len(L) for L in R if p not in L]
                b = T.b_de(et)
                ords = [tuple(sorted(rayos)), tuple(sorted(rayos, reverse=True))]
                c101 = cond_101p_general(rayos, ext)
                t_ = T.buscar(rayos, et, ords) is not None
                tx = t_ or X.buscar_mixto(rayos, et, ords, tiempo=20) is not None
                t0 = time.time()
                mres, ver = "-", ""
                if not (c101 or tx):
                    mres = "?"
                    for o in ords:
                        st, f = buscar_marcas(o, b, tiempo=120)
                        if st == "si":
                            mres = "si"
                            ver = verificar_marcas(mm, R, p, o, f, pesos_a=(1,))[1] if mm <= 45 else "sin verificar"
                            break
                        if st == "no":
                            mres = "no"
                i1 = "-"
                if mres != "si" and not (c101 or tx):
                    i1 = decide(mm, R, p, tiempo=120)[0]
                d = {"q": q, "m": m, "extra": extra, "puntos": mm, "rayos": rayos, "ext": ext[:10],
                     "10.1'": c101, "T": t_, "TX'": tx, "M": mres, "verif": ver, "I1": i1}
                out.append(d)
                print(json.dumps(d), round(time.time() - t0, 1), flush=True)
                if i1 in ("no", "?") and mres != "si":
                    print("ATENCION", d, flush=True)
    json.dump(out, open("registros/franjas_%s_%d.json" % (sys.argv[1].replace(",", "-"), extra_max), "w"))


if __name__ == "__main__":
    main()
