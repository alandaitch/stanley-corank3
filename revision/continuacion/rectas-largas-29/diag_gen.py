# Diagnóstico de los rechazos por (Gen) en teorema_i.py.
import random, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import teorema_i as TI
from geo import *

reporte = []


def gen_detalle(ap, V):
    out = []
    for x in V:
        P = soporte(ap, x)
        if len(P) != 2 or x in ap:
            continue
        ejes = {}
        for p in P:
            for j in range(3):
                if TI.en_rayo(ap[p], j, x)[0]:
                    ejes[p] = j
        b = ({0, 1, 2} - set(ejes.values())).pop()
        for z in set(ap) | V:
            if TI.en_rayo(x, b, z)[0]:
                out.append((sorted(P), ejes, b, sorted(soporte(ap, z)), z in ap))
    return out


orig = TI.gen_ok
def gen_ok2(ap, V):
    r = orig(ap, V)
    if not r:
        reporte.append((len(ap) - 1, gen_detalle(ap, V)))
    return r
TI.gen_ok = gen_ok2

random.seed(5)
casos = [[('libre',), ('libre',), ('libre',), ('cruce', 1, 2), ('cruce', 0, 3), ('cruce', 1, 4), ('libre',), ('cruce', 2, 5), ('cruce', 0, 2)],
         [('libre',), ('libre',), ('libre',), ('cruce', 1, 2), ('cruce', 0, 2), ('cruce', 0, 3), ('cruce', 4, 5), ('cruce', 1, 5), ('libre',)]]
from collections import Counter
for pasos in casos:
    for rep in range(3):
        reporte.clear()
        ap, fg = TI.construir(len(pasos), pasos)
        cnt = Counter((st, str(d[:1])) for st, d in reporte)
        print('construida' if ap else 'abortada', 'rechazos', fg)
        for (st, d), k in list(cnt.items())[:4]:
            print('   paso', st, pasos[st], 'x,lineas,ejes,beta,z-lineas,z-apice:', d, 'veces', k)
