"""Experimento D1: pilas por dominancia de rangos con Pa.

Para cada instancia: geometria y orden de rangos al azar.
Mide: existencia de pila con Pa; cierre (vivos = admiten) en pisos 2 o mas;
existencia con primer centro de rango 0.
Uso: python3 exp_dom.py geometria pruebas semilla
"""
import json
import os
import random
import sys
import time

from dominio import (AQUI, admite_dom, orden_pa_rangos, orden_r1_rangos, pisos_de_orden, vivos_dom)
from vivos import geometrias


def main():
    nom, pruebas, sem = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
    rng = random.Random(sem)
    r = {"geometria": nom, "hechas": 0, "pa": 0, "pa_fallas": [], "cierre_pisos": 0, "cierre_fallas": [],
         "max": 0, "max_fallas": 0}
    t0 = time.time()
    nombre = os.path.join(AQUI, "registros", "dom_%s_%d.json" % (nom, sem))
    for i in range(pruebas):
        m, R = geometrias(nom, rng)
        rango = list(range(m))
        rng.shuffle(rango)
        o = orden_pa_rangos(m, R, rango)
        if o is not None:
            P = pisos_de_orden(m, R, o)
            v = vivos_dom(P, rango)
            r["pa"] += 1
            if not v[0]:
                r["pa_fallas"].append({"m": m, "rectas": R, "rango": rango})
                print("FALLA PA", m, R, rango, flush=True)
            for s in range(1, len(P) - 1):
                r["cierre_pisos"] += 1
                if admite_dom(P, rango, s) != v[s]:
                    r["cierre_fallas"].append({"m": m, "rectas": R, "rango": rango, "piso": s + 1})
                    print("FALLA CIERRE", m, R, rango, s + 1, flush=True)
        p1 = min(range(m), key=lambda x: rango[x])
        P = pisos_de_orden(m, R, orden_r1_rangos(m, R, rango, p1))
        r["max"] += 1
        if not vivos_dom(P, rango)[0]:
            r["max_fallas"] += 1
        r["hechas"] = i + 1
        r["seg"] = round(time.time() - t0, 1)
        if i % 20 == 19 or i == pruebas - 1:
            json.dump(r, open(nombre, "w"), indent=1)
    print(nom, {k: (len(v) if isinstance(v, list) else v) for k, v in r.items()})


if __name__ == "__main__":
    main()
