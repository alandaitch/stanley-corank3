"""Experimento D2: todos los ordenes de rangos de una geometria chica.

Para cada orden de rangos decide si Pa admite una pila anidada por dominancia.
Con fano recorre los 5.040 ordenes. Con ag23 recorre los 362.880 ordenes.
Uso: python3 exh_dom.py geometria [parte partes]
"""
import itertools
import json
import os
import sys
import time

from dominio import AQUI, orden_pa_rangos, pisos_de_orden, vivos_dom
from vivos import geometrias


def main():
    nom = sys.argv[1]
    parte, partes = (int(sys.argv[2]), int(sys.argv[3])) if len(sys.argv) > 3 else (0, 1)
    m, R = geometrias(nom)
    r = {"geometria": nom, "parte": parte, "partes": partes, "ordenes": 0, "sin_tercer_punto": 0,
         "con_pila": 0, "fallas": []}
    t0 = time.time()
    nombre = os.path.join(AQUI, "registros", "exh_%s_%d_%d.json" % (nom, parte, partes))
    for i, perm in enumerate(itertools.permutations(range(m))):
        if i % partes != parte:
            continue
        rango = list(perm)
        r["ordenes"] += 1
        o = orden_pa_rangos(m, R, rango)
        if o is None:
            r["sin_tercer_punto"] += 1
            continue
        if vivos_dom(pisos_de_orden(m, R, o), rango)[0]:
            r["con_pila"] += 1
        else:
            r["fallas"].append(rango)
            print("FALLA", rango, flush=True)
        if r["ordenes"] % 5000 == 0:
            r["seg"] = round(time.time() - t0, 1)
            json.dump(r, open(nombre, "w"))
    r["seg"] = round(time.time() - t0, 1)
    json.dump(r, open(nombre, "w"), indent=1)
    print({k: (len(v) if isinstance(v, list) else v) for k, v in r.items()})


if __name__ == "__main__":
    main()
