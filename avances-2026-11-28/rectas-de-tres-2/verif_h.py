"""Control del Teorema D contra h.

Toma pesos casi iguales con w0 >= (m - 2) D. w0 es el peso minimo y D la diferencia maxima.
Arma la pila por dominancia de rangos con Pa. Comprueba el anidamiento numerico.
Verifica el ideal contra h: cierre, pureza y conteo por grado.
Uso: python3 verif_h.py pruebas semilla
"""
import json
import os
import random
import sys

from dominio import AQUI, orden_r1_rangos, pila_dom, pisos_de_orden, tabla_rectas
from vivos import geometrias
from nucleo import anidada, verificar_pila


def main():
    pruebas, sem = int(sys.argv[1]), int(sys.argv[2])
    rng = random.Random(sem)
    r = {"pruebas": 0, "anidadas": 0, "ideal_ok": 0, "malas": []}
    for i in range(pruebas):
        nom = rng.choice(["fano", "ag23", "subag", "sub13"])
        m, R = geometrias(nom, rng)
        D = rng.choice([1, 2, 3])
        w0 = (m - 2) * D + rng.randint(0, 2)
        a = [w0 + rng.randint(0, D) for _ in range(m)]
        orden_r = sorted(range(m), key=lambda x: (-a[x], x))
        rango = [0] * m
        for k, x in enumerate(orden_r):
            rango[x] = k
        otros = tabla_rectas(m, R)
        h1, h2 = orden_r[0], orden_r[1]
        p1 = otros[h1][h2][0] if otros[h1][h2] else h1
        P = pisos_de_orden(m, R, orden_r1_rangos(m, R, rango, p1))
        ords = pila_dom(P, rango)
        r["pruebas"] += 1
        if ords is None:
            r["malas"].append({"m": m, "rectas": R, "pesos": a, "motivo": "sin pila"})
            continue
        pila = [(P[s][0], tuple(sum(a[x] for x in P[s][1][j]) for j in o)) for s, o in enumerate(ords)]
        if not anidada(pila, a):
            r["malas"].append({"m": m, "rectas": R, "pesos": a, "motivo": "no anida"})
            continue
        r["anidadas"] += 1
        v = verificar_pila(m, R, a, pila)
        if v == "ok":
            r["ideal_ok"] += 1
        else:
            r["malas"].append({"m": m, "rectas": R, "pesos": a, "motivo": v})
        print(i, nom, m, sum(a), v, flush=True)
    json.dump(r, open(os.path.join(AQUI, "registros", "verif_h_%d.json" % sem), "w"), indent=1)
    print({k: (len(v) if k == "malas" else v) for k, v in r.items()})


if __name__ == "__main__":
    main()
