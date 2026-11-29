"""Experimento E7: certificados uniformes para todos los ordenes de rangos.

Para cada orden de rangos busca un primer centro con pila uniforme (uniforme.py).
Una pila uniforme anida para todo peso general con ese orden. Sin falla, T3 vale para todos los pesos.
Prueba primero el primer centro de Pa (tercer punto, o h1 y h2), despues los demas.
Uso: python3 exh_unif.py cat m parte partes | python3 exh_unif.py geo nombre parte partes
"""
import itertools
import json
import os
import sys
import time

from dominio import AQUI, orden_r1_rangos, pisos_de_orden, tabla_rectas
from uniforme import pila_uniforme
from vivos import geometrias
sys.path.insert(0, os.path.join(AQUI, "..", "estrategia"))
from geom import catalogo  # noqa: E402
from nucleo import rango3  # noqa: E402


def main():
    modo, cual, parte, partes = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4])
    if modo == "cat":
        m = int(cual)
        geos = [[tuple(L) for L in b] for b in catalogo(m) if all(len(L) <= 3 for L in b) and rango3(m, b)]
        tareas = [(gi, R, None) for gi, R in enumerate(geos) if gi % partes == parte]
    else:
        m, R = geometrias(cual)
        geos = [R]
        tareas = [(0, R, (parte, partes))]
    r = {"modo": modo, "cual": cual, "parte": parte, "partes": partes, "geometrias": 0, "ordenes": 0,
         "con_pa": 0, "con_otro": 0, "sin_certificado": []}
    nombre = os.path.join(AQUI, "registros", "unif_%s_%s_%d_%d.json" % (modo, cual, parte, partes))
    t0 = time.time()
    for gi, R, corte in tareas:
        r["geometrias"] += 1
        otros = tabla_rectas(m, R)
        for i, perm in enumerate(itertools.permutations(range(m))):
            if corte is not None and i % corte[1] != corte[0]:
                continue
            rango = list(perm)
            r["ordenes"] += 1
            pr = sorted(range(m), key=lambda x: rango[x])
            pa = [otros[pr[0]][pr[1]][0]] if otros[pr[0]][pr[1]] else [pr[0], pr[1]]
            hallado = None
            for p1 in pa + [p for p in pr[::-1] if p not in pa]:
                if pila_uniforme(pisos_de_orden(m, R, orden_r1_rangos(m, R, rango, p1)), rango) is not None:
                    hallado = p1
                    break
            if hallado is None:
                r["sin_certificado"].append({"geo": gi, "rectas": R, "rango": rango})
                print("SIN CERTIFICADO", gi, R, rango, flush=True)
            elif hallado in pa:
                r["con_pa"] += 1
            else:
                r["con_otro"] += 1
            if r["ordenes"] % 20000 == 0:
                r["seg"] = round(time.time() - t0, 1)
                json.dump(r, open(nombre, "w"))
        r["seg"] = round(time.time() - t0, 1)
        json.dump(r, open(nombre, "w"))
    json.dump(r, open(nombre, "w"), indent=1)
    print({k: (len(v) if isinstance(v, list) else v) for k, v in r.items()})


if __name__ == "__main__":
    main()
