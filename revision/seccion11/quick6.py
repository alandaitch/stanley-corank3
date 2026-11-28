import sys, re, ast, random, time, itertools
sys.dont_write_bytecode = True
from math import comb
from collections import Counter
from rev import *
from tests import ST
sys.path.append(ST)

# (1) totales de la enumeracion
tot = Counter()
smoke = {4: 1, 5: 3, 6: 8, 7: 17, 8: 34, 9: 68, 10: 144, 11: 278, 12: 552}
vac = {n: n - 3 for n in smoke}
for n in smoke:
    tot["admisibles"] += smoke[n]; tot["vacios"] += vac[n]
keys = Counter()
for fn in ("log_enum_13_20.txt", "log_enum_21.txt", "log_enum_22.txt"):
    for line in open(fn):
        m = re.match(r"n = (\d+) \| (\{.*\}) \|", line)
        if m:
            d = ast.literal_eval(m.group(2))
            for k_, v_ in d.items():
                keys[k_] += v_
print("n = 13..22:", dict(keys))
print("total admisibles n = 4..22:", tot["admisibles"] + keys["admisibles"], "| vacios:", tot["vacios"] + keys["vacios"])

# (2) el control de los 69 espacios (misma secuencia aleatoria que virtual_check.py 300 1, sin el solver)
from forced import random_linear_space
from nested_check import hvec_closed, hvec_brute
from virtual_check import hvec_from_sizes
rng = random.Random(1)
done = brute = bad = 0
while done < 300:
    m = rng.randint(6, 30)
    m, lines = random_linear_space(m, rng, tries=rng.randint(3, 150), maxsize=rng.choice([3, 4, 5, 6, 8]))
    if len(lines) <= 1:
        continue
    sizes = sorted((len(H) for H in lines), reverse=True)
    lines_t = [tuple(H) for H in lines]
    mine = h_lemma10(m, sizes)[0]
    if not (hvec_closed(m, lines, [1] * m) == hvec_from_sizes(m, sizes) == mine == h_from_f(f_dual_count(m, sizes))):
        bad += 1
    if m <= 11:
        brute += 1
        if not (hvec_brute(m, lines, [1] * m) == mine == h_from_f(f_dual_brute(m, lines_t))):
            bad += 1
    done += 1
print("virtual_check 300 1: espacios", done, "| con fuerza bruta (m <= 11):", brute, "| discrepancias:", bad)

# (3) contraejemplo real, construccion independiente: TD(4,11) mas un punto
q = 11
pt = {("inf",): 0}
for g in range(4):
    for x in range(q):
        pt[(g, x)] = len(pt)
lines = [tuple([0] + [pt[(g, x)] for x in range(q)]) for g in range(4)]
for a in range(q):
    for b in range(q):
        lines.append((pt[(0, a)], pt[(1, b)], pt[(2, (a + b) % q)], pt[(3, (a + 2 * b) % q)]))
n = len(pt)
print("TD(4,11)+punto: n =", n, "| espacio lineal:", is_linear_space(n, lines), "| tamanos:", sorted(Counter(len(L) for L in lines).items(), reverse=True))
sizes = sorted((len(L) for L in lines), reverse=True)
print("   pipeline (G + Cor. 9 + Teo. 9):", "termina bien" if pipeline(n, sizes) is not None else "G NO TERMINA BIEN")

# (4) programacion entera del Teorema 9 en multiconjuntos admisibles no reales donde G falla
from virtual_c import solve_c
for (n, K, big) in ((35, 9, [9] * 4 + [4] * 68), (42, 9, [9] * 5 + [5] * 64), (42, 12, [12] * 3 + [4] * 98), (44, 12, [12] + [8] * 29)):
    two = comb(n, 2) - comb(K, 2) - sum(comb(m, 2) for m in big)
    sizes = [K] + big + [2] * two
    t0 = time.time()
    M = solve_c(n, sizes, K, time_limit=120)
    res = "SIN solucion (o sin terminar)"
    if M is not None:
        M = [[int(x) for x in r] for r in M]
        rows = rows_from_M(n, M)
        ideal, pure, hil = check_gamma_np(rows, n)
        res = "con solucion; (a)-(e): %s; pila: %s; Gamma ok: %s" % (check_abcde(n, K, sizes[1:], M) or "ok", check_virtual(n, sizes, K, rows) or "valida", ideal and pure and hil == h_lemma10(n, sizes)[0])
    print("n=%d K=%d %s rectas de 2: %d | G: %s | Teorema 9 entero: %s | %.0fs" % (n, K, sorted(Counter(big).items(), reverse=True), two, "falla" if pipeline(n, sizes) is None else "bien", res, time.time() - t0))
