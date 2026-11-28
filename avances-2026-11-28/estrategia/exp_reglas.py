"""Experimento 1: que reglas de pila sobreviven en todas las geometrias chicas.

Uso: python3 exp_reglas.py m pesomax [ordenes]
Recorre todas las geometrias simples de rango 3 con m puntos (catalogo completo)
y todos los vectores de pesos en {1..pesomax}^m.
Con 'ordenes' tambien prueba cada orden de borrado prescrito (caro).
"""
import itertools
import json
import sys
import time

from geom import Geo, catalogo, hvec_subsets
from pilas import Buscador, ideal_de_pila, verificar_ideal

VARIANTES = {
    "A": dict(),
    "grupos_desc": dict(rg="desc"),
    "grupos_asc": dict(rg="asc"),
    "centro_desc": dict(rc="desc"),
    "centro_desc_1libre": dict(rc="desc1"),
    "centro_asc": dict(rc="asc"),
    "centro_desc+grupos_desc": dict(rc="desc", rg="desc"),
    "final_masa_max": dict(rf="max"),
    "final_masa_max+grupos_desc": dict(rf="max", rg="desc"),
}


def main():
    m, wmax = int(sys.argv[1]), int(sys.argv[2])
    ordenes = len(sys.argv) > 3
    cat = catalogo(m)
    fallas = {k: 0 for k in VARIANTES}
    fallas["todo_primer_centro"] = 0
    fallas["todo_orden_de_borrado"] = 0
    ejemplos = {}
    total = 0
    verif = 0
    t0 = time.time()
    for gi, big in enumerate(cat):
        for a in itertools.product(range(1, wmax + 1), repeat=m):
            g = Geo(m, big, a)
            total += 1
            for k, kw in VARIANTES.items():
                p = Buscador(g, **kw).resolver()
                if p is None:
                    fallas[k] += 1
                    ejemplos.setdefault(k, (gi, big, a))
                elif k == "A" and total % 50 == 1:
                    h = hvec_subsets(g)
                    assert verificar_ideal(ideal_de_pila(g, p), h) == "ok"
                    verif += 1
            okp = all(Buscador(g, primero=j).resolver() is not None for j in range(m))
            if not okp:
                fallas["todo_primer_centro"] += 1
                ejemplos.setdefault("todo_primer_centro", (gi, big, a))
            if ordenes:
                oko = True
                vistos = set()
                for o in itertools.permutations(range(m)):
                    # el orden solo importa hasta que el resto es colineal
                    Q = (1 << m) - 1
                    pref = []
                    for j in o:
                        Q &= ~(1 << j)
                        pref.append(j)
                        if g.collinear(Q):
                            break
                    pref = tuple(pref)
                    if pref in vistos:
                        continue
                    vistos.add(pref)
                    if Buscador(g, rc="fijo", orden=list(pref)).resolver() is None:
                        oko = False
                        break
                if not oko:
                    fallas["todo_orden_de_borrado"] += 1
                    ejemplos.setdefault("todo_orden_de_borrado", (gi, big, a, list(pref)))
    out = dict(m=m, pesomax=wmax, geometrias=len(cat), instancias=total,
               ideales_verificados=verif, fallas=fallas, primer_ejemplo=ejemplos,
               segundos=round(time.time() - t0, 1), ordenes=ordenes)
    print(json.dumps(out, ensure_ascii=False))


if __name__ == "__main__":
    main()
