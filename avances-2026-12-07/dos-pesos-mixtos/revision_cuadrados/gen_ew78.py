# ew = 1 con n = 7, m = 8 sobre Möbius–Kantor: SAT con más tiempo por objetivo.
import sys, signal, time, json, random
from gen import KNOWN, z3_space
TOPE = int(sys.argv[1]); OUT = sys.argv[2]
signal.alarm(TOPE + 60)
t0 = time.time()
MK = [frozenset(x + 7 for x in L) for L in KNOWN[8][0][1]]
f = open(OUT, 'w')
for tg in [(8, 4, 8, 0), (8, 3, 10, 0), (8, 2, 12, 0), (8, 1, 14, 0), (8, 5, 6, 0)]:
    for seed in range(3):
        if time.time() - t0 > TOPE: break
        t = time.time()
        lines, st = z3_space(7, 8, MK, targets=dict(V3=tg[0], C=tg[1], H=tg[2], V=tg[3]), seed=seed,
                             timeout_ms=int(min(240000, max(1000, (TOPE - (time.time() - t0)) * 1000))))
        print(tg, seed, st, round(time.time() - t, 1), flush=True)
        if lines is not None:
            big = [L for L in lines if len(L) >= 3]
            f.write(json.dumps(dict(n=7, m=8, big=[sorted(L) for L in big], origin='ew:MK78', target=tg)) + '\n'); f.flush()
            break
        if st == 'unsat': break
print('segundos', round(time.time() - t0, 1))
