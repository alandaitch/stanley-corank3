"""Caso PG(2,9)[41], p = 32: lema S con B = un solo rayo y certificado de filas por programa entero.

Para cada rayo R: (a) condicion (*) de 10.1' para (N_A, p), con A = los demas rayos;
(b) certificado de filas en el rectangulo E(W - |R|, |R|) con la demanda de las exteriores que cortan a R.
Si ambos valen, arma la parte B y verifica conteos. La parte A queda por el teorema 10.1'.
"""
import pickle
import sys
import time

import base as B
import exp_mixto_general as MG
sys.path.insert(0, B.UPP2)
from marcas_milp import buscar_marcas  # noqa: E402


def main():
    m, R, p = pickle.load(open("registros/caso_abierto.pkl", "rb"))
    rayos_rectas = [L for L in R if p in L]
    exts = [L for L in R if p not in L]
    W = m - 1
    for Rb in sorted(rayos_rectas, key=len, reverse=True):
        g = len(Rb) - 1
        A = [L for L in rayos_rectas if L is not Rb]
        ptsA = set(x for L in A for x in L if x != p)
        lam = [len(ptsA.intersection(L)) for L in exts]
        gA = [len(L) - 1 for L in A]
        ca = MG.condicion_a(gA, [la for la in lam if la >= 2])
        b2 = {}
        for L, la in zip(exts, lam):
            for w in range(max(la, 1), len(L)):
                b2[w] = b2.get(w, 0) + 1
        ancho_max = max(b2)
        t0 = time.time()
        if ancho_max > g or ca is None:
            print("rayo", g, "| (a):", ca, "| mayor ancho", ancho_max, "| no aplica", flush=True)
            continue
        st, filas = buscar_marcas((W - g, g), b2, tiempo=120)
        ok = None
        if st == "si":
            ok, msg = B.filas_ok((W - g, g), filas, b2)
        print("rayo", g, "| (a):", ca, "| mayor ancho", ancho_max, "| filas en el rectangulo:", st, ok,
              round(time.time() - t0, 1), flush=True)


if __name__ == "__main__":
    main()
