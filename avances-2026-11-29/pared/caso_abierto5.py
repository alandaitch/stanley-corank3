"""Caso PG(2,9)[41], p = 32: lema S con A por 10.1' y B por certificado de filas (programa entero).

Recorre los cortes A = los s rayos menores. Si vale (*) para (N_A, p), busca filas en E(|A|, rayos de B).
"""
import pickle
import sys
import time

import base as B
import exp_mixto_general as MG
sys.path.insert(0, B.UPP2)
from marcas_milp import buscar_marcas  # noqa: E402

m, R, p = pickle.load(open("registros/caso_abierto.pkl", "rb"))
rayos_rectas = sorted((L for L in R if p in L), key=len)
exts = [L for L in R if p not in L]
t = len(rayos_rectas)
for s in range(t - 1, 1, -1):
    A, Bs = rayos_rectas[:s], rayos_rectas[s:]
    ptsA = set(x for L in A for x in L if x != p)
    lam = [len(ptsA.intersection(L)) for L in exts]
    gA = [len(L) - 1 for L in A]
    ca = MG.condicion_a(gA, [la for la in lam if la >= 2])
    if ca is None:
        continue
    b2 = {}
    for L, la in zip(exts, lam):
        for w in range(max(la, 1), len(L)):
            b2[w] = b2.get(w, 0) + 1
    ordenB = tuple([len(ptsA)] + [len(L) - 1 for L in Bs])
    t0 = time.time()
    st, filas = buscar_marcas(ordenB, b2, tiempo=120)
    ok = B.filas_ok(ordenB, filas, b2) if st == "si" else None
    print("corte s=%d A=%s (a)=%s | B: tablero %s, filas %s %s, seg %.1f" % (s, gA, ca, ordenB, st, ok, time.time() - t0), flush=True)
    if st == "si":
        break
