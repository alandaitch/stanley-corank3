"""Hipotesis: existe un primer punto x tal que (x, luego peso decreciente) admite pila."""
import random
import sys
from canon2 import instance
from forced import search_forced

mmax, spread, trials, seed = (int(v) for v in sys.argv[1:5])
kind = sys.argv[5] if len(sys.argv) > 5 else "rand"
rng = random.Random(seed)
bad = shown = 0
nfirst = {}
for tr in range(trials):
    m, lines = instance(kind, mmax, rng)
    a = rng.sample(range(1, spread * m + 1), m)
    desc = sorted(range(m), key=lambda p: -a[p])
    oks = []
    for x in range(m):
        seq = [x] + [p for p in desc if p != x]
        try:
            if search_forced(m, lines, a, seq, limit=10**6) is not None:
                oks.append(x)
        except TimeoutError:
            pass
    if not oks:
        bad += 1
        if shown < 4:
            shown += 1
            print("FALLA", m, [H for H in lines if len(H) > 2], a)
    nfirst[len(oks)] = nfirst.get(len(oks), 0) + 1
print(kind, "mmax", mmax, "pruebas", trials, "sin ningun primer punto:", bad, "histograma:", sorted(nfirst.items()))
