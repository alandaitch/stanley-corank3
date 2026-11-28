"""Prueba reglas con todos los pesos iguales a c."""
import random
import sys
from forced import random_linear_space
from rules import run

rule, mode = sys.argv[1], sys.argv[2]
mmax, c, trials, seed = (int(v) for v in sys.argv[3:7])
rng = random.Random(seed)
bad = lim = shown = 0
for tr in range(trials):
    m = rng.randint(5, mmax)
    m, lines = random_linear_space(m, rng, tries=rng.randint(2, 40), maxsize=rng.randint(3, 6))
    a = [c] * m
    try:
        ok = run(m, lines, a, rule, mode, limit=3 * 10**5)
    except TimeoutError:
        lim += 1
        continue
    if not ok:
        bad += 1
        if shown < 3:
            shown += 1
            print("FALLA", m, [H for H in lines if len(H) > 2], a)
print(rule, mode, "mmax", mmax, "c", c, "pruebas", trials, "fallas", bad, "limite", lim)
