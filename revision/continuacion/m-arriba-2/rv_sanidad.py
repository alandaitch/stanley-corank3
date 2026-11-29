# Sanidad del verificador: sistemas que violan sólo (B3) o (B4), y pilas alteradas.
import sys, os, random, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rv_nucleo import *
from rv_geo import *
from rv_P2 import familias, geos_catalogo, pesos
rng = random.Random(7)
res = {}
for pts, rect in geos_catalogo(rng, 1500):
    L0, peso = pesos(pts, rect, rng)
    G = Geo(pts, rect, peso); L0i = frozenset(G.idx[p] for p in L0); K = G.masa(L0i)
    if (G.n-K) % 2 or K < 3 or G.n-K < 2: continue
    P = G.perfil(L0i)
    if not P['A_ok']: continue
    h = G.h()
    for odd in list(familias(P['RO'], P['x'], 50)):
        for even in list(familias(P['RE'], P['x'], 50))[:5]:
            ok, m = chequear_B(P, odd, even)
            if m not in ('B3', 'B4'): continue
            try:
                pisos = construir(P, odd, even, rng=rng)
                v = ventanas_ok(pisos); r = verificar_pila(pisos, h) if v else (False, 'ventanas')
                out = r[1]
            except ValueError as e:
                out = 'construccion: ' + str(e)[:20]
            key = m + ' -> ' + out
            res[key] = res.get(key, 0) + 1
    # pila valida alterada: cambiar un 1+2 por 2+1 en un piso no debe romper; cambiar orden de ladrillos si
print(res)
# pilas alteradas sobre PG(2,7): invertir un piso o mover una parte
import json as _j
d = _j.load(open('rv_pg7_perfiles.json'))
P, h = d['P'], d['h']
pisos = construir(P, [[7,2,1],[7],[1]], [[2,1]], rng=random.Random(3))
cnt = {}
for s in range(len(pisos)):
    for modo in ('rev', 'swap'):
        q = [list(c) for _, c in pisos]
        if modo == 'rev': q[s] = q[s][::-1]
        else:
            if len(q[s]) < 3: continue
            q[s][0], q[s][1] = q[s][1], q[s][0]
            q[s][0] += 1; q[s][-1] -= 1
            if q[s][-1] < 1: continue
        pp = [(2, c) for c in q]
        r = verificar_pila(pp, h)
        k = modo + ':' + r[1] + ':vent=' + str(ventanas_ok(pp))
        cnt[k] = cnt.get(k, 0) + 1
print(cnt)
