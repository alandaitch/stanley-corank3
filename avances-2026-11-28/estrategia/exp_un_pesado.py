"""Experimento 10 (primer paso de la propuesta): un solo punto pesado fuera de L0.
Para cada instancia con un punto pesado p fuera de una recta de masa maxima y el resto unitario:
  real   = pila real con orden decreciente.
  pve    = PVE de la Conjetura P (piso grueso libre).
  pve_c  = PVE con el piso grueso igual a la contraccion real por p, en algun orden de grupos.
Uso: python3 exp_un_pesado.py cantidad semilla nmax
"""
import json
import random
import sys
import time
from itertools import permutations

from exp_ordenes import ordenes
from geom import Geo, catalogo, hvec_subsets
from milp import buscar_pve
from pilas import Buscador, composiciones, verificar_ideal

cant, seed, nmax = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
rng = random.Random(seed)
est = dict(instancias=0, real_falla=0, pve_falla=0, pve_si_real_no=0, pve_contraccion_falla=0,
           ejemplos=[])
t0 = time.time()
while est["instancias"] < cant and time.time() - t0 < 2400:
    m = rng.choice([6, 7, 8])
    big = rng.choice(catalogo(m))
    a = [1] * m
    p = rng.randrange(m)
    a[p] = rng.randint(3, 12)
    g = Geo(m, big, a)
    if g.n > nmax:
        continue
    K = max(g.w(x) for x in g.lmask)
    ords = [o for o in ordenes(g, "l0desc", rng) if o and o[0] == p]
    if not ords:
        continue  # p esta sobre toda recta de masa maxima
    est["instancias"] += 1
    o = ords[0]
    real = Buscador(g, rc="fijo", orden=list(o)).resolver() is not None
    h = hvec_subsets(g)
    taus = [a[j] for j in o]
    r, S = buscar_pve(h, taus, tiempo=120)
    if r == "si":
        assert verificar_ideal(S, h) == "ok"
    if not real:
        est["real_falla"] += 1
    if r != "si":
        est["pve_falla"] += 1
        est["ejemplos"].append(dict(big=g.big, a=a, orden=list(o), milp=r))
    elif not real:
        est["pve_si_real_no"] += 1
        ws = [g.w(x) for x in g.groups((1 << m) - 1, p)]
        ok = False
        for comp in composiciones(ws, "any"):
            rc, _ = buscar_pve(h, taus, tiempo=60, piso0=list(comp))
            if rc == "si":
                ok = True
                break
        if not ok:
            est["pve_contraccion_falla"] += 1
            if len(est["ejemplos"]) < 6:
                est["ejemplos"].append(dict(big=g.big, a=a, orden=list(o), nota="piso grueso no real"))
est["segundos"] = round(time.time() - t0, 1)
print(json.dumps(est, ensure_ascii=False))
