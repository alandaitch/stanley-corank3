"""Control del Teorema D9 contra h: catalogo de 9 puntos, pesos casi iguales chicos con (CI).

Elige geometria y pesos al azar con w0 > 7 D. Ordena por (peso decreciente, numero).
Busca una pila D: primero Pa, despues los demas centros. Comprueba anidamiento e ideal contra h.
Uso: python3 verif_h9.py pruebas semilla
"""
import json
import os
import random
import sys

from dominio import AQUI, orden_r1_rangos, pila_dom, pisos_de_orden, tabla_rectas
from nucleo import anidada, verificar_pila, rango3
sys.path.insert(0, os.path.join(AQUI, "..", "estrategia"))
from geom import catalogo  # noqa: E402


def probar(m, R, a, r):
    orden = sorted(range(m), key=lambda z: (-a[z], z))
    rango = [0] * m
    for k, z in enumerate(orden):
        rango[z] = k
    otros = tabla_rectas(m, R)
    t = otros[orden[0]][orden[1]]
    centros = ([t[0]] if t else [orden[0], orden[1]]) + orden[::-1]
    for p1 in centros:
        P = pisos_de_orden(m, R, orden_r1_rangos(m, R, rango, p1))
        ords = pila_dom(P, rango)
        if ords is not None:
            break
    r["pruebas"] += 1
    if ords is None:
        r["malas"].append({"rectas": R, "pesos": a, "motivo": "sin pila D"})
        return
    pila = [(P[s][0], tuple(sum(a[z] for z in P[s][1][j]) for j in o)) for s, o in enumerate(ords)]
    if not anidada(pila, a):
        r["malas"].append({"rectas": R, "pesos": a, "motivo": "no anida"})
        return
    r["anidadas"] += 1
    v = verificar_pila(m, R, a, pila)
    r["ideal_ok"] += v == "ok"
    if v != "ok":
        r["malas"].append({"rectas": R, "pesos": a, "motivo": v})


def main():
    n, sem = int(sys.argv[1]), int(sys.argv[2])
    rng = random.Random(sem)
    m = 9
    geos = [[tuple(L) for L in b] for b in catalogo(m) if all(len(L) <= 3 for L in b) and rango3(m, b)]
    r = {"pruebas": 0, "anidadas": 0, "ideal_ok": 0, "malas": []}
    for i in range(n):
        R = rng.choice(geos)
        D = rng.choice([1, 2])
        w0 = 7 * D + 1
        a = [w0 + rng.randint(0, D) for _ in range(m)]
        probar(m, R, a, r)
    json.dump(r, open(os.path.join(AQUI, "registros", "verif_h9_%d.json" % sem), "w"), indent=1)
    print({k: (len(v) if k == "malas" else v) for k, v in r.items()})


if __name__ == "__main__":
    main()
