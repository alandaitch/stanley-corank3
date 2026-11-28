"""Espacios reales donde el Algoritmo G falla (lista del revisor): resuelve el Teorema 9 por programacion entera.

Lee revision/seccion11/fallas_reales.pkl. Cada entrada trae n y la lista (tamano de recta, cantidad) de las rectas de 3 puntos o mas.
Para cada distribucion distinta: chequea que el Algoritmo G falla, resuelve las condiciones (a)-(e) y verifica la pila completa.
"""
import pickle
from math import comb
from virtual_greedy import greedy
from virtual_c import solve_c, rows_from_chains
from virtual_check import verify_rows, nested_rows

data = pickle.load(open("revision/seccion11/fallas_reales.pkl", "rb"))
dists = {}
for e in data:
    n = e[0]
    key = (n, tuple(sorted(e[-1], reverse=True)))
    dists[key] = dists.get(key, 0) + 1
print("entradas:", len(data), "| distribuciones distintas:", len(dists), flush=True)
ok = bad = 0
for (n, sc), cnt in sorted(dists.items()):
    big_all = sorted([s for s, c in sc for _ in range(c)], reverse=True)
    K = big_all[0]
    big = big_all[1:]
    two = comb(n, 2) - sum(comb(s, 2) for s in big_all)
    assert two >= 0
    sizes = big_all + [2] * two
    g = greedy(K, n - K, big)
    M = solve_c(n, sizes, K, time_limit=1800)
    if M is None:
        bad += 1
        print("n=%d rectas=%s | G: %s | Teorema 9: SIN SOLUCION" % (n, sc, "bien" if g else "falla"), flush=True)
        continue
    rows = rows_from_chains(n, M)
    assert nested_rows(rows)
    verify_rows(n, sizes, rows)
    ok += 1
    print("n=%d rectas=%s (x%d) | G: %s | Teorema 9: solucion verificada" % (n, sc, cnt, "bien" if g else "falla"), flush=True)
print("distribuciones con solucion verificada:", ok, "| sin solucion:", bad)
