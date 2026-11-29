"""Perfiles de grandes.py donde falla 10.1': teoremas T, TX' y criterio M (marcas generales).

Uso: python3 fuera_101.py
"""
import collections
import json

import grandes as G
import nucleo as K
import torres_ext as X
import torres_flex as T
from cobertura import cond_101p_general, es_haz
from marcas_milp import buscar_marcas, verificar_marcas


def main():
    vistos = set()
    c = collections.Counter()
    filas = []
    for nom, m, R in G.familia():
        for p in range(m):
            r, e = K.perfil(m, R, p)
            if (r, e) in vistos:
                continue
            vistos.add((r, e))
            if es_haz(r, e) or cond_101p_general(r, e):
                continue
            et = [len(L) for L in R if p not in L]
            b = T.b_de(et)
            ords = [tuple(sorted(r)), tuple(sorted(r, reverse=True))]
            t_ = T.buscar(r, et, ords) is not None
            tx = t_ or X.buscar_mixto(r, et, ords, tiempo=20) is not None
            mm, ver = "no probado", ""
            if not tx:
                mm = "?"
                for o in ords:
                    st, f = buscar_marcas(o, b, tiempo=60)
                    if st == "si":
                        mm = "si"
                        if m <= 45:
                            ver = verificar_marcas(m, R, p, o, f)[1]
                        break
                    if st == "no" and mm == "?":
                        mm = "no"
            clase = "T" if t_ else ("TX'" if tx else "M=" + mm)
            c[clase] += 1
            if ver:
                c["M verificado " + ver] += 1
            filas.append({"nom": nom, "p": p, "rayos": r, "ext": e[:12], "clase": clase})
            print(nom, p, r, e[:8], clase, ver, flush=True)
    print("RESUMEN", dict(c))
    json.dump({"cuenta": dict(c), "perfiles": filas}, open("registros/fuera_101.json", "w"), default=str)


if __name__ == "__main__":
    main()
