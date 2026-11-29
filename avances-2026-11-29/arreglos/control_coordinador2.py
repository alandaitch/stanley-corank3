# Control 2: (a) arboles de bloques triples en PG; (b) caso degenerado con rayos superpuestos.
import random, itertools, sys
exec(open('control_coordinador.py').read().split("random.seed")[0])

def general_check(apex, w):
    m = len(apex); n = sum(w)
    pts = set(norm(c) for c in apex)
    for i, j in itertools.combinations(range(m), 2):
        if gp(apex[i], apex[j]): pts.add(inter(apex[i], apex[j]))
    gens = set(stype(v, apex, w) for v in pts)
    def inI(mn): return any(all(mn[k] >= g[k] for k in range(3)) for g in gens)
    Gam = []
    for deg in range(0, n+1):
        layer = [(a, b, deg-a-b) for a in range(deg+1) for b in range(deg+1-a) if not inI((a, b, deg-a-b))]
        Gam.append(layer)
    hil = [len(l) for l in Gam]
    if hil[-1] != 0: return None  # no artiniano
    while hil and hil[-1] == 0: hil.pop()
    S = set(mn for l in Gam for mn in l); top = len(hil)-1
    pure = all(sum(mn) == top or any(tuple(mn[k]+(1 if k == j else 0) for k in range(3)) in S for j in range(3)) for mn in S)
    return hil, pure, top

random.seed(int(sys.argv[1]))
mode = sys.argv[2]
tot = bad = 0
if mode == "arbol":
    for trial in range(300):
        while True:
            apex = [(random.randint(-30, 30), random.randint(-30, 30), 0)]
            nb = random.randint(1, 3)
            for _ in range(nb):
                c = random.choice(apex); j = random.randrange(3); t = random.randint(1, 25)
                v = list(c); v[j] -= t
                for jj in range(3):
                    if jj != j:
                        cc = list(v); cc[jj] += random.randint(1, 25); apex.append(norm(cc))
            while len(apex) < 4: apex.append((random.randint(-30, 30), random.randint(-30, 30), 0))
            if len(apex) <= 7 and all(gp(a, b) for a, b in itertools.combinations(apex, 2)): break
        w = [random.randint(1, 2) for _ in apex]
        if sum(w) > 12: continue
        r = check(apex, w)
        if r is None: continue
        tot += 1
        if not (r[0] and r[1] and r[2]):
            bad += 1; print("FALLA", apex, w, r)
    print("arboles de triples:", tot, "fallas:", bad)
else:
    # recta de 4 o 5 puntos con rayos superpuestos + puntos genericos
    stats = {}
    for trial in range(400):
        v = (0, 0, 0)
        k = random.choice([4, 5])
        dirs = [0, 1, 2] + [random.randrange(3) for _ in range(k-3)]
        apex = []
        used = {0: set(), 1: set(), 2: set()}
        for j in dirs:
            while True:
                t = random.randint(1, 20)
                if t not in used[j]: used[j].add(t); break
            c = list(v); c[j] += t; apex.append(norm(c))
        extra = random.randint(1, 2)
        for _ in range(extra): apex.append((random.randint(-40, 40), random.randint(-40, 40), 0))
        m = len(apex)
        w = [random.randint(1, 2) for _ in range(m)]
        if sum(w) > 12: continue
        # matroide esperada: recta larga {0..k-1} y los demas pares como rectas de 2, si no hay otras concurrencias
        blocks = [frozenset(range(k))]
        for i, j in itertools.combinations(range(m), 2):
            if not (i < k and j < k): blocks.append(frozenset([i, j]))
        h = hvec_from_N(m, blocks, w)
        r = general_check(apex, w)
        key = "no artiniano" if r is None else ("igual a h" if r[0] == h else "distinto de h") + (", puro" if r[1] else ", no puro")
        stats[key] = stats.get(key, 0) + 1
        if r is not None and r[0] != h and stats[key] <= 2: print("ejemplo distinto:", apex, w, r[0], h)
    print(stats)
