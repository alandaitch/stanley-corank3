# Control del teorema 10.1 en subconjuntos aleatorios de PG(2,q) y en planos afines.
import random, sys
from nucleo import *
from ladrillo import condition, run
seed, N = int(sys.argv[1]), int(sys.argv[2])
rng = random.Random(seed); st = {"probados": 0, "fuera de C3": 0, "fallas": 0, "sin condicion": 0}
# planos afines AG(2,q) = PG(2,q) menos una recta
for q in (3, 5, 7):
    P, lines = pg_lines(q); aff = [i for i, p in enumerate(P) if p[0] == 1]
    G = geo_pg_subset(q, aff); ok, qq = condition(G, aff[0])
    print("AG(2,%d)" % q, "condicion", ok, "q1", qq, "->", run(G, aff[0]) if ok else "-", flush=True)
while st["probados"] + st["sin condicion"] < N:
    q = rng.choice([3, 5, 7]); P, lines = pg_lines(q)
    m = rng.randint(10, min(len(P), 30)); sub = rng.sample(range(len(P)), m)
    try: G = geo_pg_subset(q, sub)
    except AssertionError: continue
    x = sub[0]
    rest = [p for p in sub if p != x]
    try: Geo(rest, [L - {x} for L in G.lines if len(L - {x}) >= 2], {p: 1 for p in rest})
    except AssertionError: continue
    ok, qq = condition(G, x)
    if not ok: st["sin condicion"] += 1; continue
    r = run(G, x)
    if r != "ok": st["fallas"] += 1; print("FALLA", q, sub, r); continue
    st["probados"] += 1
    st["fuera de C3"] += sum(1 for L in G.lines if x in L and len(L) > 3) > 2
print(st)
