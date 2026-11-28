import sys, importlib, random
from collections import Counter
from algoD import STANLEY
sys.path.insert(0, STANLEY)
from virtual_labels import check_labels
from virtual_greedy import greedy
from familias import reales, azar

mod, fn = sys.argv[1], sys.argv[2]
f = getattr(importlib.import_module(mod), fn)
qs = [2, 3, 4, 5, 7, 8, 9, 11, 13, 16, 17, 19]
casos = reales(qs)
badD = badG = 0
for name, n, K, big in casos:
    ch, info = f(K, n - K, big)
    g = greedy(K, n - K, big)
    if g is None: badG += 1
    if ch is None:
        badD += 1; print("FALLA variante:", name, info, flush=True)
    else:
        check_labels(n, K, big, ch)
print("familias reales: %d casos | fallas variante: %d | fallas G: %d" % (len(casos), badD, badG), flush=True)
rng = random.Random(int(sys.argv[3]) if len(sys.argv) > 3 else 1)
N = int(sys.argv[4]) if len(sys.argv) > 4 else 3000
badD = badG = 0; why = Counter(); ex = []
for _ in range(N):
    n, K, big = azar(rng, 16, 90)
    ch, info = f(K, n - K, big)
    if greedy(K, n - K, big) is None: badG += 1
    if ch is None:
        badD += 1; why[info.split(" (")[0]] += 1
        if len(ex) < 5: ex.append((n, K, big, info))
    else:
        check_labels(n, K, big, ch)
print("al azar: %d casos | fallas variante: %d %s | fallas G: %d" % (N, badD, dict(why), badG))
for e in ex: print("  ejemplo:", e)
