import sys, time, random
sys.dont_write_bytecode = True
from math import comb
from collections import Counter
from rev import *
from tests import ST
sys.path.append(ST)
from virtual_c import solve_c
# Teorema 9 entero en el admisible minimo hallado (n = 34)
n, K, big = 34, 9, [9] * 3 + [8] + [4] * 63 + [3] * 3
two = comb(n, 2) - comb(K, 2) - sum(comb(m, 2) for m in big)
sizes = [K] + big + [2] * two
print("admisible:", is_admissible(n, K, big), "| rectas de 2:", two, "| G termina bien:", pipeline(n, sizes) is not None)
M = solve_c(n, sizes, K, time_limit=60)
if M is not None:
    M = [[int(x) for x in r] for r in M]
    rows = rows_from_M(n, M)
    ideal, pure, hil = check_gamma_np(rows, n)
    print("Teorema 9 entero: con solucion | (a)-(e):", check_abcde(n, K, sizes[1:], M) or "ok", "| pila:", check_virtual(n, sizes, K, rows) or "valida", "| Gamma:", ideal and pure and hil == h_lemma10(n, sizes)[0])
else:
    print("Teorema 9 entero: sin solucion o sin terminar")
# Teorema 8 con n = 10 (muestra con topes)
rng = random.Random(4); t1 = time.time(); S = Counter(); n = 10
cases = []
for K in range(3, n):
    for big in admissible(n, K):
        two = comb(n, 2) - comb(K, 2) - sum(comb(m, 2) for m in big)
        cases.append([K] + list(big) + [2] * two)
rng.shuffle(cases)
for sz in cases:
    if time.time() - t1 > 150:
        break
    h = h_lemma10(n, sz)[0]
    for f in range(2, sz[0] + 1):
        for rows in enum_virtual(n, sz, f, 60, rng, nodecap=20000):
            S["T8_pilas_n10"] += 1
            S["T8_f_menor_K"] += f < sz[0]
            err = check_virtual(n, sz, f, rows)
            ideal, pure, hil = check_gamma_np(rows, n)
            if err or not (ideal and pure and hil == h):
                S["FALLA_T8"] += 1; print("T8 FALLA", sz, f, rows)
print(dict(S), "| %.0fs" % (time.time() - t1))
