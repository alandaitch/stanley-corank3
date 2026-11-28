"""Prueba de estres: orden de borrado al azar, pilas en tres direcciones, instancias mas grandes."""
import random
import sys
from canon2 import instance
from threeway import search3
from threeway_check import verify3

mmax, amax, trials, seed = (int(v) for v in sys.argv[1:5])
kind = sys.argv[5] if len(sys.argv) > 5 else "rand"
rng = random.Random(seed)
st = {"ok": 0, "sin pila": 0, "limite": 0}
ex = None
for tr in range(trials):
    m, lines = instance(kind, mmax, rng)
    a = [rng.randint(1, amax) for _ in range(m)]
    seq = list(range(m))
    rng.shuffle(seq)
    try:
        r = search3(m, lines, a, seq, limit=2 * 10**5)
    except TimeoutError:
        st["limite"] += 1
        continue
    if r is None:
        st["sin pila"] += 1
        if ex is None:
            ex = ([H for H in lines if len(H) > 2], a, seq)
    else:
        if sum(a) <= 40:
            verify3(m, lines, a, r)
        st["ok"] += 1
print(kind, "mmax", mmax, "amax", amax, "pruebas", trials, st, "ej:", ex)
