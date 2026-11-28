# Sondeo: ¿cuándo corre D' firmado en pesos 1 y 2? Clasifica por signo de b'.
import random, sys
from math import comb
from nucleo import *
from dprima import *
rng = random.Random(int(sys.argv[1]) if len(sys.argv) > 1 else 7)
stats = {}
ex = {}
for trial in range(3000):
    q = rng.choice([3, 5, 7])
    pts, lines = pg_lines(q)
    m = rng.randint(7, min(len(pts), 30))
    sub = rng.sample(range(len(pts)), m)
    try:
        G = geo_pg_subset(q, sub)
    except AssertionError:
        continue
    frac = rng.random()
    w = {p: (2 if rng.random() < frac else 1) for p in sub}
    G = G.reweight(w)
    n, K, sec = profile(G)
    k = n - K
    J = max([x-2 for x in sec], default=0)
    bp = bprime(n, K, sec)
    c6 = J < k and bp >= k//2 + comb(J, 2) + J - 1
    fl, why = dprime_floors(n, K, sec)
    good = False
    if fl is not None:
        good, _ = check_ideal(stack_ideal(fl), target_h(G))
    key = ("b'<0" if bp < 0 else "b'>=0", "C6" if c6 else "noC6", "D'ok" if good else "D'falla:"+why)
    stats[key] = stats.get(key, 0) + 1
    if not good and bp >= 0 and key not in ex:
        ex[key] = (q, sorted(sub), sorted(p for p in sub if w[p] == 2), n, K, sec)
for k_, v in sorted(stats.items()):
    print(k_, v)
for k_, v in ex.items():
    print("EJEMPLO", k_, v)
