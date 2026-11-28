# Pruebas básicas: fórmula contra definición; D' en espacios simples y ponderados.
import random, itertools
from nucleo import *
from dprima import *
rng = random.Random(1)
ok = 0
for trial in range(60):
    q = rng.choice([2, 3, 5])
    pts, lines = pg_lines(q)
    m = rng.randint(5, min(len(pts), 13))
    sub = rng.sample(range(len(pts)), m)
    try:
        G = geo_pg_subset(q, sub)
    except AssertionError:
        continue
    w = {p: rng.choice([1, 2]) for p in sub}
    G = G.reweight(w)
    h1 = target_h(G); h2 = brute_h(G)
    n, K, sec = profile(G)
    h3 = target_from_hist(n, [G.wl(L) for L in G.lines])
    assert h1 == h2 == h3, (h1, h2, h3)
    ok += 1
print("formula = definicion = histograma en", ok, "casos")
# D' en simples
cnt = 0
for trial in range(200):
    q = rng.choice([3, 5, 7])
    pts, lines = pg_lines(q)
    m = rng.randint(6, len(pts))
    sub = rng.sample(range(len(pts)), m)
    try:
        G = geo_pg_subset(q, sub)
    except AssertionError:
        continue
    n, K, sec = profile(G)
    fl, why = dprime_floors(n, K, sec)
    assert fl is not None, why
    res = check_ideal(stack_ideal(fl), target_h(G))
    assert res[0], res
    cnt += 1
print("D' simple correcto en", cnt)
