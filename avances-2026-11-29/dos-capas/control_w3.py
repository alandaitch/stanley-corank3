# Control del Teorema W, parte (b): unidades en L0, u0 = 7|D| + 4, sin condición sobre los dobles.
# PG(2,q). Dobles exteriores en grilla (filas b >= 1), pocos dobles en L0 (recta b = 0).
# L0 ∩ D no es recta máxima de los dobles en la mayoría de los casos. Cada pila se verifica contra h.
import sys, random, time
from collections import Counter
from base import *
from alg_v import Falla
from teorema_w import construir_w
semilla, cuantos, q = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
rng = random.Random(semilla)
P, lines_all = pg_lines(q)
idx = {p: i for i, p in enumerate(P)}
C = Counter(); t0 = time.time(); c = 0
out = open("control_w3_%d.log" % semilla, "w")
while c < cuantos:
    w_, h_ = rng.choice([(3, 2), (4, 2), (3, 3), (5, 2), (4, 3), (6, 2)])
    ext = [(1, i, j) for i in range(w_) for j in range(1, h_ + 1)]
    ext = rng.sample(ext, len(ext) - rng.randint(0, 2))
    a0 = rng.choice([0, 0, 1, 2])
    dob0 = [(1, i, 0) for i in rng.sample(range(w_ + 2), a0)]
    Dn = len(dob0) + len(ext)
    u0 = 7*Dn + 4
    libres = [(1, a, 0) for a in range(q) if (1, a, 0) not in dob0] + [(0, 1, 0)]
    if u0 > len(libres):
        continue
    cerca = [p for p in libres if p[0] == 1 and p[1] < w_ + 6]
    lejos = [p for p in libres if p not in cerca]
    # el punto del infinito de L0 va primero: las filas de la grilla pasan a ser rectas impares largas
    lejos = [p for p in lejos if p != (0, 1, 0)]
    uni = ([(0, 1, 0)] + cerca + rng.sample(lejos, len(lejos)))[:u0]
    pts = [idx[p] for p in dob0 + ext + uni]
    lines = [frozenset(l) for l in restrict(pts, lines_all)]
    wt = {idx[p]: 1 for p in uni}; wt.update({idx[p]: 2 for p in dob0 + ext})
    dset = {idx[p] for p in dob0 + ext}
    L0f = [L for L in lines if {idx[p] for p in uni} <= L][0]
    c += 1
    dpr = [(len(L & dset), len(L - dset) > 0) for L in lines if L != L0f and len(L & dset) >= 1]
    dmax = max(d for d, _ in dpr)
    try:
        fl = construir_w(a0, len(ext), u0, dpr, general=True)
        an = all(nested_ok(fl[i][1], fl[i+1][1], fl[i+1][0]) for i in range(len(fl) - 1))
        res = check_ideal(stack_ideal(fl), target_h(Geo(pts, lines, wt)))[1] if an else "no anidado"
    except Falla as e:
        res = "falla: %s" % e
    C[res] += 1
    print("a0", a0, "x", len(ext), "u0", u0, "n", sum(wt.values()), "| mayor recta de dobles:", dmax,
          "| impares con >=3 dobles:", sum(1 for d, u in dpr if d >= 3 and u), "|", res, file=out, flush=True)
print(dict(C), "segundos", round(time.time() - t0), file=out, flush=True)
print(dict(C), "segundos", round(time.time() - t0))
