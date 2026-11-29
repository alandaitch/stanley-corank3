"""Control del Teorema U contra h, con pesos generales chicos.

Toma una geometria (catalogo de 5 a 8 puntos, Fano o AG(2,3)) y pesos al azar de 1 a 9, con empates.
Ordena por (peso decreciente, numero). Busca una pila uniforme; si no hay, un arbol de subconos (cono.py). Comprueba el anidamiento y el ideal contra h.
Uso: python3 verif_unif.py pruebas semilla
"""
import json
import os
import random
import sys

from dominio import AQUI, orden_r1_rangos, pisos_de_orden
from uniforme import pila_uniforme
from vivos import geometrias
from nucleo import anidada, verificar_pila, rango3
sys.path.insert(0, os.path.join(AQUI, "..", "estrategia"))
from geom import catalogo  # noqa: E402


def main():
    n, sem = int(sys.argv[1]), int(sys.argv[2])
    rng = random.Random(sem)
    cat = []
    for m in range(5, 9):
        cat += [(m, [tuple(L) for L in b]) for b in catalogo(m) if all(len(L) <= 3 for L in b) and rango3(m, b)]
    r = {"pruebas": 0, "anidadas": 0, "ideal_ok": 0, "malas": []}
    for i in range(n):
        x = rng.random()
        m, R = geometrias("fano") if x < 0.25 else geometrias("ag23") if x < 0.4 else rng.choice(cat)
        tope = rng.choice([3, 5, 9])
        a = [rng.randint(1, tope) for _ in range(m)]
        orden = sorted(range(m), key=lambda z: (-a[z], z))
        rango = [0] * m
        for k, z in enumerate(orden):
            rango[z] = k
        hallada = None
        for p1 in range(m):
            P = pisos_de_orden(m, R, orden_r1_rangos(m, R, rango, p1))
            ords = pila_uniforme(P, rango)
            if ords is not None:
                hallada = (P, ords)
                break
        if hallada is None:
            from cono import certificar
            from exh_cono import hoja_de
            arbol = certificar(m, R, rango, prof=4)
            if arbol is not None:
                _, p1, ords = hoja_de(arbol, a)
                hallada = (pisos_de_orden(m, R, orden_r1_rangos(m, R, rango, p1)), ords)
                r["con_cortes"] = r.get("con_cortes", 0) + 1
        r["pruebas"] += 1
        if hallada is None:
            r["malas"].append({"m": m, "rectas": R, "pesos": a, "motivo": "sin pila uniforme"})
            continue
        P, ords = hallada
        pila = [(P[s][0], tuple(sum(a[z] for z in P[s][1][j]) for j in o)) for s, o in enumerate(ords)]
        if not anidada(pila, a):
            r["malas"].append({"m": m, "rectas": R, "pesos": a, "motivo": "no anida"})
            continue
        r["anidadas"] += 1
        v = verificar_pila(m, R, a, pila)
        r["ideal_ok"] += v == "ok"
        if v != "ok":
            r["malas"].append({"m": m, "rectas": R, "pesos": a, "motivo": v})
    json.dump(r, open(os.path.join(AQUI, "registros", "verif_unif_%d.json" % sem), "w"), indent=1)
    print({k: (len(v) if k == "malas" else v) for k, v in r.items()})


if __name__ == "__main__":
    main()
