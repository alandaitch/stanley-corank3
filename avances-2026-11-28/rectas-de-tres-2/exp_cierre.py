"""Experimento C1: cierre de la clase "admite" con pesos numericos casi iguales.

Un orden del piso s admite si tiene algun orden superior anidado.
Cierre en el piso s: todo orden que admite tiene un superior anidado que tambien admite.
Reglas del primer centro: pa, max (rango 0), azar, min.
Uso: python3 exp_cierre.py pruebas_por_geometria semilla
"""
import itertools
import json
import os
import random
import sys

from vivos import AQUI, cortes, geometrias, orden_desde, orden_pa, pesos_casi, pisos_de_orden, superiores


def admite_set(a, P, s):
    bl, bl2, tau = P[s][1], P[s + 1][1], a[P[s + 1][0]]
    return {o for o in itertools.permutations(range(len(bl)))
            if next(superiores(a, bl2, cortes(a, [bl[i] for i in o]), tau), None) is not None}


def main():
    n, sem = int(sys.argv[1]), int(sys.argv[2])
    rng = random.Random(sem)
    res = {}
    for regla in ["pa", "max", "azar", "min"]:
        c = {"piso1": [0, 0], "pisos2": [0, 0], "ejemplos": []}
        for nom in ["fano", "ag23", "subag", "sub13", "sts13"]:
            for _ in range(n if nom != "sts13" else max(1, n // 5)):
                m, R = geometrias(nom, rng)
                a = pesos_casi(m, rng)
                r = sorted(range(m), key=lambda x: -a[x])
                if regla == "pa":
                    o = orden_pa(m, R, a)
                    if o is None:
                        continue
                else:
                    o = orden_desde(m, R, a, {"max": r[0], "min": r[-1], "azar": rng.randrange(m)}[regla])
                P = pisos_de_orden(m, R, o)
                k = len(P)
                if k < 3:
                    continue
                adm = [admite_set(a, P, s) for s in range(k - 1)]
                for s in range(k - 2):
                    bl, bl2, tau = P[s][1], P[s + 1][1], a[P[s + 1][0]]
                    clave = "piso1" if s == 0 else "pisos2"
                    for O in adm[s]:
                        c[clave][0] += 1
                        ci = cortes(a, [bl[i] for i in O])
                        if not any(o2 in adm[s + 1] for o2 in superiores(a, bl2, ci, tau)):
                            c[clave][1] += 1
                            if s > 0 and len(c["ejemplos"]) < 10:
                                c["ejemplos"].append({"m": m, "rectas": R, "pesos": a, "orden": o, "piso": s + 1})
        res[regla] = c
        print(regla, "piso1 [ordenes, sin sucesor]", c["piso1"], "pisos>=2", c["pisos2"], flush=True)
    json.dump(res, open(os.path.join(AQUI, "registros", "cierre_%d.json" % sem), "w"), indent=1)


if __name__ == "__main__":
    main()
