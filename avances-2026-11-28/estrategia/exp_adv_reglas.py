"""Experimento 11: ascenso de colinas contra una regla de pila real.
Reglas: desc1 (primer centro libre, despues el mas pesado), gdesc, gasc (orden de grupos),
l0desc (recta final de masa maxima y borrado decreciente fuera de ella),
lxdesc (alguna recta final y borrado decreciente fuera de ella), desc (orden global decreciente),
linea (pila libre cuyo resto final es una recta completa: Conjetura A_L).
Holgura = numero de primeros pasos (o de ordenes, para l0desc) que se completan con la regla.
Holgura 0 = la regla falla. Se registra la instancia y se verifica que A sigue valiendo.
Uso: python3 exp_adv_reglas.py fuente cantidad pasos semilla [regla] [pesomax]
Con l0desc (o desc) y n <= 45 tambien prueba la Conjetura P (o P2) con milp.buscar_pve en cada falla.
"""
import json
import random
import sys
import time

from exp_adversario import geometria
from geom import Geo, catalogo, pesos_azar
from pilas import Buscador


REGLA = sys.argv[5] if len(sys.argv) > 5 else "desc1"
WMAX = int(sys.argv[6]) if len(sys.argv) > 6 else 10 ** 6
KW = dict(linea=dict(rf="linea"), desc=dict(rc="desc"), desc1=dict(rc="desc1"), gdesc=dict(rg="desc"), gasc=dict(rg="asc"))


def holgura(g, tope):
    if REGLA in ("l0desc", "lxdesc"):
        from exp_ordenes import ordenes
        c = 0
        try:
            for o in ordenes(g, REGLA, random.Random(0)):
                if Buscador(g, rc="fijo", orden=list(o), limite=300000).resolver() is not None:
                    c += 1
        except TimeoutError:
            return None
        return c
    b = Buscador(g, limite=300000, **KW[REGLA])
    Q = (1 << g.m) - 1
    cnt = 0
    try:
        for j in range(g.m):
            Qn = Q & ~(1 << j)
            ws = [g.w(x) for x in g.groups(Q, j)]
            for comp in b.ordenes(ws, None, g.a[j]):
                if g.collinear(Qn):
                    cnt += 1
                else:
                    cuts, s = [], 0
                    for w in comp[:-1]:
                        s += w
                        cuts.append(s)
                    if b.resolver(Qn, tuple(cuts), 1) is not None:
                        cnt += 1
                if cnt >= tope:
                    return cnt
    except TimeoutError:
        return None
    return cnt


fuente, cant, pasos, seed = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
rng = random.Random(seed)
res = dict(regla=REGLA, fuente=fuente, semilla=seed, geometrias=0, evaluaciones=0, agotadas=0, fallas=[], hist={})
t0 = time.time()
for _ in range(cant):
    if fuente.startswith("cat"):
        m = int(fuente[3:])
        big = rng.choice(catalogo(m))
    else:
        m, big = geometria(fuente, rng)
    a = pesos_azar(m, rng, rng.choice(["u5", "u9", "geo", "pocos"]))
    cur = holgura(Geo(m, big, a), 50)
    if cur is None:
        res["agotadas"] += 1
        continue
    res["geometrias"] += 1
    for _p in range(pasos):
        if cur == 0:
            break
        b = list(a)
        for _k in range(rng.randint(1, 2)):
            i = rng.randrange(m)
            b[i] = min(WMAX, max(1, b[i] + rng.choice([-3, -2, -1, 1, 2, 3, 5, 8])))
        hb = holgura(Geo(m, big, b), cur + 1)
        res["evaluaciones"] += 1
        if hb is not None and hb <= cur:
            a, cur = b, hb
    k = str(cur if cur < 5 else "5+")
    res["hist"][k] = res["hist"].get(k, 0) + 1
    if cur == 0:
        g = Geo(m, big, a)
        reg = dict(m=m, big=g.big, a=a, n=g.n, A=Buscador(g).resolver() is not None)
        if REGLA in ("l0desc", "desc", "lxdesc") and g.n <= 60:
            # Conjetura P en la instancia donde la pila real falla
            from exp_ordenes import ordenes
            from geom import hvec_subsets
            from milp import buscar_pve
            from pilas import verificar_ideal
            h = hvec_subsets(g)
            pv = []
            for o in ordenes(g, REGLA, random.Random(0)):
                r, S = buscar_pve(h, [a[j] for j in o], tiempo=300)
                if r == "si":
                    assert verificar_ideal(S, h) == "ok"
                pv.append(r)
            reg["P"] = pv
            if "si" not in pv:
                print("ATENCION P sin PVE", g.big, a, pv, flush=True)
        res["fallas"].append(reg)
        print("FALLA", REGLA, m, g.big, a, flush=True)
res["segundos"] = round(time.time() - t0, 1)
print(json.dumps(res, ensure_ascii=False))
