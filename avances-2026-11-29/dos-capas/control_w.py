# Control del Teorema W en PG(2,q): dobles al azar, L0 con a0 dobles y u0 = 4|D| + 1 unidades.
# Cada pila se verifica contra h calculado desde la geometría.
import sys, random, time
from collections import Counter
from base import *
from alg_v import Falla
from teorema_w import construir_w
semilla, cuantos, q = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
rng = random.Random(semilla)
P, lines_all = pg_lines(q)
lineas_de = {}
C = Counter(); t0 = time.time(); c = 0; intentos = 0
out = open("control_w_%d.log" % semilla, "w")
while c < cuantos and intentos < 5000:
    intentos += 1
    L0 = lines_all[rng.randrange(len(lines_all))]
    a0 = rng.choice([3, 3, 4])
    x = rng.randint(3, 6)
    Dn = a0 + x
    u0 = 4*Dn + 1 + rng.randint(0, 2)
    if a0 + u0 > len(L0):
        continue
    en0 = rng.sample(L0, a0 + u0)
    dob0, uni = en0[:a0], en0[a0:]
    fuera = [p for p in range(len(P)) if p not in set(L0)]
    ext = rng.sample(fuera, x)
    pts = dob0 + uni + ext
    lines = [frozenset(l) for l in restrict(pts, lines_all)]
    w = {p: 1 for p in uni}; w.update({p: 2 for p in dob0 + ext})
    dset = set(dob0 + ext)
    L0f = [L for L in lines if set(en0) <= L][0]
    if any(len(L & dset) > a0 for L in lines if L != L0f):
        continue
    c += 1
    dpr = [(len(L & dset), len(L - dset) > 0) for L in lines if L != L0f and len(L & dset) >= 1]
    try:
        fl = construir_w(a0, x, u0, dpr)
        an = all(nested_ok(fl[i][1], fl[i+1][1], fl[i+1][0]) for i in range(len(fl) - 1))
        res = check_ideal(stack_ideal(fl), target_h(Geo(pts, lines, w)))[1] if an else "no anidado"
    except Falla as e:
        res = "falla: %s" % e
    C[res] += 1
    print(a0, x, u0, "n", sum(w.values()), "rectas con >=3 dobles:", sum(1 for d, _ in dpr if d >= 3), res, file=out, flush=True)
print(dict(C), "segundos", round(time.time() - t0), file=out, flush=True)
print(dict(C), "segundos", round(time.time() - t0))
