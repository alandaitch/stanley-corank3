"""Valida buscador.py contra pilas.py (estrategia) en casos chicos.

Compara la decision con primer centro fijo y con primer centro libre, en los modos L y A.
El primer centro fijo produce casos negativos.
Verifica contra h el ideal de una muestra de pilas halladas.
Uso: python3 validar.py <instancias> <semilla>
"""
import json
import os
import pickle
import random
import sys

from buscador import Busca, buscar, verificar_pila
from geometrias import AQUI, RAIZ
sys.path.insert(0, os.path.join(AQUI, "..", "estrategia"))
from geom import Geo, hvec_recursivo  # noqa: E402
from pilas import Buscador, ideal_de_pila, verificar_ideal  # noqa: E402


def main():
    N = int(sys.argv[1])
    rng = random.Random(int(sys.argv[2]))
    cat = pickle.load(open(os.path.join(RAIZ, "catalog3_10.pkl"), "rb"))
    res = {"comparaciones": 0, "discrepancias": [], "negativos": 0, "verificadas": 0,
           "verificacion_mala": []}
    for t in range(N):
        m = rng.choice([5, 6, 7, 8])
        R = [tuple(L) for L in rng.choice(cat[m])]
        modo_p = rng.choice(["u3", "u5", "casi", "uno"])
        if modo_p == "u3":
            a = [rng.randint(1, 3) for _ in range(m)]
        elif modo_p == "u5":
            a = [rng.randint(1, 5) for _ in range(m)]
        elif modo_p == "uno":
            a = [1] * m
        else:
            C = rng.choice([6, 10, 40])
            a = [C + e for e in rng.sample(range(C // 2 + m), m)]
        g = Geo(m, R, a)
        for modo in ("L", "A"):
            rf = "linea" if modo == "L" else "any"
            for primero in [None] + list(range(m)):
                B = Buscador(g, rc="any", rg="any", rf=rf, primero=primero)
                p1 = B.resolver()
                e2, p2 = Busca(m, R, a, modo).buscar(primero=primero)
                if primero is None:
                    e3, p3 = buscar(m, R, a, modo)
                    if e3 != e2:
                        res["discrepancias"].append([m, R, a, modo, "por recta"])
                    if p3 is not None and verificar_pila(m, R, a, p3, modo) != "ok":
                        res["verificacion_mala"].append([m, R, a, modo, "por recta"])
                res["comparaciones"] += 1
                if (p1 is not None) != (e2 == "si"):
                    res["discrepancias"].append([m, R, a, modo, primero])
                if p1 is None:
                    res["negativos"] += 1
                if p2 is not None:
                    v = verificar_pila(m, R, a, p2, modo)
                    if v != "ok":
                        res["verificacion_mala"].append([m, R, a, modo, v])
                    if primero is None and rng.random() < 0.3 and g.n <= 60:
                        h = hvec_recursivo(g)
                        vi = verificar_ideal(ideal_de_pila(g, p2), h)
                        res["verificadas"] += 1
                        if vi != "ok":
                            res["verificacion_mala"].append([m, R, a, modo, vi])
    print(json.dumps({k: (v if not isinstance(v, list) else len(v)) for k, v in res.items()}))
    os.makedirs(os.path.join(AQUI, "registros"), exist_ok=True)
    json.dump(res, open(os.path.join(AQUI, "registros", "validar_%s.json" % sys.argv[2]), "w"),
              indent=1)


if __name__ == "__main__":
    main()
