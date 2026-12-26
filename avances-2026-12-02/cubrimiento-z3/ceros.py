# Prueba de la reduccion (R2): un anfitrion de peso 0 equivale a un punto ausente.
# Construye la geometria SIN esos puntos y verifica el ideal de la construccion hallada con pesos 0.
import random, sys
from base import Geo, check_ideal
from cubrir import *
from arena import find_A2
from explicito import ideal_stack, ideal_C
from fichas2 import rlines_from_triples

def geo_sin_ceros(conf, w):
    k, nh = conf.k, conf.nh
    vivos = [x for x in range(nh) if w[k + x] > 0]
    idx = {x: k + i for i, x in enumerate(vivos)}
    big = []
    if len(vivos) >= 3: big.append(frozenset(idx[x] for x in vivos))
    for i, l in enumerate(conf.rl):
        h = conf.host[i]
        s = frozenset(l) | ({idx[h]} if h in idx else set())
        if len(s) >= 3: big.append(s)
    geo = Geo(k + len(vivos), big)
    a = [w[i] for i in range(k)] + [w[k + x] for x in vivos]
    return geo, a

rng = random.Random(3)
cnt = {"A": [0, 0, 0], "C": [0, 0, 0], "A2": [0, 0, 0]}
for which, kk, big in (("gp4", 4, []), ("gp5", 5, []), ("c3a", 5, [(0, 1, 2)]), ("c3b", 5, [(0, 1, 2), (0, 3, 4)]), ("k1", 4, [(0, 1, 2)])):
    rl = rlines_from_triples(kk, big)
    nl = len(rl)
    pe = [(i, j) for i in range(nl) for j in range(i + 1, nl) if not (rl[i] & rl[j])]
    for it in range(int(sys.argv[1]) if len(sys.argv) > 1 else 12):
        rng.shuffle(pe); used = set(); pat = []
        nm = rng.randint(0, 3)
        for (i, j) in pe:
            if len(pat) == nm: break
            if i in used or j in used: continue
            pat.append((i, j)); used |= {i, j}
        host, nh = hosts_from_groups(nl, pat)
        conf = Conf(kk, rl, host, nh)
        while True:
            hw = [0 if rng.random() < 0.35 else rng.randint(1, 3) for _ in range(nh)]
            if sum(1 for v in hw if v > 0) >= 2: break
        w = [rng.randint(1, 3) for _ in range(kk)] + hw
        geo, a = geo_sin_ceros(conf, w)
        hv = geo.hvec(a)
        assert hv == geo.hvec_bases(a)
        for name, fam in (("A", find_A), ("C", find_C), ("A2", lambda c, ww: find_A2(c, ww, max_sigmas=5))):
            wp = [50 * v if v > 0 else 1 for v in w]   # punto positivo cercano al borde
            r = fam(conf, wp)
            if r is None: continue
            desc, cone = r
            if not in_cone(cone, w):
                cnt[name][2] += 1
                continue
            if desc[0] == "A": G = ideal_stack(conf, desc[1], [desc[2]] * conf.k, w, sum(w))
            elif desc[0] == "A2": G = ideal_stack(conf, desc[1], desc[2], w, sum(w))
            else: G = ideal_C(conf, desc, w)
            ok, msg = check_ideal(G, hv, sum(w))
            cnt[name][0] += 1
            if not ok:
                cnt[name][1] += 1
                print("FALLA", which, name, "pat", pat, "w", w, msg, desc)
print("con anfitriones de peso 0 (ausentes): [hechas, fallas, fuera del cono]", cnt)
