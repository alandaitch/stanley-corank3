"""Prueba reglas de borrado con pesos distintos: mas pesado primero, mas liviano primero."""
import random
import sys
from activity import CATALOG
from forced import random_linear_space, search_forced
from pgplanes import pg2, restrict

rule = sys.argv[1]
mmax = int(sys.argv[2])
trials = int(sys.argv[3])
seed = int(sys.argv[4])
kind = sys.argv[5]
spread = int(sys.argv[6]) if len(sys.argv) > 6 else 3
rng = random.Random(seed)
bad = lim = 0
shown = 0
for tr in range(trials):
    if kind in CATALOG:
        m, lines = CATALOG[kind]
    elif kind == "rand":
        m = rng.randint(5, mmax)
        m, lines = random_linear_space(m, rng, tries=rng.randint(2, 40), maxsize=rng.randint(3, 6))
    else:
        M, L = pg2(int(kind))
        while True:
            m, lines = restrict(M, L, rng.sample(range(M), rng.randint(5, mmax)))
            if len(lines) > 1:
                break
    a = rng.sample(range(1, spread * m + 1), m)  # pesos distintos
    if rule == "desc":
        seq = sorted(range(m), key=lambda p: -a[p])
    elif rule == "asc":
        seq = sorted(range(m), key=lambda p: a[p])
    elif rule == "first-then-desc":
        seq = sorted(range(m), key=lambda p: -a[p])
        lightest = seq.pop()
        seq = [lightest] + seq
    try:
        r = search_forced(m, lines, a, seq)
    except TimeoutError:
        lim += 1
        continue
    if r is None:
        bad += 1
        if shown < 4:
            shown += 1
            print("FALLA", m, [H for H in lines if len(H) > 2], a, seq)
print(rule, kind, "mmax", mmax, "pruebas", trials, "fallas", bad, "limite", lim)
