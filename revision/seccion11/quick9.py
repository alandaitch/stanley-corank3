import sys, random
sys.dont_write_bytecode = True
from collections import Counter
from rev import *
from tests import dists
# casos (n, tamanos, f) sin ninguna pila virtual, n <= 8: se listan f y si f = K
out = []
for n in range(4, 9):
    real, virt = dists(n)
    for sz, lines in list(real.items()) + [(s, None) for s in virt]:
        for f in range(2, sz[0] + 1):
            it = enum_virtual(n, list(sz), f, 1, None, nodecap=3000000)
            if next(it, None) is None:
                out.append((n, f, sz[0], "real" if lines else "no real", sorted(Counter(sz).items(), reverse=True)))
print("casos sin pila virtual (n <= 8):", len(out), "| con f = K:", sum(1 for o in out if o[1] == o[2]), "| reales:", sum(1 for o in out if o[3] == "real"))
for o in out[:8]:
    print("  n=%d f=%d K=%d %s %s" % o)
