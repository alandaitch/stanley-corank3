"""Experimento E5: Pa en sistemas de Steiner triples, modelo de dominancia.

En un sistema de Steiner triple la recta h1 h2 siempre tiene tercer punto.
Mide si Pa tiene pila D para ordenes de rangos al azar. Si falla, prueba los demas primeros centros.
Uso: python3 exp_sts_pa.py geometria pruebas semilla
"""
import json
import os
import random
import sys
import time

from dominio import AQUI, Limite, orden_pa_rangos, orden_r1_rangos, pila_dom, pisos_de_orden
from vivos import geometrias


def main():
    nom, n, sem = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
    rng = random.Random(sem)
    m, R = geometrias(nom, rng)
    r = {"geometria": nom, "hechas": 0, "pa_ok": 0, "pa_falla": [], "pa_limite": 0, "libre_falla": []}
    t0 = time.time()
    nombre = os.path.join(AQUI, "registros", "sts_pa_%s_%d.json" % (nom, sem))
    for i in range(n):
        rango = list(range(m))
        rng.shuffle(rango)
        try:
            ok = pila_dom(pisos_de_orden(m, R, orden_pa_rangos(m, R, rango)), rango, 500000) is not None
        except Limite:
            r["pa_limite"] += 1
            ok = None
        if ok:
            r["pa_ok"] += 1
        elif ok is False:
            r["pa_falla"].append(rango)
            print("FALLA PA", rango, flush=True)
            otro = None
            for p1 in range(m):
                try:
                    if pila_dom(pisos_de_orden(m, R, orden_r1_rangos(m, R, rango, p1)), rango, 500000):
                        otro = p1
                        break
                except Limite:
                    pass
            if otro is None:
                r["libre_falla"].append(rango)
                print("SIN CENTRO", rango, flush=True)
        r["hechas"] = i + 1
        r["seg"] = round(time.time() - t0, 1)
        if i % 10 == 9:
            json.dump(r, open(nombre, "w"), indent=1)
    json.dump(r, open(nombre, "w"), indent=1)
    print(nom, {k: (len(v) if isinstance(v, list) else v) for k, v in r.items()})


if __name__ == "__main__":
    main()
