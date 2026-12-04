# Certificado en 3 ejes, armado a mano, para la instancia que quedo sin decidir en gp_ag_sin_cw2b.py (sin CW ni CW' hallados).
# Idea de dos escalas: los tres puntos pesados de R (29, 23, 12) van primero por el eje z, como una pila de 1 eje con
# "la clase que muere al final". Lo que queda es L mas dos puntos de R de peso 1: ahi vale CW (rho <= 2).
# Control: se arma Gamma completo (programa de otra IA) y se chequea ideal de orden, pureza y conteo contra h.
import sys, os
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, "..", "..", "avances-2026-12-02", "insercion"))
from sondeo_general import GeoGen
from gp5_4_ag_lib import full_check_3axis, hvec

pos = [[(0, 3), (2, 4)], [(1, 4)], [(1, 2), (3, 4)], [(0, 1)], [(0, 4)], [(0, 2)]]
g = GeoGen(5, pos, 2)
a = {'r0': 29, 'r1': 1, 'r2': 1, 'r3': 12, 'r4': 23, 'u0': 4, 'u1': 1, 'u2': 3, 'u3': 2, 'u4': 4, 'u5': 1, 'f0': 1, 'f1': 3}

def ordenar(clases, primero=(), ultimo=()):
    """Ordena clases: primero las que contienen un punto de 'primero' (en ese orden), ultimo las de 'ultimo'; el resto por peso creciente."""
    def clave(c):
        for i, x in enumerate(primero):
            if x in c: return (0, i, 0)
        for i, x in enumerate(ultimo):
            if x in c: return (2, i, 0)
        return (1, sum(a[y] for y in c), sorted(c)[0])
    return sorted(clases, key=clave)

Q = set(g.points); et = []
setR = set(g.R)
# --- eje z, parte 1: puntos pesados de R, del mas pesado al mas liviano. La clase de la ficha que muere va ultima.
et.append(('r0', 2, (0, 1), ordenar(g.classes(Q, 'r0'), ultimo=['r4']))); Q.discard('r0')
et.append(('r4', 2, (0, 1), ordenar(g.classes(Q, 'r4'), ultimo=['r3']))); Q.discard('r4')
et.append(('r3', 2, (0, 1), ordenar(g.classes(Q, 'r3'), ultimo=['u4']))); Q.discard('r3')
# --- eje z, parte 2: puntos de L pelados (CW sobre L mas r1, r2). Rayos primero, la clase de L ultima.
for u in ['u3', 'u2', 'f1']:
    cl = g.classes(Q, u)
    et.append((u, 2, (0, 1), [c for c in cl if c <= setR] + [c for c in cl if not (c <= setR)])); Q.discard(u)
# --- eje y: pila H2 de lo que queda, con extremos u0 (primero) y u4 (ultimo).
for q in ['r1', 'r2']:
    cl = g.classes(Q, q)
    et.append((q, 1, (2, 0), ordenar(cl, primero=['u0'], ultimo=['u4']))); Q.discard(q)
for e in et: print(e[0], "eje", "xyz"[e[1]], [(sorted(c), sum(a[x] for x in c)) for c in e[3]])
n = sum(a.values())
ok, msg = full_check_3axis(g, a, et)
print("masa total", n, "| chequeo completo de Gamma (ideal de orden, pureza, conteo contra h):", ok, msg)
