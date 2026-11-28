"""Verificacion completa (filas, (V1), (V2), Gamma) en admisibles grandes, con foco en corridas que usan el tope p-1."""
import sys, random, time
sys.dont_write_bytecode = True
from math import comb
from collections import Counter
from rev import *
from tests import rand_admissible
rng = random.Random(5)
t0 = time.time(); S = Counter()
while time.time() - t0 < 100:
    K = rng.randint(4, 14); k = rng.randint(6, 36); n = K + k
    if n < 23:
        continue
    big = rand_admissible(n, K, rng)
    if not big or max(big) < 5:
        continue
    two = comb(n, 2) - comb(K, 2) - sum(comb(m, 2) for m in big)
    sizes = [K] + big + [2] * two
    res = pipeline(n, sizes)
    S["admisibles"] += 1
    if res is None:
        S["G_no_termina_bien"] += 1
        continue
    st = res["stats"]
    S["terminan_bien"] += 1
    S["terminan_bien_con_tope"] += st["capped"] > 0
    S["terminan_bien_con_fila_salteada"] += st["skipped"] > 0
    S["con_excepcion_k_k"] += any(a == b == k for t in res["chains"] for a, b in zip(t, t[1:]))
    err = check_virtual(n, sizes, K, res["rows"])
    ideal, pure, hil = check_gamma_np(res["rows"], n)
    h, exact = h_lemma10(n, sizes)
    if err or not (exact and ideal and pure and hil == h == h_from_f(f_dual_count(n, sizes))):
        S["FALLA"] += 1
        print("FALLA", n, K, big, err, ideal, pure)
print(dict(S), "| %.0fs" % (time.time() - t0))
