"""Cruza buscador.py (recta final prescrita) con segundo.py (fuerza bruta).

Cada instancia prueba cada recta final L con a lo sumo 6 puntos fuera de L.
Tambien cruza ordenes de borrado prescritos al azar. Ahi aparecen casos negativos.
Uso: python3 validar2.py <instancias> <semilla>
"""
import json
import os
import random
import sys

from buscador import Busca, verificar_pila
from geometrias import AQUI, catalogo_largas
from pesos import con_base, desvios
import segundo


def main():
    N = int(sys.argv[1])
    rng = random.Random(int(sys.argv[2]))
    cats = {m: catalogo_largas(m) for m in (7, 8, 9)}
    res = {"comparaciones": 0, "negativos": 0, "ordenes": 0, "ordenes_negativos": 0,
           "discrepancias": []}
    for _ in range(N):
        m = rng.choice([7, 8, 9])
        _, R = rng.choice(cats[m])
        if rng.random() < 0.5:
            a = [rng.randint(1, 4) for _ in range(m)]
        else:
            a = con_base(desvios(m, R, rng, rng.choice(["azar", "super", "recta"])))
        linea, todas = segundo.preparar(m, R)
        for L in todas:
            if m - len(L) > 6:
                continue
            msk = sum(1 << x for x in L)
            e1, p1 = Busca(m, R, a, "L", recta=msk).buscar()
            e2, _ = segundo.decidir(m, R, a, solo_recta=L)
            res["comparaciones"] += 1
            res["negativos"] += not e2
            if (e1 == "si") != e2:
                res["discrepancias"].append([m, R, a, sorted(L)])
            if p1 is not None:
                assert verificar_pila(m, R, a, p1, "L") == "ok"
            fuera = [x for x in range(m) if x not in L]
            for _t in range(3):
                rng.shuffle(fuera)
                e3, p3 = Busca(m, R, a, "L", recta=msk, orden=list(fuera)).buscar()
                e4 = segundo.anida_orden(segundo.pisos_de_orden(m, a, linea, L, fuera))
                res["ordenes"] += 1
                res["ordenes_negativos"] += not e4
                if (e3 == "si") != e4:
                    res["discrepancias"].append([m, R, a, sorted(L), list(fuera)])
    print(json.dumps({k: (v if not isinstance(v, list) else len(v)) for k, v in res.items()}))
    json.dump(res, open(os.path.join(AQUI, "registros", "validar2_%s.json" % sys.argv[2]), "w"),
              indent=1)


if __name__ == "__main__":
    main()
