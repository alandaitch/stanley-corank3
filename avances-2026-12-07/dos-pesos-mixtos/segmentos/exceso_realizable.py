"""Exceso realizable: (n, m, H, C, V, V3) = (9, 11, 0, 22, 0, 1).

Sin argumentos verifica el espacio guardado: 22 cuadrados {q, q', t, t'} y la recta
(1,3) {q0, t0, t1, t2}; ningún par de puntos está en dos rectas.
Con 'buscar SEGUNDOS' repite la búsqueda z3 que lo encontró.
"""
import sys
from collections import Counter
from itertools import combinations

CUADRADOS = [
    ((0, 1), (6, 8)),
    ((0, 4), (4, 9)),
    ((0, 6), (5, 10)),
    ((0, 8), (3, 7)),
    ((1, 2), (1, 7)),
    ((1, 4), (0, 10)),
    ((1, 7), (3, 4)),
    ((1, 8), (2, 5)),
    ((2, 3), (2, 6)),
    ((2, 5), (3, 10)),
    ((2, 7), (5, 9)),
    ((2, 8), (0, 4)),
    ((3, 4), (7, 8)),
    ((3, 5), (0, 5)),
    ((3, 6), (1, 4)),
    ((3, 8), (9, 10)),
    ((4, 6), (2, 3)),
    ((4, 7), (1, 6)),
    ((5, 6), (6, 9)),
    ((5, 7), (2, 7)),
    ((5, 8), (1, 8)),
    ((6, 7), (0, 8)),
]


def verificar():
    rectas = [{('q', a), ('q', b), ('t', c), ('t', d)} for (a, b), (c, d) in CUADRADOS]
    rectas.append({('q', 0), ('t', 0), ('t', 1), ('t', 2)})
    vistos = set()
    for R in rectas:
        for par in combinations(sorted(R), 2):
            assert par not in vistos, par
            vistos.add(par)
    tipos = Counter((sum(x[0] == 'q' for x in R), sum(x[0] == 't' for x in R)) for R in rectas)
    assert tipos == Counter({(2, 2): 22, (1, 3): 1}), tipos
    n, m, p = 9, 11, 9 // 2
    print('espacio válido:', len(rectas), 'rectas,', dict(tipos))
    print('cuadrados', 22, '> cota', p * (m // 2) + 1)


def buscar(segundos):
    import z3
    n, m, C = 9, 11, 22
    Q, T = range(n), range(m)
    tri = {0, 1, 2}
    qp = list(combinations(Q, 2))
    tp = [e for e in combinations(T, 2) if not (e[0] in tri and e[1] in tri)]
    y = {(a, b): z3.Bool(f'y{a}_{b}') for a in range(len(qp)) for b in range(len(tp))}
    s = z3.Solver()
    s.set('timeout', segundos * 1000)
    pb = lambda xs, k, op: s.add(op([(x, 1) for x in xs], k))
    for a in range(len(qp)):
        pb([y[a, b] for b in range(len(tp))], 1, z3.PbLe)
    for b in range(len(tp)):
        pb([y[a, b] for a in range(len(qp))], 1, z3.PbLe)
    for q in Q:
        for t in T:
            xs = [y[a, b] for a, P in enumerate(qp) if q in P for b, e in enumerate(tp) if t in e]
            pb(xs, 0 if (q == 0 and t in tri) else 1, z3.PbLe)
    for q in Q:
        pb([y[a, b] for a, P in enumerate(qp) if q in P for b in range(len(tp))], 4 if q == 0 else 5, z3.PbEq)
    for t in T:
        pb([y[a, b] for a in range(len(qp)) for b, e in enumerate(tp) if t in e], 4, z3.PbEq)
    pb(list(y.values()), C, z3.PbEq)
    r = s.check()
    print('resultado', r)
    if r == z3.sat:
        mo = s.model()
        for (a, b), x in y.items():
            if z3.is_true(mo.eval(x)):
                print('cuadrado', qp[a], tp[b])


if __name__ == '__main__':
    if len(sys.argv) > 2 and sys.argv[1] == 'buscar':
        buscar(int(sys.argv[2]))
    else:
        verificar()
