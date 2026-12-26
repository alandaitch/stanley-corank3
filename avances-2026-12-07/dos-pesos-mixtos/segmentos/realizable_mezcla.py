"""Busca con z3 una configuración con un vector dado (INDUCCION.md, Lema 5).

No es parte de ninguna prueba. Es un control del Lema 5, hecho por otra vía.

Uso:
  python3 realizable_mezcla.py n,m,H3,C,H,V GRADOS [tope_ms]

GRADOS fija los grados en T de las rectas (2,2), de mayor a menor, separados por '-'.
Por ejemplo, 5-5-5-5-5-5-2-2-0 es el caso A del Lema 5.

Codificación. Q = {0, ..., n - 1} y T = {n, ..., n + m - 1}. Hay una variable por recta
candidata de cada tipo (3,1), (2,2), (2,1) y (1,2). Las cantidades son H3, C, H y V.
Cada par de puntos está en a lo sumo una recta elegida. Eso equivale a que dos rectas
compartan a lo sumo un punto. Las rectas (1,1) y las rectas libres no cambian nada.

Simetría. Los puntos de T van con grado decreciente. Si el primero tiene grado n/2,
sus rectas (2,2) usan los pares {0,1}, {2,3}, ... de Q, y sus compañeros en T crecen.
Las dos elecciones no pierden configuraciones: basta renombrar Q y T.
"""
import itertools as it
import sys
import time

import z3


def busca(v, grados, tope):
    n, m, H3, C, H, V = v
    Q = list(range(n))
    T = list(range(n, n + m))
    cand = {'31': [], '22': [], '21': [], '12': []}
    for qs in it.combinations(Q, 3):
        cand['31'] += [qs + (t,) for t in T]
    for qs in it.combinations(Q, 2):
        cand['22'] += [qs + ts for ts in it.combinations(T, 2)]
        cand['21'] += [qs + (t,) for t in T]
    for q in Q:
        cand['12'] += [(q,) + ts for ts in it.combinations(T, 2)]
    pide = {'31': H3, '22': C, '21': H, '12': V}
    s = z3.Solver()
    s.set('timeout', tope)
    var = {(k, b): z3.Bool(f'r{k}_' + '_'.join(map(str, b)))
           for k, L in cand.items() if pide[k] for b in L}
    for k in cand:
        if pide[k]:
            s.add(z3.PbEq([(var[(k, b)], 1) for b in cand[k]], pide[k]))
    par = {}
    for (k, b), x in var.items():
        for p in it.combinations(b, 2):
            par.setdefault(p, []).append(x)
    for L in par.values():
        if len(L) > 1:
            s.add(z3.AtMost(*L, 1))
    # grados en T de las rectas (2,2)
    for i, t in enumerate(T):
        s.add(z3.PbEq([(x, 1) for (k, b), x in var.items() if k == '22' and t in b], grados[i]))
    # simetría de Q
    if 2 * grados[0] == n:
        t0 = T[0]
        pares = [(2 * k, 2 * k + 1) for k in range(n // 2)]
        comp = []
        for (k, b), x in var.items():
            if k == '22' and b[2] == t0 and b[:2] not in pares:
                s.add(z3.Not(x))
        for qq in pares:
            L = [(b[3], x) for (k, b), x in var.items() if k == '22' and b[2] == t0 and b[:2] == qq]
            s.add(z3.PbEq([(x, 1) for _, x in L], 1))
            comp.append(z3.Sum([z3.If(x, t, 0) for t, x in L]))
        for i in range(len(comp) - 1):
            s.add(comp[i] < comp[i + 1])
    r = s.check()
    rectas = None
    if r == z3.sat:
        mo = s.model()
        rectas = sorted((k, b) for (k, b), x in var.items() if z3.is_true(mo.eval(x)))
    return str(r), rectas


if __name__ == '__main__':
    v = tuple(int(x) for x in sys.argv[1].split(','))
    grados = [int(x) for x in sys.argv[2].split('-')]
    tope = int(sys.argv[3]) if len(sys.argv) > 3 else 86400000
    assert len(grados) == v[1] and sum(grados) == 2 * v[3]
    assert all(grados[i] >= grados[i + 1] for i in range(len(grados) - 1))
    t0 = time.time()
    r, rectas = busca(v, grados, tope)
    print(f'realizable {v} grados {sys.argv[2]}: {r} ({time.time() - t0:.0f} s)', flush=True)
    for k, b in rectas or []:
        print('  ', k, b, flush=True)
