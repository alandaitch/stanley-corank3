"""En los espacios REALES donde G falla: tiene solucion entera el Teorema 9? (solver del autor solo para hallar M; verificacion propia)"""
import sys, pickle, time
sys.dont_write_bytecode = True
from collections import Counter
from rev import *
from tests import ST
sys.path.append(ST)
from virtual_c import solve_c
fails = pickle.load(open("fallas_reales.pkl", "rb"))
cases = {}
for f in fails:
    key = (f[0], tuple(f[5]))
    cases.setdefault(key, f)
extra = [(60, [(14, 5), (5, 73), (4, 90), (3, 15)]), (109, [(28, 4), (4, 729)]), (125, [(32, 4), (4, 961)])]
todo = [(n, list(d)) for (n, d) in list(cases)[:40]] + extra
t0 = time.time(); S = Counter()
for n, dist in todo:
    if time.time() - t0 > 230:
        S["sin_tiempo"] += 1
        continue
    sizes = sorted([s for s, c in dist for _ in range(c)], reverse=True)
    K = sizes[0]
    assert pipeline(n, sizes) is None
    S["reales_donde_G_falla"] += 1
    M = solve_c(n, sizes, K, time_limit=40)
    if M is None:
        S["T9_sin_solucion_o_sin_terminar"] += 1
        print("  sin solucion (o limite de tiempo):", n, dist)
        continue
    M = [[int(x) for x in r] for r in M]
    rows = rows_from_M(n, M)
    ideal, pure, hil = check_gamma_np(rows, n)
    ok = (not check_abcde(n, K, sizes[1:], M)) and check_virtual(n, sizes, K, rows) is None and ideal and pure and hil == h_lemma10(n, sizes)[0] == h_from_f(f_dual_count(n, sizes))
    S["T9_con_solucion_y_pila_verificada" if ok else "FALLA_verificacion"] += 1
print(dict(S), "| n de los casos:", sorted(set(n for n, d in todo)), "| %.0fs" % (time.time() - t0))
