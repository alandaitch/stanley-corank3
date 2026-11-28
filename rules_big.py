"""Regla de borrado + busqueda de ordenes, en instancias grandes. Salida breve."""
import random
import sys
from canon2 import instance
from rules import run

rule, mode = sys.argv[1], sys.argv[2]
mmax, amax, trials, seed = (int(v) for v in sys.argv[3:7])
kind = sys.argv[7]
rng = random.Random(seed)
bad = lim = 0
for tr in range(trials):
    m, lines = instance(kind, mmax, rng)
    a = [rng.randint(1, amax) for _ in range(m)]
    try:
        ok = run(m, lines, a, rule, mode, limit=2 * 10**5)
    except TimeoutError:
        lim += 1
        continue
    if not ok:
        bad += 1
print(rule, mode, kind, "mmax", mmax, "amax", amax, "pruebas", trials, "fallas", bad, "limite", lim)
