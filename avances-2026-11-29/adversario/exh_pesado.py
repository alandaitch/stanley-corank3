"""Exhaustivo de todas las palabras con un punto pesado (incluye las que separan sus copias).

Uso: python3 exh_pesado.py <segundos totales>. Reanuda desde el registro.
Familias: 4 puntos con pesos (k,1,1,1), (k,2,1,1), (k,2,2,1); 5 puntos con (k,1,1,1,1), (k,2,1,1,1).
k va de 4 a 7. Todas las geometrías del catálogo y toda posición del punto pesado.
"""
import itertools
import json
import os
import sys
import time

from exh_trop import AQUI, Exh, catalogo


def main():
    fin = time.time() + float(sys.argv[1])
    ruta = os.path.join(AQUI, "registros", "trop_exh_pesado.jsonl")
    hechos = set()
    if os.path.exists(ruta):  # reanuda: salta los casos ya registrados
        for line in open(ruta):
            d = json.loads(line)
            if "a" in d:
                hechos.add((json.dumps(d["R"]), tuple(d["a"])))
    fo = open(ruta, "a")
    tot = [0, 0]
    casos = 0
    for m, resto in ((4, (1, 1, 1)), (4, (2, 1, 1)), (4, (2, 2, 1)), (5, (1, 1, 1, 1)), (5, (2, 1, 1, 1))):
        for k in range(4, 8):
            for R in catalogo(m):
                for pos in range(m):
                    a = list(resto)
                    a.insert(pos, k)
                    if (json.dumps(R), tuple(a)) in hechos:
                        continue
                    if time.time() > fin:
                        print(json.dumps({"cortado": True, "casos": casos, "con": tot[0], "sin": tot[1]}))
                        return
                    E = Exh(m, R, a)
                    si, no = E.todo()
                    tot[0] += si
                    tot[1] += no
                    casos += 1
                    fo.write(json.dumps({"R": R, "a": a, "con": si, "sin": no, "muertos": E.muertos[:10]}) + "\n")
                    fo.flush()
                    if no:
                        print("SIN PILA", R, a, E.muertos[:5], flush=True)
        print("familia", m, resto, "casos", casos, "con", tot[0], "sin", tot[1], flush=True)
    print(json.dumps({"completo": True, "casos": casos, "con": tot[0], "sin": tot[1]}))


if __name__ == "__main__":
    main()
