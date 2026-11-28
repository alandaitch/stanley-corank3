# Estadística de novedad de los ejemplos de U y D: cuántos quedan fuera de C6,
# de diez clases, de masa seis y de tres dobles.
import random, sys
from math import comb
from nucleo import *
from dprima import profile, bprime
import control_teoremas_UD as C
def sample(kind, seed, N):
    rng = random.Random(seed); out = []
    while len(out) < N:
        q = rng.choice([5, 7]); P, lines = pg_lines(q)
        allp = list(range(len(P))); rng.shuffle(allp)
        nmaj = rng.randint(6, 14); maj = allp[:nmaj]
        w = {p: (2 if kind == "U" else 1) for p in maj}; minor = []
        target = rng.randint(3, 12)
        for p in allp[nmaj:]:
            if len(minor) >= target: break
            w2 = dict(w); w2[p] = (1 if kind == "U" else 2)
            if (C.hyp_U if kind == "U" else C.hyp_D)(maj + minor + [p], lines, w2):
                minor.append(p); w = w2
        pts = maj + minor
        if len(minor) < 3 or not C.rank3(maj, lines): continue
        G = Geo(pts, C.lines_w(pts, lines, w), w)
        out.append((G, maj, set(minor)))
    return out
for kind in "UD":
    cnt = {"total": 0, "t>=4": 0, ">10 clases": 0, "masa>6": 0, "noC6": 0, "b'<0": 0, "nuevo": 0, "rectas pesadas": 0}
    for G, maj, mn in sample(kind, 5, 60):
        n, K, sec = profile(G); k = n-K; J = max([m-2 for m in sec], default=0)
        bp = bprime(n, K, sec); c6 = J < k and bp >= k//2 + comb(J, 2) + J - 1
        t = sum(1 for p in G.pts if G.w[p] == 2)
        big = max(G.wl(L) for L in G.lines)
        heavy = sum(1 for L in G.lines if G.wl(L) >= (4 if kind == "U" else 5) and any(p in mn for p in L))
        cnt["total"] += 1; cnt["t>=4"] += t >= 4; cnt[">10 clases"] += len(G.pts) > 10
        cnt["masa>6"] += big > 6; cnt["noC6"] += not c6; cnt["b'<0"] += bp < 0
        cnt["rectas pesadas"] += heavy > 0
        cnt["nuevo"] += (t >= 4 and len(G.pts) > 10 and big > 6 and not c6)
        order = C.order_by_heavy(G, mn, 4 if kind == "U" else 5)
        from insercion import build
        cert, why = build(G, maj, order, "dilated" if kind == "U" else "dprime")
        assert cert is not None, why
        assert check_ideal(cert.mons, target_h(G))[0]
    print(kind, cnt)
