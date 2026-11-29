# Control en el catálogo: D' propio, pisos con todos los órdenes de ladrillos (hasta 6 cadenas) y dos
# elecciones de (O2); Teorema A, Proposiciones 1 y 3, Corolario 4; ideal fino contra h (muestra).
import sys, pickle, itertools, os
from rv_core import dprima, pisos, medidas, chequear
from rv_geo import completar, h_vector, ideal_de_pila, verificar_ideal, perfil

BASE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..")
nmax = int(sys.argv[1]) if len(sys.argv) > 1 else 9
cat = pickle.load(open(os.path.join(BASE, "catalog3_10.pkl"), "rb"))
casos = fallas = ideales = ideales_ok = 0
maxperd_exceso = None
for m in sorted(cat):
    if m > nmax:
        continue
    for largas in cat[m]:
        if any(len(y) == m for y in largas):
            continue
        L = completar(m, largas)
        big = max(len(y) for y in L)
        for L0 in [y for y in L if len(y) == big]:
            K, x, ms = perfil(m, L, L0)
            Jv = max(ms) - 1 if ms else 0
            for var in ("literal", "recorte"):
                run = dprima(K, x, ms, var)
                nc = len(run["cadenas"])
                ords = list(itertools.permutations(range(nc))) if nc <= 5 else [tuple(range(nc))]
                for o in ords:
                    for o2 in ("ultima_medio", "primera_medio"):
                        fl = pisos(K, x, run["cadenas"], list(o), o2)
                        med = medidas(K, x, run, fl)
                        f = chequear(K, x, ms, run, fl, med, max(Jv, 0))
                        casos += 1
                        if f:
                            fallas += 1
                            if fallas <= 5:
                                print("FALLA", m, largas, sorted(L0), var, o, o2, f[:4])
                        exc = med["perdida"] - (x - 1)
                        if maxperd_exceso is None or exc > maxperd_exceso[0]:
                            maxperd_exceso = (exc, m, largas)
                        if var == "literal" and o2 == "ultima_medio" and (casos % 7 == 0):
                            peso = {p: 1 for p in range(m)}
                            h = h_vector(peso, L)
                            G = ideal_de_pila([(1, [t[2] for t in c]) for c in fl])
                            ok, msg = verificar_ideal(G, h, m - 3)
                            ideales += 1
                            ideales_ok += ok
                            if not ok:
                                print("IDEAL MAL", m, largas, msg)
    print("hasta m=%d: casos %d, fallas %d, ideales %d/%d" % (m, casos, fallas, ideales_ok, ideales), flush=True)
print("máximo de pérdida-(x-1):", maxperd_exceso)
