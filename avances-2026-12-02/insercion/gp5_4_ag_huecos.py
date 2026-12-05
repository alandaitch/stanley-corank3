"""gp5_4_ag_huecos: instancias que no cubren las construcciones QF.

Trabajo de una IA. Ningún humano revisó este código.
Para cada instancia no cubierta por 'primero', 'ultimo', 'tercero'
(en ningún rotulado), informa: si algún rotulado cumple QF, la posición
relativa de a(e), y el orden de borrado de una pila hallada por búsqueda.
Uso: python3 gp5_4_ag_huecos.py SEMILLA CANTIDAD MAXPESO
"""
import sys
import random
from itertools import permutations
from collections import Counter
from gp5_4_ag_lib import Geo, QUAD, check_1axis
from gp5_4_ag_constr import build, qf_conditions
from gp5_4_ag_test_constr import gen
from gp5_4_ag_buscar import search

MODES = ("primero", "primero_espejo", "ultimo", "tercero")


def covered(g, a):
    for lab in permutations(QUAD):
        for m in MODES:
            if check_1axis(g, a, build(g, lab, m))[0]:
                return (lab, m)
    return None


if __name__ == "__main__":
    seed, cnt, mx = map(int, sys.argv[1:4])
    rng = random.Random(seed)
    c = Counter()
    for _ in range(cnt):
        g, a = gen(rng, mx)
        if covered(g, a):
            c["cubierta"] += 1
            continue
        qf = [lab for lab in permutations(QUAD) if qf_conditions(a, lab)]
        r = search(g, a) if len(g.L) <= 6 else None
        rs = sorted(a[x] for x in QUAD)
        epos = sum(1 for x in rs if x < a["e"])
        key = ("QF posible" if qf else "QF imposible", "e sobre %d r" % epos, "pila" if r else ("sin buscar" if len(g.L) > 6 else "SIN PILA"))
        c[key] += 1
        if len(c) < 40:
            print(key, sorted(g.present), {k: a[k] for k in sorted(a)}, r[0][0] if r else None)
    for k, v in sorted(c.items(), key=str):
        print(k, v)
