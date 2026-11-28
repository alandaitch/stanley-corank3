"""Experimento D3: catalogo completo de 5 a 8 puntos con rectas de 3 puntos como maximo.

Recorre todos los ordenes de rangos de cada geometria.
Variantes: 'tercero' si la recta h1 h2 tiene tercer punto; si no, 'A' (p1 = h1) y 'B' (p1 = h2).
Decide si existe una pila anidada por dominancia.
'ambas' cuenta los ordenes donde fallan todas las variantes.
Uso: python3 exh_cat.py mmin mmax parte partes
"""
import itertools
import json
import os
import sys
import time

from dominio import AQUI, orden_r1_rangos, pila_dom, pisos_de_orden, tabla_rectas
sys.path.insert(0, os.path.join(AQUI, "..", "estrategia"))
from geom import catalogo  # noqa: E402
from nucleo import rango3  # noqa: E402


def main():
    mmin, mmax, parte, partes = map(int, sys.argv[1:5])
    r = {"parte": parte, "partes": partes, "geometrias": 0, "ordenes": 0,
         "tercero": [0, 0], "A": [0, 0], "B": [0, 0], "ambas": 0, "fallas": []}
    t0 = time.time()
    nombre = os.path.join(AQUI, "registros", "exh_cat_%d_%d_%d_%d.json" % (mmin, mmax, parte, partes))
    idx = 0
    for m in range(mmin, mmax + 1):
        for big in catalogo(m):
            R = [tuple(L) for L in big]
            if not (all(len(L) <= 3 for L in R) and rango3(m, R)):
                continue
            idx += 1
            if idx % partes != parte:
                continue
            r["geometrias"] += 1
            otros = tabla_rectas(m, R)
            for perm in itertools.permutations(range(m)):
                rango = list(perm)
                r["ordenes"] += 1
                pr = sorted(range(m), key=lambda x: rango[x])
                h1, h2 = pr[0], pr[1]
                if otros[h1][h2]:
                    var = [("tercero", otros[h1][h2][0])]
                else:
                    var = [("A", h1), ("B", h2)]
                malas = 0
                for nom, p1 in var:
                    P = pisos_de_orden(m, R, orden_r1_rangos(m, R, rango, p1))
                    ok = pila_dom(P, rango) is not None
                    r[nom][0 if ok else 1] += 1
                    malas += 0 if ok else 1
                    if not ok and len(r["fallas"]) < 200:
                        r["fallas"].append({"m": m, "rectas": R, "rango": rango, "variante": nom})
                if malas == len(var):
                    r["ambas"] += 1
            r["seg"] = round(time.time() - t0, 1)
            json.dump(r, open(nombre, "w"))
    json.dump(r, open(nombre, "w"), indent=1)
    print({k: (len(v) if k == "fallas" else v) for k, v in r.items()})


if __name__ == "__main__":
    main()
