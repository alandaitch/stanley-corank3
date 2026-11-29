"""Control contra h de los arboles de subconos de AG(2,3).

Para cada orden de rangos con cortes, toma pesos al azar con ese orden (valores de 1 a 15, con empates permitidos
solo si respetan el orden). Elige la hoja por los signos de los cortes. Verifica anidamiento e ideal contra h.
Uso: python3 verif_arboles.py pesos_por_orden semilla
"""
import json
import os
import random
import sys

from dominio import AQUI, orden_r1_rangos, pisos_de_orden
from vivos import geometrias
from nucleo import anidada, verificar_pila


def de_lista(t):
    if t[0] == "hoja":
        return ("hoja", t[1], [tuple(o) for o in t[2]])
    return ("corte", dict((int(x), c) for x, c in t[1]), de_lista(t[2]), de_lista(t[3]))


def main():
    n, sem = int(sys.argv[1]), int(sys.argv[2])
    rng = random.Random(sem)
    from exh_cono import hoja_de
    m, R = geometrias("ag23")
    datos = json.load(open(os.path.join(AQUI, "registros", "cono_ag23_orbitas.json")))
    r = {"pruebas": 0, "anidadas": 0, "ideal_ok": 0, "hojas_usadas": 0, "malas": []}
    for caso in datos["arboles"]:
        rango, arbol = caso["rango"], de_lista(caso["arbol"])
        por = sorted(range(m), key=lambda x: rango[x])
        usadas = set()
        for _ in range(n):
            v = sorted((rng.randint(1, 15) for _ in range(m)), reverse=True)
            a = [0] * m
            for k, x in enumerate(por):
                a[x] = v[k]
            _, p1, ords = hoja_de(arbol, a)
            usadas.add((p1, tuple(ords[0])))
            P = pisos_de_orden(m, R, orden_r1_rangos(m, R, rango, p1))
            pila = [(P[s][0], tuple(sum(a[z] for z in P[s][1][j]) for j in o)) for s, o in enumerate(ords)]
            r["pruebas"] += 1
            if not anidada(pila, a):
                r["malas"].append({"rango": rango, "pesos": a, "motivo": "no anida"})
                continue
            r["anidadas"] += 1
            v2 = verificar_pila(m, R, a, pila)
            r["ideal_ok"] += v2 == "ok"
            if v2 != "ok":
                r["malas"].append({"rango": rango, "pesos": a, "motivo": v2})
        r["hojas_usadas"] += len(usadas)
    json.dump(r, open(os.path.join(AQUI, "registros", "verif_arboles_%d.json" % sem), "w"), indent=1)
    print({k: (len(v) if k == "malas" else v) for k, v in r.items()})


if __name__ == "__main__":
    main()
