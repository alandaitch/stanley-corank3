"""Exploracion: subcaso r >= J+1 del tablero MT. Cuenta casos, corre D y evalua el criterio OD."""
import sys
import random
from collections import Counter
from comun import (catalogo, tablero_MT_desde_rectas, en_subcaso, run_original_D, verify_chains_C1_C2,
                   check_criterio_OD, pg_rectas, restringir, ronda1)


def analiza(T):
    k, r, holes, nu = T["k"], T["r"], T["holes"], T["nu"]
    ok, ch, razon, W = run_original_D(k, r, holes, nu)
    okc = ok and verify_chains_C1_C2(k, r, holes, nu, ch)
    crit = check_criterio_OD(k, r, holes, nu)
    q1, W1, res, nu1, _ = ronda1(k, r, holes, nu)
    return dict(ok=okc, W=W, crit=crit, q1=q1, W1=W1, p1=len(nu1) - 1)


def resumen(nombre, filas):
    cnt = Counter()
    peor_r1 = None
    peor_d = None
    for (desc, T, A) in filas:
        c = A["crit"]
        cnt["casos"] += 1
        cnt["D_ok"] += A["ok"]
        cnt["OD0"] += c["ok_r0"]
        cnt["OD1"] += c["ok_r1"]
        cnt["OD2"] += c["ok_desc"]
        cnt["OD"] += c["ok_od"]
        cnt["p1=0"] += (A["p1"] == 0)
        if peor_r1 is None or c["mr1"] < peor_r1[0]:
            peor_r1 = (c["mr1"], desc, T["k"], T["r"], T["holes"][-6:], T["nu"][:6], A["q1"], A["W1"], T["e"])
        if peor_d is None or c["md"] < peor_d[0]:
            peor_d = (c["md"], desc, T["k"], T["r"], T["holes"][-6:], T["nu"][:6], A["q1"])
    print(f"[{nombre}] {dict(cnt)}")
    print(f"   peor margen OD-1: {peor_r1}")
    print(f"   peor margen OD-2: {peor_d}", flush=True)


def fuente_catalogo():
    filas = []
    vistos = set()
    for m, L in catalogo(10):
        for p in range(m):
            if sum(1 for x in L if p in x) < 2:
                continue
            T = tablero_MT_desde_rectas(L, p)
            if not en_subcaso(T):
                continue
            clave = (tuple(T["rays"]), tuple(sorted(T["tam"])))
            if clave in vistos:
                continue
            vistos.add(clave)
            filas.append((f"cat m={m}", T, analiza(T)))
    return filas


def fuente_pg(q, M, NT, semilla):
    rng = random.Random(semilla)
    pts, R = pg_rectas(q)
    filas = []
    for _ in range(NT):
        sub = rng.sample(range(len(pts)), M)
        L = restringir(R, sub)
        if max(len(x) for x in L) == M:
            continue
        for p in rng.sample(range(M), min(M, 6)):
            if sum(1 for x in L if p in x) < 2:
                continue
            T = tablero_MT_desde_rectas(L, p)
            if not en_subcaso(T):
                continue
            filas.append((f"PG({q}) M={M}", T, analiza(T)))
    return filas


if __name__ == "__main__":
    que = sys.argv[1]
    if que == "cat":
        resumen("catalogo m<=10 (perfiles unicos)", fuente_catalogo())
    elif que == "pg":
        q = int(sys.argv[2]); M = int(sys.argv[3]); NT = int(sys.argv[4])
        resumen(f"PG(2,{q}) M={M}", fuente_pg(q, M, NT, q * 1000 + M))
