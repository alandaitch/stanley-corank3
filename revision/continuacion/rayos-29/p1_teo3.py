"""Control del Teorema 3 por enumeración.

(⇐) Toda pila fina de N simple (a=1) con k=W-g_L pisos, ideal h(N^*) y últimas partes prescritas
    da (torre, pared de un lado) con (P1)(P2)(P3).
(⇔) Existe tal pila  <=>  existe tablero de un lado (pilas con a=W y un lado vacío, por Teorema 2).
Uso: python3 p1_teo3.py mmin mmax
"""
import sys, os, pickle
from p1_lib import *
from p1_teo12 import enumerar, forma_tablero

BASE = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", ".."))
mmin, mmax = int(sys.argv[1]), int(sys.argv[2])
cat = pickle.load(open(os.path.join(BASE, "catalog3_10.pkl"), "rb"))
st = dict(casos=0, pilas_presc=0, mal=0, discrepa=0)
for m in range(mmin, mmax + 1):
    for big in cat[m]:
        if any(len(L) == m for L in big):
            continue
        rectas = completar(m, [list(L) for L in big])
        W = m - 1
        vistos = set()
        for p in range(m):
            for L in [R for R in rectas if p in R]:
                gL, otros, ext = perfil(m, rectas, p, L)
                key = (gL, tuple(otros), tuple(ext))
                if key in vistos:
                    continue
                vistos.add(key)
                st["casos"] += 1
                k = W - gL
                hc = {}
                presc = []
                for pila in enumerar(m, rectas, p, 1, k):
                    ok, msg = verificar_pila(m, rectas, p, 1, pila, hc)
                    assert ok
                    last = sorted(c[-1] for c in pila)
                    want = sorted([1] * len(otros) + [c + 1 for g in otros for c in range(1, g)])
                    if last == want:
                        presc.append(pila)
                for pila in presc:
                    st["pilas_presc"] += 1
                    J = [c[-1] - 1 for c in pila]
                    om = [tuple(c[:-1]) for c in pila]
                    # P1, P2 (sumas parciales con total), P3
                    def ps(c):
                        s, o = 0, set()
                        for w in c:
                            s += w
                            o.add(s)
                        return o
                    bad = False
                    for s in range(k):
                        if sum(om[s]) != W - (s + 1) - J[s] or sum(om[s]) < 1:
                            bad = True
                    for s in range(k - 1):
                        A = ps(om[s])
                        if any(l not in A and l + 1 not in A for l in ps(om[s + 1])):
                            bad = True
                    cnt = {}
                    for c in om:
                        for w in c:
                            if w >= 2:
                                cnt[w] = cnt.get(w, 0) + 1
                    for mu in range(2, max(ext) + 3):
                        if cnt.get(mu, 0) != sum(1 for l in ext if l > mu):
                            bad = True
                    if sorted(J) != sorted(x for g in otros for x in range(g)):
                        bad = True
                    if bad:
                        st["mal"] += 1
                        print("T3 MAL", key, pila)
                # un lado a partir de a=W
                uno = False
                for pila in enumerar(m, rectas, p, W, k):
                    tab, _ = forma_tablero(m, rectas, p, L, W, pila)
                    if tab and (all(len(x) == 0 for x in tab[1]) or all(len(x) == 0 for x in tab[2])):
                        uno = True
                        break
                if uno != bool(presc):
                    st["discrepa"] += 1
                    print("DISCREPA", key, uno, len(presc))
    print(m, st, flush=True)
