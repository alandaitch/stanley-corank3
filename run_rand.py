"""Busca pilas anidadas en espacios lineales al azar (todas las secuencias de borrado)."""
import random
import sys
import time
from forced import random_linear_space
from pgplanes import pg2, restrict
from nested import search
from nested_check import verify

mmax = int(sys.argv[1])
amax = int(sys.argv[2])
trials = int(sys.argv[3])
seed = int(sys.argv[4])
kind = sys.argv[5] if len(sys.argv) > 5 else "rand"
rng = random.Random(seed)
bad = lim = 0
t0 = time.time()
if kind != "rand":
    q = int(kind)
    M, L = pg2(q)
for tr in range(trials):
    if kind == "rand":
        m = rng.randint(5, mmax)
        m, lines = random_linear_space(m, rng, tries=rng.randint(2, 40), maxsize=rng.randint(3, 6))
    else:
        while True:
            keep = rng.sample(range(M), rng.randint(5, mmax))
            m, lines = restrict(M, L, keep)
            if len(lines) > 1:
                break
    a = [rng.randint(1, amax) for _ in range(m)]
    try:
        r = search(m, lines, a, limit=10**6)
    except TimeoutError:
        lim += 1
        continue
    if r is None:
        bad += 1
        print("SIN PILA", m, [H for H in lines if len(H) > 2], a, flush=True)
    else:
        verify(m, lines, a, r)
print(kind, "mmax", mmax, "amax", amax, "pruebas", trials, "sin pila", bad, "limite", lim, "seg", round(time.time() - t0, 1))
