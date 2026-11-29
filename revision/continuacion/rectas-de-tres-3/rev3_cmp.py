"""Compara buscar(compat_dom) con buscar_dom2 en ordenes al azar de 7 y 8 puntos; valida las pilas halladas.
Uso: python3 rev3_cmp.py N semilla"""
import json, random, sys
from rev3_lib import Geo, buscar, buscar_dom2, compat_dom, orden_borrado, pisos, prefijos

N, sem = int(sys.argv[1]), int(sys.argv[2])
rnd = random.Random(sem)
cats = {m: json.load(open("catalogo_pts_%d.json" % m)) for m in (7, 8)}
dif = 0; si = 0; no = 0
for it in range(N):
    m = rnd.choice([7, 8])
    g = Geo(m, [tuple(t) for t in rnd.choice(cats[m])])
    rango = list(range(m)); rnd.shuffle(rango)
    p1 = rnd.randrange(m)
    P = pisos(g, orden_borrado(g, p1, rango))
    a = buscar(P, compat_dom(P, rango)); b = buscar_dom2(P, rango)
    if (a is None) != (b is None):
        dif += 1; print("DIF", m, g.ternas, rango, p1)
    if b is not None:
        fac = compat_dom(P, rango)
        assert all(all(fac(s, b[s])(S) for S in prefijos(P[s + 1][1], b[s + 1])) for s in range(len(P) - 1))
        si += 1
    else:
        no += 1
print("diferencias", dif, "con pila", si, "sin pila", no)
