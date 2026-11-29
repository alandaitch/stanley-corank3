"""Búsqueda exhaustiva de pesos en {1..K} sobre geometrías elegidas del catálogo de 10 puntos.

Uso: python3 exh.py <K> <desde> <hasta> <hora fin HH:MM UTC>
Elige las geometrías con más rectas de 4 o 5 puntos (orden por puntaje, índices desde..hasta).
Para cada vector de pesos decide A_L con búsqueda completa (plazo 5 s por recta).
Reduce por automorfismos: solo recorre vectores mínimos en su órbita (orden lexicográfico).
Registra todo caso 'no' o 'limite'. Un 'no' de esta búsqueda es completo.
"""
import itertools
import json
import os
import sys
import time

from nucleo import AQUI, Busca, Geo, cat, existe
from adv import hora_fin


def puntaje(R):
    """Rectas de 4 o 5 puntos valen 10, rectas de 3 valen 1. Rectas de 6 o más excluyen."""
    if any(len(L) >= 6 for L in R):
        return -1
    return sum(10 if len(L) >= 4 else 1 for L in R)


def automorfismos(m, R):
    """Permutaciones que preservan las rectas grandes (fuerza bruta con poda por rectas)."""
    S = {frozenset(L) for L in R}
    pares = {}
    for L in R:
        for x, y in itertools.combinations(L, 2):
            pares[(x, y)] = pares[(y, x)] = frozenset(L)
    out = []

    def col(x, y, z):
        L = pares.get((x, y))
        return L is not None and z in L

    def rec(img, usados):
        k = len(img)
        if k == m:
            if all(frozenset(img[x] for x in L) in S for L in R):
                out.append(tuple(img))
            return
        for v in range(m):
            if v in usados:
                continue
            ok = True
            for i in range(k):
                for j in range(i):
                    if col(j, i, k) != col(img[j], img[i], v):
                        ok = False
                        break
                if not ok:
                    break
            if ok:
                img.append(v)
                usados.add(v)
                rec(img, usados)
                img.pop()
                usados.discard(v)
    rec([], set())
    return out


def main():
    K, desde, hasta = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
    fin = hora_fin(sys.argv[4])
    geos = sorted(cat(10), key=lambda g: -puntaje(g[1]))[desde:hasta]
    fo = open(os.path.join(AQUI, "registros", "exh_K%d_%d_%d.jsonl" % (K, desde, hasta)), "w")
    for gi, (m, R) in enumerate(geos):
        aut = automorfismos(m, R)
        t0 = time.time()
        total = canon = 0
        malos = []
        cortado = False
        for a in itertools.product(range(1, K + 1), repeat=m):
            total += 1
            if any(tuple(a[p[i]] for i in range(m)) < a for p in aut):
                continue
            canon += 1
            e, p, completa = existe(m, R, list(a), "L", seg=5.0, reinicios=3)
            if e != "si":
                malos.append({"a": a, "estado": e, "completa": completa})
                print("MALO", m, R, a, e, flush=True)
            if canon % 2000 == 0 and time.time() > fin:
                cortado = True
                break
        reg = {"indice": desde + gi, "m": m, "R": R, "automorfismos": len(aut), "vectores": total,
               "canonicos": canon, "malos": malos, "completa": not cortado,
               "segundos": round(time.time() - t0)}
        fo.write(json.dumps(reg) + "\n")
        fo.flush()
        print(json.dumps({k: v for k, v in reg.items() if k != "R"}), flush=True)
        if cortado:
            break


if __name__ == "__main__":
    main()
