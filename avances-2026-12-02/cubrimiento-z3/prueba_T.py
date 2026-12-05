# Teorema T: R en posicion general, sin fusiones. sigma = (f; resto en peso decreciente), omega = bloques.
import random, itertools, sys
from base import *
from geo_lr import *

def teorema_T_orden(k, rlines, host_pt, sigma):
    """omega = [bloque_k, ..., bloque_2], bloque_t = (u_{1t}, ..., u_{t-1,t}) en indices de sigma."""
    idx = {frozenset(l): i for i, l in enumerate(rlines)}
    om = []
    for t in range(k - 1, 0, -1):
        for s in range(t):
            i = idx[frozenset((sigma[s], sigma[t]))]
            om.append(host_pt[i] if host_pt[i] is not None else frozenset(rlines[i]))
    return om

rng = random.Random(7)
tot = 0; fails = 0; ideales = 0
for it in range(int(sys.argv[1]) if len(sys.argv) > 1 else 400):
    k = rng.choice([3, 4, 5, 6])
    rlines = [frozenset(c) for c in itertools.combinations(range(k), 2)]
    absent = [i for i in range(len(rlines)) if rng.random() < 0.2]
    n_free = rng.randint(0, 2)
    geo, Lpts, host_pt = build_LR(k, rlines, [], absent, n_free)
    if len(Lpts) < 2:
        continue
    small = it % 4 == 0
    if small:
        a = [rng.randint(1, 3) for _ in range(geo.m)]
    else:
        a = [rng.choice([1, 2, 5, 30, 200, 1000]) + rng.randint(0, 3) for _ in range(geo.m)]
    f = rng.randrange(k)
    rest = sorted([r for r in range(k) if r != f], key=lambda r: -a[r])
    sigma = [f] + rest
    om = teorema_T_orden(k, rlines, host_pt, sigma)
    free = [p for p in Lpts if p not in om]
    for p in free:  # puntos libres en cualquier lugar
        om.insert(rng.randint(0, len(om)), p)
    dels, orders = token_stack(geo, k, Lpts, sigma, om)
    ok, msg = check_stack(geo, a, dels, orders)
    tot += 1
    if not ok:
        fails += 1
        print("FALLA", k, a, sigma, msg)
        continue
    # cobertura == lema 4 en cada transicion
    for s in range(len(dels) - 1):
        assert cobertura(orders[s], orders[s + 1], a[dels[s + 1]], a)
    if small and sum(a) <= 34:
        G = ideal_1eje(geo, a, dels, orders)
        hv = geo.hvec(a)
        assert hv == geo.hvec_bases(a), "hvec vs borrado-contraccion"
        ok2, msg2 = check_ideal(G, hv, sum(a))
        ideales += 1
        if not ok2:
            fails += 1
            print("IDEAL FALLA", k, a, msg2)
print("Teorema T: casos", tot, "fallas", fails, "ideales 3D verificados", ideales)
