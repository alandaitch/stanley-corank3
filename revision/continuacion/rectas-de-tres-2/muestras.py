"""Muestras numéricas del cono de rangos para las fallas por dominancia.

Para un orden de rangos y una variante de Pa, toma pesos con (CI) y rangos estrictos.
Decide con el buscador exacto geo2.buscar_pila si hay pila.
Uso: python3 muestras.py caso muestras semilla   (caso: b10, t3a9)
"""
import json
import os
import random
import sys
import time

from geo2 import Geo, orden_r1, pisos, buscar_pila, es_pila_anidada

CASOS = {
    "b10": (10, [(1, 2, 9), (1, 3, 8), (1, 4, 7), (1, 5, 6), (2, 3, 7), (2, 4, 6), (2, 5, 8), (3, 4, 5),
                 (3, 6, 9), (4, 8, 9), (5, 7, 9), (6, 7, 8)], [1, 3, 9, 6, 7, 2, 4, 8, 0, 5], "B"),
    "t3a9": (9, [(0, 1, 8), (2, 3, 8), (2, 4, 7), (2, 5, 6), (3, 4, 6), (3, 5, 7), (4, 5, 8), (6, 7, 8)],
             [7, 0, 3, 5, 2, 6, 8, 4, 1], "tercero"),
}


def main():
    caso, n, sem = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
    m, ternas, rango, var = CASOS[caso]
    geo = Geo(m, ternas)
    rng = random.Random(sem)
    por_rango = sorted(range(m), key=lambda x: rango[x])
    h1, h2 = por_rango[0], por_rango[1]
    z = geo.tercero.get((h1, h2))
    p1 = z if var == "tercero" else (h1 if var == "A" else h2)
    out = []
    for i in range(n):
        D = rng.choice([m, 2 * m, 50, 200, 1000])
        vals = sorted(rng.sample(range(D + 1), m), reverse=True)
        vals = [v - vals[-1] for v in vals]
        D = vals[0]
        w0 = (m - 2) * D + 1
        a = [0] * m
        for r, x in enumerate(por_rango):
            a[x] = w0 + vals[r]
        orden = orden_r1(geo, a, p1)
        t0 = time.time()
        pila, conteo = buscar_pila(a, pisos(geo, orden), orden)
        ok = pila is not None and es_pila_anidada(geo, a, orden, pila)
        print(caso, "pesos", a, "orden", orden, "pila:", pila is not None, "control:", ok, "vivos", conteo,
              "%.1fs" % (time.time() - t0), flush=True)
        out.append({"pesos": a, "pila": pila is not None, "vivos": conteo})
    json.dump(out, open(os.path.join(os.path.dirname(os.path.abspath(__file__)),
                                     "muestras_%s_%d.json" % (caso, sem)), "w"), indent=1)


if __name__ == "__main__":
    main()
