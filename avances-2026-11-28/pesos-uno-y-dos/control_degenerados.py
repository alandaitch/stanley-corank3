# Control de los casos degenerados de U (dobles colineales) y D (unidades colineales):
# base = recta m de la clase mayoritaria + un ápice de la otra clase.
import random
from nucleo import *
from insercion import build
import control_teoremas_UD as C
rng = random.Random(11)
res = {"U": [0, 0], "D": [0, 0]}
while min(v[0] for v in res.values()) < 25:
    kind = rng.choice("UD")
    q = rng.choice([5, 7]); P, lines = pg_lines(q)
    m = rng.choice(lines)
    t = rng.randint(2 if kind == "U" else 3, len(m))
    mp = rng.sample(m, t)
    big, small = (2, 1) if kind == "U" else (1, 2)
    w = {p: big for p in mp}
    others = [p for p in range(len(P)) if p not in m]; rng.shuffle(others)
    apex = others[0]; w[apex] = small
    minor = []
    for p in others[1:]:
        if len(minor) >= rng.randint(1, 8): break
        w2 = dict(w); w2[p] = small
        if (C.hyp_U if kind == "U" else C.hyp_D)(mp + [apex] + minor + [p], lines, w2):
            minor.append(p); w = w2
    # el ápice también debe cumplir la hipótesis (se chequea en el conjunto final)
    pts = mp + [apex] + minor
    if not (C.hyp_U if kind == "U" else C.hyp_D)(pts, lines, w): continue
    G = Geo(pts, C.lines_w(pts, lines, w), w)
    order = C.order_by_heavy(G, set(minor), 4 if kind == "U" else 5)
    cert, why = build(G, (mp, apex), order, "rank2")
    if cert is None or not check_ideal(cert.mons, target_h(G))[0]:
        res[kind][1] += 1; print("FALLA", kind, why, q, pts, w); continue
    res[kind][0] += 1
print("degenerados [verificados, fallas]:", res)
