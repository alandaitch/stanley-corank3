# Coordenadas de un rechazo estructural de (Gen): ¿qué fuerza la coincidencia?
import random, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import teorema_i as TI
from geo import *
pasos = [('libre',), ('libre',), ('libre',), ('cruce', 1, 2), ('cruce', 0, 3), ('cruce', 1, 4), ('libre',), ('cruce', 2, 5), ('cruce', 0, 2)]
random.seed(5)
TI.construir(9, pasos)  # primera corrida (construida)
st = random.getstate()
ap, fg = TI.construir(8, pasos[:8])
print('fg', fg)
def fl(z): return (float(z[0]), float(z[1]))
for i, c in enumerate(ap): print('apice', i, fl(c))
V = vertices(ap)
for v in sorted(V):
    P = sorted(soporte(ap, v))
    if len(P) >= 2: print('vertice', fl(v), P)
