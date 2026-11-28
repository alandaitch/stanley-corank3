"""Compara, para ordenes de borrado al azar: pila simple (una direccion) contra tres direcciones."""
import random
import sys
from canon2 import instance
from forced import search_forced
from threeway import search3
from threeway_check import verify3

mmax, amax, trials, seed = (int(v) for v in sys.argv[1:5])
kind = sys.argv[5] if len(sys.argv) > 5 else "rand"
rng = random.Random(seed)
st = {"simple ok": 0, "solo tres": 0, "ninguna": 0, "limite": 0}
ex = None
for tr in range(trials):
    m, lines = instance(kind, mmax, rng)
    a = [rng.randint(1, amax) for _ in range(m)]
    seq = list(range(m))
    rng.shuffle(seq)
    try:
        plain = search_forced(m, lines, a, seq, limit=10**6)
        if plain is not None:
            st["simple ok"] += 1
            continue
        r = search3(m, lines, a, seq, limit=5 * 10**5)
    except TimeoutError:
        st["limite"] += 1
        continue
    if r is None:
        st["ninguna"] += 1
        if ex is None:
            ex = ([H for H in lines if len(H) > 2], a, seq)
    else:
        verify3(m, lines, a, r)
        st["solo tres"] += 1
print(kind, "mmax", mmax, "amax", amax, "pruebas", trials, st, "ejemplo sin pila:", ex)
