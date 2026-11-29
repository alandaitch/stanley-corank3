# ¿Puede fallar N_par >= W° (es decir, área libre de S° >= Z) bajo las hipótesis de la construcción 10.4?
# Se toman S' chicos, a0 chico, muchas unidades y emparejamientos maximales. Mide el mínimo de N_par - W°.
import sys, random, itertools
from math import comb
from collections import Counter
from base import *

st = Counter()
peor = [None]

def mira(m, L, L0p, u0, rng):
    X = [p for p in range(m) if p not in L0p]
    x = len(X)
    a0 = len(L0p)
    t = u0 // 2
    sec = [len(y) for y in L if y != L0p and len(y) >= 3]
    J = max(sec) - 2 if sec else 0
    if x < 2 or a0 + t < J + 2 or a0 + t < 2:
        return
    # emparejamientos maximales voraces, uno por unidad
    libres_ = set(y for y in L if len(y) == 2 and not (y & L0p))
    E = 0
    for _ in range(u0):
        cand = sorted(libres_, key=sorted)
        rng.shuffle(cand)
        vistos = set()
        for par in cand:
            if not (par & vistos):
                vistos |= par
                libres_.discard(par)
                E += 1
    es_recta = L0p in set(L)
    Npar = len(L) - (1 if es_recta else 0) - E
    n2, K2 = x + a0 + t, a0 + t
    tr = []
    ch = dprima(n2, K2, sec, tr)
    if ch is None:
        st["D' no termina"] += 1
        return
    libres = tr[-1]["final_libres"] if tr else sorted([x]*K2 + list(range(1, x)))
    b2 = Npar + E + t*x
    W = b2 - sum(libres)
    st["casos"] += 1
    if Npar < W:
        st["N_par < W°"] += 1
    if peor[0] is None or Npar - W < peor[0][0]:
        peor[0] = (Npar - W, m, a0, u0, x, J, E, Npar, W, sorted(sec, reverse=True))

rng = random.Random(int(sys.argv[2]))
for it in range(int(sys.argv[1])):
    if rng.random() < 0.5:
        q = rng.choice([3, 5, 7])
        P, lines = pg_lines(q)
        sub = rng.sample(range(len(P)), rng.randint(5, min(len(P), 22)))
        r = subespacio(q, sub)
        if r is None:
            continue
        m, L = r
    else:
        # dos o tres rectas largas más puntos sueltos: espacios con pocas rectas largas
        from contra_109 import construir
        Jx = rng.randint(2, 8)
        zz = rng.randint(1, 5)
        res = construir(Jx, zz, rng.randint(0, comb(zz, 2)), rng.randint(0, zz*(Jx - 1)), semilla=rng.randrange(10**6), intentos=3)
        if res is None:
            continue
        m, L = res
    big = max(len(y) for y in L)
    tipo = rng.random()
    if tipo < 0.3:
        L0p = frozenset()
    elif tipo < 0.6:
        L0p = frozenset([rng.randrange(m)])
    else:
        L0p = rng.choice([y for y in L])
    for u0 in (2*big, 2*big + 1, 2*big + 6, 4*big):
        mira(m, L, L0p, u0, rng)
for kk in sorted(st):
    print(kk, st[kk])
print("mínimo de N_par - W° (dif, m, a0, u0, x, J, E, N_par, W°, rectas):", peor[0])
