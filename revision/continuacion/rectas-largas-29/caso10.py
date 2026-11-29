# Caso de 10 puntos: el paso por el cruce L_1 ∩ L_8 hereda un (Gen) roto de forma estructural.
import random, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import teorema_i as TI
from geo import *
pasos = [('libre',), ('libre',), ('libre',), ('cruce', 1, 2), ('cruce', 0, 3), ('cruce', 1, 4), ('libre',), ('cruce', 2, 5), ('cruce', 0, 2), ('cruce', 1, 8)]
trip = [frozenset([p, q, e]) for e, s in enumerate(pasos) if s[0] == 'cruce' for p, q in [s[1:]]]
print('ternas', [sorted(t) for t in trip])
random.seed(11)
exito = 0
for it in range(12):
    ap, fg = TI.construir(10, pasos)
    if ap is None:
        print('corrida', it, 'abortada (Gen)'); continue
    V, E, c = celdas(ap)
    tri = {soporte(ap, v) for v in V if len(soporte(ap, v)) >= 3}
    ok = tri == set(trip) and TI.pg(ap)
    w = [1] * 10
    okh = hilb_gamma(ap, w, V)[0] == h_dual(10, [sorted(t) for t in trip], w)
    exito += ok and okh
    print('corrida', it, 'rechazos Gen', fg, 'N_A=N', ok, 'H', okh, flush=True)
print('exitos', exito)
