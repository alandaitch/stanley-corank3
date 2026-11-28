import random
import sys
import time
from pgplanes import pg2, ag2, restrict
from nested import search
from nested_check import verify

q = int(sys.argv[1])
amax = int(sys.argv[2])
trials = int(sys.argv[3])
kind = sys.argv[4]
rng = random.Random(int(sys.argv[5]) if len(sys.argv) > 5 else 1)
m, lines = pg2(q) if kind == "pg" else ag2(q)
bad = lim = 0
t0 = time.time()
for tr in range(trials):
    a = [rng.randint(1, amax) for _ in range(m)]
    try:
        r = search(m, lines, a, limit=3 * 10**5)
    except TimeoutError:
        lim += 1
        continue
    if r is None:
        bad += 1
        print("SIN PILA", a)
    else:
        verify(m, lines, a, r)
        if tr == 0:
            print("a =", a)
            for st in r:
                print("   quitar", st[0], "clases", st[1])
print(kind, q, "amax", amax, "pruebas", trials, "sin pila", bad, "limite", lim, "seg", round(time.time() - t0, 1))
