# Sin exigir (Gen): ¿el paso 9 (cruce L_1 ∩ L_8) crea una concurrencia de más para todo T?
import random, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import teorema_i as TI
from geo import *
from collections import Counter
pasos = [('libre',), ('libre',), ('libre',), ('cruce', 1, 2), ('cruce', 0, 3), ('cruce', 1, 4), ('libre',), ('cruce', 2, 5), ('cruce', 0, 2), ('cruce', 1, 8)]
trip = {frozenset([p, q, e]) for e, s in enumerate(pasos) if s[0] == 'cruce' for p, q in [s[1:]]}
TI.gen_ok = lambda ap, V: True
random.seed(3)
res = Counter()
for it in range(40):
    ap9, _ = TI.construir(9, pasos[:9])
    if ap9 is None: continue
    tri9 = {soporte(ap9, v) for v in vertices(ap9) if len(soporte(ap9, v)) >= 3}
    if tri9 != {t for t in trip if 9 not in t}: res['base mala'] += 1; continue
    buenos = malos = 0; extra = set()
    for k in range(15):
        ap, _ = TI.construir(10, pasos)  # no reutiliza ap9; se usa abajo otra forma
        break
    # paso 9 a mano sobre ap9 con 15 valores de T
    x = [z for z in vertices(ap9) if soporte(ap9, z) == frozenset([1, 8])][0]
    ejes = {j for j in range(3) for r in (1, 8) if TI.en_rayo(ap9[r], j, x)[0]}
    b = ({0, 1, 2} - ejes).pop(); eb = (-D[b][0], -D[b][1])
    V9 = vertices(ap9)
    u0 = min([TI.en_rayo(x, b, (2*x[0]-z[0], 2*x[1]-z[1]))[1] for z in V9 | set(ap9) if TI.en_rayo(x, b, (2*x[0]-z[0], 2*x[1]-z[1]))[0]] + [F(10**6)])
    for k in range(1, 16):
        T = u0 * F(k, 16) if u0 < 10**6 else F(k)
        ap = ap9 + [(x[0] + T*eb[0], x[1] + T*eb[1])]
        if not TI.pg(ap): continue
        tri = {soporte(ap, v) for v in vertices(ap) if len(soporte(ap, v)) >= 3}
        if tri == trip: buenos += 1
        else: malos += 1; extra |= {tuple(sorted(t)) for t in tri - trip}
    res[('todo T malo' if buenos == 0 else ('mixto' if malos else 'todo T bueno'), tuple(sorted(extra)))] += 1
for k, v in res.items(): print(k, v)
