# Sondeo de la construcción G sobre geometrías auténticas con pesos 1 y 2.
import random, sys
from math import comb
from collections import Counter
from nucleo import *
from dprima import profile, bprime, dprime_floors
from gruesos_cortos import build_G, hyp_numeric
seed, N = int(sys.argv[1]), int(sys.argv[2])
rng = random.Random(seed); st = Counter(); bad = 0
for trial in range(N):
    q = rng.choice([3, 5, 7]); P, lines = pg_lines(q)
    m = rng.randint(7, min(len(P), 30)); sub = rng.sample(range(len(P)), m)
    try: G = geo_pg_subset(q, sub)
    except AssertionError: continue
    frac = rng.random(); w = {p: (2 if rng.random() < frac else 1) for p in sub}
    G = G.reweight(w); n, K, sec = profile(G); bp = bprime(n, K, sec)
    fl0, _ = dprime_floors(n, K, sec)
    d0 = fl0 is not None
    got = None; hypm = None
    for mm in range(0, (n - K)//2 + 1):
        fl, why, hyp = build_G(n, K, sec, mm)
        if hyp and hypm is None: hypm = mm
        if fl is not None and got is None:
            ok = check_ideal(stack_ideal(fl), target_h(G))
            if not ok[0]: bad += 1; print("ERROR", ok, n, K, sec, mm); continue
            got = mm
    st[("b'<0" if bp < 0 else "b'>=0", "D'" if d0 else "-", "G" if got is not None else "-", "hipG" if hypm is not None else "-")] += 1
for k, v in sorted(st.items()): print(k, v)
print("errores", bad)
