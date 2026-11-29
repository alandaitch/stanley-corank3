"""Menor par (N, p) hallado fuera de la union de criterios de `pared` y de `rayos`.

Uso: python3 caso_union.py ARCHIVO_JSON [INDICE [SEGUNDOS]]
Lee un caso guardado por caza_union.py. Informa por que falla cada criterio de esta carpeta.
Despues busca un certificado de filas general por programa entero y verifica el ideal contra h.
"""
import json
import sys
import time
from collections import Counter

import base as B
import exp_mixto_general as MG
import mixto as M
import triangulo as T
import union_rayos as U
sys.path.insert(0, B.UPP2)
import cobertura as COB  # noqa: E402
from marcas_milp import buscar_marcas  # noqa: E402


def main():
    casos = json.load(open(sys.argv[1]))
    casos.sort(key=lambda d: d["m"])
    d = casos[int(sys.argv[2]) if len(sys.argv) > 2 else 0]
    segundos = int(sys.argv[3]) if len(sys.argv) > 3 else 120
    m, R, p = d["m"], [tuple(L) for L in d["R"]], d["p"]
    rayos, ext = B.perfil_completo(m, R, p)
    orden = tuple(sorted(rayos))
    print("%d puntos en PG(2,%d) | rayos %s | exteriores %s" % (
        m, d["q"], dict(sorted(Counter(rayos).items(), reverse=True)), dict(sorted(Counter(ext).items(), reverse=True))))
    t = len(rayos)
    W = sum(rayos)
    area = sum(rayos[i] * rayos[j] for i in range(t) for j in range(i + 1, t))
    print("W = %d | |E| = %d | exteriores %d | de dos puntos %d" % (W, area, len(ext), sum(1 for l in ext if l == 2)))
    ext3 = tuple(l for l in ext if l >= 3)
    print("10.1':", bool(COB.cond_101p_general(tuple(sorted(rayos, reverse=True)), ext3)))
    for var in (1, 2):
        dd = T.datos(orden, list(ext), var)
        print("D%d: datos %s | hipotesis %s" % (var, None if dd is None else (dd[0], dd[1]), bool(dd is not None and T.hipotesis(dd[0], dd[1], dd[2]))))
    rr = sorted((L for L in R if p in L), key=len)
    exts = [L for L in R if p not in L]
    for s in range(t - 1, -1, -1):
        A, Bs = rr[:s], rr[s:]
        ptsA = set(x for L in A for x in L if x != p)
        lam = [len(ptsA.intersection(L)) for L in exts]
        ca = "vacio" if s == 0 else MG.condicion_a([len(L) - 1 for L in A], [la for la in lam if la >= 2])
        b2 = {}
        for L, la in zip(exts, lam):
            for w in range(max(la, 1), len(L)):
                b2[w] = b2.get(w, 0) + 1
        ordenB = tuple(([len(ptsA)] if s else []) + [len(L) - 1 for L in Bs])
        S = M.S_de_b(b2)
        ancho = max(w for w in b2 if b2[w] > 0)
        lp = U.ht_relajado(ordenB, S) if len(ordenB) >= 2 else None
        ent = None
        if lp:
            ent = M.ht_bases(ordenB, S, tiempo=20) is not None
        print("M corte s=%d | A %s: %s | B %s | mayor ancho pedido %d | HT relajado %s | HT entero %s" % (
            s, tuple(len(L) - 1 for L in A), ca, tuple(len(L) - 1 for L in Bs), ancho, lp, ent), flush=True)
    b = B.b_de(list(ext))
    t0 = time.time()
    st, filas = buscar_marcas(orden, b, tiempo=segundos)
    print("certificado de filas general (programa entero):", st, "| seg", round(time.time() - t0, 1), flush=True)
    if st == "si":
        print("  filas correctas:", B.filas_ok(orden, filas, b))
        print("  ideal contra h, a = 1, 2:", B.verificar_ideal(m, R, p, orden, filas, pesos_a=(1, 2)))


if __name__ == "__main__":
    main()
