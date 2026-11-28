import sys, random, time
sys.dont_write_bytecode = True
from math import comb
from collections import Counter
from rev import *
from tests import labels_only, ST
sys.path.append(ST)
from virtual_greedy import greedy

def run(n, sizes):
    sizes = sorted(sizes, reverse=True)
    big = [s for s in sizes[1:] if s >= 3]
    ok = labels_only(n, sizes[0], big)
    assert (greedy(sizes[0], n - sizes[0], list(big)) is not None) == ok
    return ok

def is_pp(q):
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61):
        x = q
        while x % p == 0:
            x //= p
        if x == 1 and q % p == 0:
            return True
    return False

# (a) 5 rectas en posicion general en un plano proyectivo de orden q: los tamanos quedan forzados por conteo
print("5 rectas en posicion general, plano de orden q (existe si q es potencia de primo, q >= 4):")
out = []
for q in range(4, 65):
    n = 5 * q - 5
    sizes = [q + 1] * 5 + [5] * (q * q - 9 * q + 21) + [4] * (10 * (q - 4)) + [3] * 15
    assert sum(comb(s, 2) for s in sizes) == comb(n, 2)
    if not run(n, sizes):
        out.append((q, n, is_pp(q)))
print("   G no termina bien para (q, n, q potencia de primo):", out)
# (b) 4 rectas en posicion general y (c) 3 rectas
bad4 = []; bad3 = []
for q in range(3, 65):
    n = 4 * q - 2
    sizes = [q + 1] * 4 + [4] * (q * q - 5 * q + 6) + [3] * (6 * (q - 2)) + [2] * 3
    assert sum(comb(s, 2) for s in sizes) == comb(n, 2)
    if not run(n, sizes): bad4.append((q, n))
    n = 3 * q
    sizes = [q + 1] * 3 + [3] * ((q - 1) ** 2) + [2] * (3 * (q - 1))
    assert sum(comb(s, 2) for s in sizes) == comb(n, 2)
    if not run(n, sizes): bad3.append((q, n))
print("4 rectas en posicion general: fallas (q, n):", bad4)
print("3 rectas en posicion general: fallas (q, n):", bad3)

# (d) busqueda de espacios reales chicos: union de r rectas de PG(2,q), con puntos borrados o agregados
def pg2_prime(q):
    pts = [(1, a, b) for a in range(q) for b in range(q)] + [(0, 1, b) for b in range(q)] + [(0, 0, 1)]
    idx = {p: i for i, p in enumerate(pts)}
    lines = [tuple(i for p, i in idx.items() if (L[0] * p[0] + L[1] * p[1] + L[2] * p[2]) % q == 0) for L in pts]
    assert is_linear_space(len(pts), lines)
    return len(pts), lines

planes = {q: pg2_cyclic(q, p) for q, p in ((5, 5), (7, 7), (8, 2), (9, 3))}
for q in (11, 13):
    planes[q] = pg2_prime(q)
rng = random.Random(11)
t0 = time.time()
S = Counter(); fails = []
while time.time() - t0 < 150:
    q = rng.choice(sorted(planes))
    v, L = planes[q]
    r = rng.randint(3, min(q + 1, 9))
    chosen = sorted(rng.sample(range(len(L)), r))
    keep = set(p for i in chosen for p in L[i])
    dele = sorted(rng.sample(sorted(keep), rng.choice([0, 0, 1, 2, 3, 5, 8])))
    rest = [p for p in range(v) if p not in keep]
    add = sorted(rng.sample(rest, min(len(rest), rng.choice([0, 0, 0, 1, 2, 4]))))
    keep = (keep - set(dele)) | set(add)
    n2, l2 = restrict(v, L, keep)
    sizes = sorted((len(x) for x in l2), reverse=True)
    if n2 < 5 or sizes[0] > n2 - 1 or sizes[1] <= 2 or n2 > 70:
        continue
    S["reales"] += 1
    if not run(n2, sizes):
        S["G_NO_TERMINA_BIEN"] += 1
        fails.append((n2, q, chosen, dele, add, sorted(Counter(sizes).items(), reverse=True)))
print("espacios reales (union de rectas con cambios):", dict(S), "| %.0fs" % (time.time() - t0))
fails.sort()
print("n minimo con falla:", fails[0][0] if fails else None, "| distribucion de n en fallas:", sorted(Counter(f[0] for f in fails).items())[:12])
for f in fails[:6]:
    print("  FALLA REAL n=%d q=%d rectas=%s borrados=%s agregados=%s tamanos=%s" % f)
import pickle
pickle.dump(fails[:200], open("fallas_reales.pkl", "wb"))
