"""Algoritmo T sobre el catálogo: todo (N,p,L) con L rayo mayor.

Registra: (B) vale y T falla (refutaría la Proposición 9); T falla sin (B) (informativo).
Para cada éxito: cadenas (C1)(C2), pared por Lema 4, (P1)(P2)(P3).
Con probabilidad prob, verifica el ideal directo para a en {1,2,W}.
Uso: python3 p1_catT.py mmin mmax prob semilla
"""
import sys, os, pickle, random
from p1_lib import *
from p1_algT import *

BASE = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", ".."))
mmin, mmax, prob, sem = int(sys.argv[1]), int(sys.argv[2]), float(sys.argv[3]), int(sys.argv[4])
rng = random.Random(sem)
cat = pickle.load(open(os.path.join(BASE, "catalog3_10.pkl"), "rb"))
st = dict(casos=0, B=0, B_falla=0, T_falla=0, T_ok=0, cad_mal=0, pared_mal=0, ideal_ok=0, ideal_mal=0)
for m in range(mmin, mmax + 1):
    for big in cat[m]:
        if any(len(L) == m for L in big):
            continue
        rectas = completar(m, [list(L) for L in big])
        W = m - 1
        for p in range(m):
            rayos = [R for R in rectas if p in R]
            gmax = max(len(R) for R in rayos)
            for L in rayos:
                if len(L) != gmax:
                    continue
                gL, otros, ext = perfil(m, rectas, p, L)
                d = datos(gL, otros, ext)
                st["casos"] += 1
                B = presupuesto_B(gL, otros, ext)
                st["B"] += B
                ok, cad, info = algoritmo_T(d)
                if not ok:
                    st["T_falla"] += 1
                    if B:
                        st["B_falla"] += 1
                        print("B VALE Y T FALLA", m, big, p, (gL, otros, ext), info)
                    break
                st["T_ok"] += 1
                e = controlar_cadenas(d, cad) if d["J"] > 0 else None
                if e:
                    st["cad_mal"] += 1
                    print("CADENAS", (gL, otros, ext), cad, e)
                    break
                pared = lema4(d, cad, rng) if d["J"] > 0 else [[1] * d["Hs"][s] for s in range(1, d["k"] + 1)]
                e2 = controlar_pared(d, ext, pared)
                if e2:
                    st["pared_mal"] += 1
                    print("PARED", (gL, otros, ext), cad, pared, e2)
                    break
                if rng.random() < prob:
                    hc = {}
                    for a in sorted({1, 2, W}):
                        pila = [pared[s] + [a + d["j"][s + 1]] for s in range(d["k"])]
                        okv, msg = verificar_pila(m, rectas, p, a, pila, hc)
                        st["ideal_ok" if okv else "ideal_mal"] += 1
                        if not okv:
                            print("IDEAL", m, big, p, a, pila, msg)
                break  # un rayo mayor por p
    print(m, st, flush=True)
