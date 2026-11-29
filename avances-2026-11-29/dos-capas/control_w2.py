# Control del Teorema W con dobles en grilla (muchas rectas con tres o más dobles).
# PG(2,q), dobles en {0..w-1} x {0..h-1} menos algunos puntos; L0 es la recta b = 0.
# Unidades: 4|D| + 1 puntos de L0 cercanos a la grilla. Con un cuarto argumento usa grillas grandes (x >= 9). Cada pila se verifica contra h.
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
out = open("control_w2_%d.log" % semilla, "w")
while c < cuantos:
    grandes = len(sys.argv) > 4
    w_, h_ = rng.choice([(4, 4), (5, 3), (5, 4), (6, 3), (4, 5)] if grandes else [(3, 2), (3, 3), (4, 2), (4, 3), (5, 2), (4, 4), (5, 3)])
    ext = [(1, i, j) for i in range(w_) for j in range(1, h_)]
    quitar = rng.randint(0, 2) if grandes else rng.randint(0, max(0, len(ext) - 3))
    ext = rng.sample(ext, len(ext) - quitar)
    dob0 = [(1, i, 0) for i in range(w_)]
    Dn = len(dob0) + len(ext)
    u0 = 4*Dn + 1
    cand = [(1, a % q, 0) for a in list(range(w_, w_ + u0)) ]
    cand = cand[:u0 - 1] + [(0, 1, 0)]
    if w_ + u0 - 1 > q:
        continue
    uni = cand
    pts = [idx[p] for p in dob0 + ext + uni]
    assert len(set(pts)) == len(pts)
    lines = [frozenset(l) for l in restrict(pts, lines_all)]
    wt = {idx[p]: 1 for p in uni}; wt.update({idx[p]: 2 for p in dob0 + ext})
    dset = {idx[p] for p in dob0 + ext}
    L0f = [L for L in lines if {idx[p] for p in dob0 + uni} <= L][0]
    a0 = len(dob0)
    if any(len(L & dset) > a0 for L in lines if L != L0f):
        continue
    c += 1
    dpr = [(len(L & dset), len(L - dset) > 0) for L in lines if L != L0f and len(L & dset) >= 1]
    try:
        fl = construir_w(a0, len(ext), u0, dpr)
        an = all(nested_ok(fl[i][1], fl[i+1][1], fl[i+1][0]) for i in range(len(fl) - 1))
        res = check_ideal(stack_ideal(fl), target_h(Geo(pts, lines, wt)))[1] if an else "no anidado"
    except Falla as e:
        res = "falla: %s" % e
    C[res] += 1
    print("grilla", w_, h_, "a0", a0, "x", len(ext), "u0", u0, "n", sum(wt.values()),
          "| rectas pares con >=3 dobles:", sum(1 for d, u in dpr if d >= 3 and not u),
          "| impares con >=3 dobles:", sum(1 for d, u in dpr if d >= 3 and u),
          "| impares con 2 dobles:", sum(1 for d, u in dpr if d == 2 and u), "|", res, file=out, flush=True)
print(dict(C), "segundos", round(time.time() - t0), file=out, flush=True)
print(dict(C), "segundos", round(time.time() - t0))
