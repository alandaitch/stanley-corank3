"""Mas cobertura: Teorema 9 con n = 11, 12 y Teorema 8 con n = 9 (con topes)."""
import sys, random, time
sys.dont_write_bytecode = True
from math import comb
from collections import Counter
from rev import *
rng = random.Random(3)
t0 = time.time(); S = Counter()
for n in (11, 12):
    for K in range(3, n):
        for big in admissible(n, K):
            if not big or rng.random() < 0.5:
                continue
            two = comb(n, 2) - comb(K, 2) - sum(comb(m, 2) for m in big)
            sz = [K] + list(big) + [2] * two
            h = h_lemma10(n, sz)[0]
            for Kp in sorted(set(sz)):
                if time.time() - t0 > 120:
                    break
                others = list(sz); others.remove(Kp)
                for M in enum_M(n, Kp, others, 150):
                    S["T9_arreglos_n%d" % n] += 1
                    S["T9_L0_no_mayor"] += Kp < K
                    assert not check_abcde(n, Kp, others, M)
                    try:
                        rows = rows_from_M(n, M, "random", rng)
                        err = check_virtual(n, sz, Kp, rows)
                        ideal, pure, hil = check_gamma_np(rows, n)
                        bad = bool(err) or not (ideal and pure and hil == h)
                    except AssertionError as e:
                        bad = True; err = str(e)
                    if bad:
                        S["FALLA_T9"] += 1; print("T9 FALLA", n, sz[:12], Kp, M, err)
print(dict(S), "| %.0fs" % (time.time() - t0))
t1 = time.time(); S = Counter(); n = 9
cases = []
for K in range(3, n):
    for big in admissible(n, K):
        two = comb(n, 2) - comb(K, 2) - sum(comb(m, 2) for m in big)
        cases.append([K] + list(big) + [2] * two)
rng.shuffle(cases)
for sz in cases:
    if time.time() - t1 > 100:
        break
    h = h_lemma10(n, sz)[0]
    for f in range(2, sz[0] + 1):
        for rows in enum_virtual(n, sz, f, 120, rng, nodecap=30000):
            S["T8_pilas_n9"] += 1
            S["T8_f_menor_K"] += f < sz[0]
            err = check_virtual(n, sz, f, rows)
            ideal, pure, hil = check_gamma_np(rows, n)
            if err or not (ideal and pure and hil == h):
                S["FALLA_T8"] += 1; print("T8 FALLA", sz, f, rows)
print(dict(S), "| %.0fs" % (time.time() - t1))
