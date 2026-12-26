"""Dos configuraciones de m = 11 sin cuadrícula relajada (INDUCCION.md, §4).

Sus vectores son v_A = (12, 11, 12, 24, 0, 0) y v_B = (12, 11, 10, 25, 0, 1).
Q = {0, ..., 11} y T = {0, ..., 10}. Cada lista da las rectas mixtas: la parte en Q y
la parte en T. Los demás pares de puntos van en rectas de dos puntos. Una búsqueda con
z3 halló las listas. Este programa las controla sin z3:

- cada par de puntos está en una sola recta: es un espacio lineal de rango tres;
- las rectas con puntos de Q y de T y al menos tres puntos son (3,1), (2,2) o (1,2);
- el vector es el pedido, y las rectas de Q tienen a lo sumo tres puntos: Q es pavimento.

Con el argumento z3, corre además cuadricula_pb.relajado_q y cuadricula_pb.partido.

Uso: python3 realizables_m11.py [z3]
"""
import itertools as it
import sys
from collections import Counter

V_A = (12, 11, 12, 24, 0, 0)
V_B = (12, 11, 10, 25, 0, 1)

MIXTAS_A = [
    ((0, 2, 5), (5,)), ((0, 3, 7), (2,)), ((0, 6, 9), (1,)), ((1, 3, 6), (0,)), ((1, 4, 8), (5,)),
    ((1, 7, 11), (3,)), ((2, 4, 10), (3,)), ((2, 6, 8), (4,)), ((3, 5, 11), (4,)),
    ((4, 9, 11), (2,)), ((5, 9, 10), (0,)), ((7, 8, 10), (1,)), ((0, 4), (0, 7)),
    ((0, 8), (3, 10)), ((0, 10), (4, 9)), ((0, 11), (6, 8)), ((1, 2), (2, 9)), ((1, 5), (1, 8)),
    ((1, 9), (4, 6)), ((1, 10), (7, 10)), ((2, 7), (0, 6)), ((2, 9), (8, 10)), ((2, 11), (1, 7)),
    ((3, 4), (1, 10)), ((3, 8), (7, 8)), ((3, 9), (3, 9)), ((3, 10), (5, 6)), ((4, 6), (6, 9)),
    ((4, 7), (4, 8)), ((5, 6), (3, 7)), ((5, 7), (9, 10)), ((5, 8), (2, 6)), ((6, 10), (2, 8)),
    ((6, 11), (5, 10)), ((7, 9), (5, 7)), ((8, 11), (0, 9)),
]

MIXTAS_B = [
    ((0, 4, 11), (4,)), ((0, 5, 6), (2,)), ((0, 7, 9), (3,)), ((1, 8, 10), (2,)),
    ((2, 9, 11), (2,)), ((3, 4, 7), (2,)), ((4, 5, 10), (3,)), ((5, 7, 8), (4,)),
    ((6, 8, 9), (0,)), ((6, 10, 11), (1,)), ((0, 1), (7, 8)), ((0, 3), (5, 10)), ((0, 10), (6, 9)),
    ((1, 4), (0, 6)), ((1, 6), (3, 10)), ((1, 7), (5, 9)), ((1, 9), (1, 4)), ((2, 5), (0, 10)),
    ((2, 6), (6, 8)), ((2, 7), (1, 7)), ((2, 8), (3, 9)), ((2, 10), (4, 5)), ((3, 5), (1, 8)),
    ((3, 6), (4, 9)), ((3, 8), (6, 7)), ((3, 11), (0, 3)), ((4, 6), (5, 7)), ((4, 8), (1, 10)),
    ((4, 9), (8, 9)), ((5, 9), (5, 6)), ((5, 11), (7, 9)), ((7, 10), (0, 8)), ((7, 11), (6, 10)),
    ((8, 11), (5, 8)), ((9, 10), (7, 10)), ((0,), (0, 1)),
]


def controla(v, mixtas):
    n, m = v[0], v[1]
    puntos = [('q', i) for i in range(n)] + [('t', i) for i in range(m)]
    rectas = [frozenset([('q', x) for x in A] + [('t', x) for x in B]) for A, B in mixtas]
    usados = Counter(p for L in rectas for p in it.combinations(sorted(L), 2))
    assert all(c == 1 for c in usados.values()), 'un par en dos rectas'
    rectas += [frozenset(p) for p in it.combinations(sorted(puntos), 2) if p not in usados]
    for p in it.combinations(sorted(puntos), 2):
        assert sum(1 for L in rectas if set(p) <= L) == 1
    for L1, L2 in it.combinations(rectas, 2):
        assert len(L1 & L2) <= 1
    tipo = lambda L: (sum(1 for p in L if p[0] == 'q'), sum(1 for p in L if p[0] == 't'))
    cnt = Counter(tipo(L) for L in rectas)
    mixtas3 = {k for k in cnt if k[0] >= 1 and k[1] >= 1 and sum(k) >= 3}
    assert mixtas3 <= {(3, 1), (2, 2), (2, 1), (1, 2)}
    w = (n, m, cnt[(3, 1)], cnt[(2, 2)], cnt[(2, 1)], cnt[(1, 2)])
    assert w == v, w
    assert max(tipo(L)[0] for L in rectas) == 3
    print(f'{v}: espacio lineal con {n + m} puntos y {len(rectas)} rectas; '
          f'tipos {dict(sorted(cnt.items()))}')
    print(f'  Q pavimento; carga {3 * v[2] + 4 * v[3] + 2 * v[4] + 2 * v[5]} = nm = {n * m}')


if __name__ == '__main__':
    for v, mixtas in ((V_A, MIXTAS_A), (V_B, MIXTAS_B)):
        controla(v, mixtas)
        if len(sys.argv) > 1 and sys.argv[1] == 'z3':
            import cuadricula_pb as cpb
            r, _ = cpb.relajado_q(*v)
            print(f'  cuadrícula relajada (cuadricula_pb.relajado_q): {r}')
            r, dat = cpb.partido(*v)
            cpb.controla_partido(v, dat)
            print(f'  eje partido con σ = 0: {r}; m1 = {dat[0]}, q1 = {dat[1]}, q2 = {dat[2]}; controlado')
