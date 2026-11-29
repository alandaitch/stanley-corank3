# Contraejemplo PG(2,7), n=23: perfil propio, sistema del autor (10.4), pila y verificación.
import json, os, random, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rv_nucleo import *
from rv_geo import *

q = 7
pts, rectas = pg_rectas(q)
idx = {p: i for i, p in enumerate(pts)}
d = json.load(open(os.path.join(BASE, 'revision/continuacion/m-arriba/rev_contra2.log')))
coords = [tuple(v) for v in d['coordenadas'].values()]
unid = [tuple(u) for u in d['unidades']]
sub = [idx[c] for c in coords]
# L0: recta con las 7 unidades
L0full = [L for L in rectas if all(idx[u] in L for u in unid)][0]
peso = {p: 2 for p in sub}
for u in unid:
    peso[idx[u]] = 1
R = restringir(rectas, sub)
G = Geo(sub, R, peso)
L0 = frozenset(G.idx[p] for p in L0full if p in set(sub))
print("n", G.n, "K", G.masa(L0), "|L0|", len(L0))
h = G.h()
P = G.perfil(L0)
print("perfil", {k: P[k] for k in ('x', 'RO', 'RE', 'bO', 'bE', 'A_ok')})
allm = [G.masa(L) for L in G.rectas]
print("h conteo == h formula:", h == h_formula(G.n, allm))
odd = [[7, 2, 1], [7], [1]]
even = [[2, 1]]
print("B:", chequear_B(P, odd, even))
rng = random.Random(1)
ok = 0
for t in range(200):
    pisos = construir(P, odd, even, rng=rng, orden='azar')
    v = ventanas_ok(pisos)
    r = verificar_pila(pisos, h)
    if v and r[0]:
        ok += 1
    else:
        print("FALLA", v, r, pisos)
        break
print("pilas verificadas", ok, "de 200")
print("ejemplo", pisos)
# el caso n=21 de la sección 7
d2 = json.load(open(os.path.join(BASE, 'avances-2026-11-28/m-arriba/contraejemplo_pistas.json')))
q2 = d2['q']
pts2, rectas2 = pg_rectas(q2)
idx2 = {p: i for i, p in enumerate(pts2)}
X = [idx2[tuple(c)] for c in d2['X']]
L0p = [idx2[tuple(c)] for c in d2['L0']]
sub2 = X + L0p
peso2 = {p: 2 for p in X}
for p in L0p:
    peso2[p] = 1
G2 = Geo(sub2, restringir(rectas2, sub2), peso2)
L02 = frozenset(G2.idx[p] for p in L0p)
P2 = G2.perfil(L02)
h2 = G2.h()
print("n=21: n", G2.n, "K", G2.masa(L02), {k: P2[k] for k in ('x', 'RO', 'RE', 'bO', 'bE', 'A_ok')})
json.dump(dict(P=P, h=h, P2=P2, h2=h2), open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'rv_pg7_perfiles.json'), 'w'))
