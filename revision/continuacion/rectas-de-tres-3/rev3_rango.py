"""Regla de primer centro por rango fijo en Fano.
Para cada estructura de rangos (30) y cada rango r: pila D propia; si no hay, busca pesos numericos
casi iguales (y generales) del cono donde el centro de rango r no tenga pila real anidada.
Uso: python3 rev3_rango.py muestras semilla
"""
import itertools
import json
import random
import sys

from rev3_lib import buscar, compat_dom, compat_numerica, fano, orden_borrado, pisos


def main():
    K, sem = int(sys.argv[1]), int(sys.argv[2])
    g = fano()
    m = 7
    rnd = random.Random(sem)
    vistos = {}
    for perm in itertools.permutations(range(m)):
        rango = list(perm)
        clave = tuple(sorted(tuple(sorted(rango[x] for x in t)) for t in g.ternas))
        if clave not in vistos:
            vistos[clave] = rango
    print("estructuras", len(vistos))
    res = {"estructuras": len(vistos), "falla_D_por_rango": [0] * m, "casos": []}
    for clave, rango in sorted(vistos.items()):
        pr = sorted(range(m), key=lambda x: rango[x])
        for r in range(m):
            p1 = pr[r]
            P = pisos(g, orden_borrado(g, p1, rango))
            if buscar(P, compat_dom(P, rango)) is not None:
                continue
            res["falla_D_por_rango"][r] += 1
            caso = {"rectas_rangos": clave, "r": r, "ci_fallas": [], "gen_fallas": [], "ci_n": 0, "gen_n": 0}
            for it in range(K):
                D = rnd.choice([1, 2, 3, 5, 10, 30])
                eps = sorted(rnd.sample(range(0, 7 * D + 1), 7), reverse=True)
                eps = [e - eps[-1] for e in eps]
                w0 = 5 * eps[0] + 1 + rnd.randrange(2)
                a = [0] * m
                for k, x in enumerate(pr):
                    a[x] = w0 + eps[k]
                caso["ci_n"] += 1
                if buscar(P, compat_numerica(P, a)) is None:
                    caso["ci_fallas"].append(a)
                vals = sorted(rnd.sample(range(1, 61), 7), reverse=True)
                a = [0] * m
                for k, x in enumerate(pr):
                    a[x] = vals[k]
                caso["gen_n"] += 1
                if buscar(P, compat_numerica(P, a)) is None:
                    caso["gen_fallas"].append(a)
            print(clave, "r", r, "CI fallas", len(caso["ci_fallas"]), "de", K, "gen fallas", len(caso["gen_fallas"]),
                  caso["ci_fallas"][:1], flush=True)
            res["casos"].append(caso)
    print("falla D por rango", res["falla_D_por_rango"])
    json.dump(res, open("rango_fano_%d.json" % sem, "w"), indent=1)


if __name__ == "__main__":
    main()
