"""Experimento 8: soporte de PALOMAR (m=3, siete puntos) con pesos chicos.
Busca pesos donde la pila real falla para todo orden decreciente con recta final maxima
y prueba la PVE de la Conjetura P con dos metodos (pve_directo2 y milp.buscar_pve).
Uso: python3 exp_palomar_chico.py nmax
"""
import itertools
import json
import random
import sys
import time

from exp_ordenes import ordenes
from geom import Geo, hvec_subsets
from milp import buscar_pve
from palomar import palomar
from pilas import Buscador, verificar_ideal
from pve_directo import buscar_directo2, ideal_pve

nmax = int(sys.argv[1])
m, big, _, _ = palomar(3)
est = dict(casos_real_falla=0, pve_si=0, pve_no=0, milp_coincide=0, milp_indeciso=0, ejemplos=[])
t0 = time.time()
for z in (1, 2, 3):
    for an in itertools.combinations(range(2, 16), 3):
        for x in [(1, 1, 1), (1, 1, 2), (1, 2, 2), (2, 2, 2)]:
            a = [z] + list(x) + list(an)
            g = Geo(m, big, a)
            if g.n > nmax:
                continue
            ords = ordenes(g, "l0desc", random.Random(0))
            if any(Buscador(g, rc="fijo", orden=list(o)).resolver() is not None for o in ords):
                continue
            est["casos_real_falla"] += 1
            h = hvec_subsets(g)
            for o in ords:
                taus = [a[j] for j in o]
                rm, S = buscar_pve(h, taus, tiempo=300)
                r = None
                if rm == "si":
                    assert verificar_ideal(S, h) == "ok"
                    r = "ideal verificado"
                    if g.n <= 14:
                        r2, _ = buscar_directo2(h, taus)
                        est["milp_coincide"] += r2 is not None
                else:
                    r2, _ = buscar_directo2(h, taus)
                    if r2 is not None:
                        assert verificar_ideal(ideal_pve(g.n, taus, r2), h) == "ok"
                        r = r2
                    if rm == "?":
                        est["milp_indeciso"] += 1
                if r is not None:
                    est["pve_si"] += 1
                    if len(est["ejemplos"]) < 3:
                        est["ejemplos"].append(dict(a=a, n=g.n, orden=list(o), espesores=taus,
                                                    composiciones=r))
                else:
                    est["pve_no"] += 1
                    est.setdefault("pve_no_ejemplos", []).append(dict(a=a, orden=list(o)))
est["segundos"] = round(time.time() - t0, 1)
print(json.dumps(est, ensure_ascii=False))
