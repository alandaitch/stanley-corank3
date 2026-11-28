"""Verifica contra h los ideales de una muestra de pilas halladas con pesos casi iguales.

Los pesos son chicos para que el ideal quepa en memoria: a_p = C + e_p con C = suma(e) + 1.
Ese C cumple la hipotesis del hecho H5. Los desvios no son genericos.
Chequeo: cierre, pureza y conteo por grado (pilas.verificar_ideal).
Uso: python3 verif_h.py <semilla>
"""
import json
import os
import random
import sys

from buscador import buscar, verificar_pila
from geometrias import AQUI, ag23, catalogo_largas, pg23
sys.path.insert(0, os.path.join(AQUI, "..", "estrategia"))
from geom import Geo, hvec_recursivo, hvec_subsets  # noqa: E402
from pilas import ideal_de_pila, verificar_ideal  # noqa: E402


def main():
    rng = random.Random(int(sys.argv[1]))
    plan = [(catalogo_largas(7), 10, 7), (catalogo_largas(8), 10, 8), (catalogo_largas(9), 6, 4),
            ([ag23()], 4, 3), ([pg23()], 3, 2)]
    res = {"verificadas": 0, "ok": 0, "fallas": [], "h_dos_metodos": 0}
    for geos, k, rango in plan:
        for _ in range(k):
            m, R = rng.choice(geos)
            eps = [rng.randrange(rango) for _ in range(m)]
            C = sum(eps) + 1
            a = [C + e for e in eps]
            g = Geo(m, R, a)
            h = hvec_recursivo(g)
            if m <= 8 and g.n <= 200:
                assert h == hvec_subsets(g)
                res["h_dos_metodos"] += 1
            for modo in ("L", "A"):
                e, p = buscar(m, R, a, modo, segundos=30)
                if e != "si":
                    res["fallas"].append([m, R, a, modo, e])
                    continue
                v1 = verificar_pila(m, R, a, p, modo)
                v2 = verificar_ideal(ideal_de_pila(g, p), h)
                res["verificadas"] += 1
                res["ok"] += (v1 == "ok" and v2 == "ok")
                if v1 != "ok" or v2 != "ok":
                    res["fallas"].append([m, R, a, modo, v1, v2])
                print(m, modo, g.n, v1, v2, flush=True)
    print(json.dumps({k: (v if not isinstance(v, list) else len(v)) for k, v in res.items()}))
    json.dump(res, open(os.path.join(AQUI, "registros", "verif_h_%s.json" % sys.argv[1]), "w"),
              indent=1)


if __name__ == "__main__":
    main()
