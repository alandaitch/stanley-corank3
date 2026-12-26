"""Tres configuraciones de m = 13 sin cuadrícula relajada ni eje partido (INDUCCION.md, §5).

Sus vectores son los tres huecos de la base con m = 13:
(12, 13, 9, 32, 0, 0), (14, 13, 10, 38, 0, 0) y (16, 13, 12, 43, 0, 0).
Q = {0, ..., n - 1} y T = {0, ..., 12}. Cada lista da las rectas mixtas: la parte en Q y
la parte en T. Los demás pares de puntos van en rectas de dos puntos. realiza_sat.py halló
las listas con CaDiCaL. Este programa las controla sin SAT ni z3, con
realizables_m11.controla:

- cada par de puntos está en una sola recta: es un espacio lineal de rango tres;
- las rectas con puntos de Q y de T y al menos tres puntos son (3,1), (2,2) o (1,2);
- el vector es el pedido, y las rectas de Q tienen a lo sumo tres puntos: Q es pavimento.

En las tres, T no tiene tres puntos alineados. Con el argumento z3, corre además
cuadricula_pb.relajado_q y cuadricula_pb.partido.

Uso: python3 realizables_m13.py [z3]
"""
import contextlib
import io
import sys

import realizables_m11

V_A13 = (12, 13, 9, 32, 0, 0)
V_B13 = (14, 13, 10, 38, 0, 0)
V_C13 = (16, 13, 12, 43, 0, 0)

MIXTAS_A13 = [
    ((0, 4, 10), (8,)), ((1, 7, 8), (9,)), ((2, 5, 9), (12,)), ((3, 7, 10), (11,)),
    ((4, 5, 7), (10,)), ((4, 6, 9), (11,)), ((5, 6, 8), (8,)), ((6, 10, 11), (9,)),
    ((8, 9, 11), (10,)), ((0, 5), (0, 9)), ((0, 6), (1, 10)), ((0, 7), (2, 12)),
    ((0, 8), (3, 4)), ((0, 9), (5, 6)), ((0, 11), (7, 11)), ((1, 4), (1, 7)), ((1, 5), (6, 11)),
    ((1, 6), (0, 12)), ((1, 9), (4, 8)), ((1, 10), (3, 10)), ((1, 11), (2, 5)),
    ((2, 3), (8, 10)), ((2, 4), (3, 9)), ((2, 6), (2, 7)), ((2, 7), (0, 1)), ((2, 8), (5, 11)),
    ((2, 10), (4, 6)), ((3, 4), (5, 12)), ((3, 5), (2, 4)), ((3, 6), (3, 6)), ((3, 8), (0, 7)),
    ((3, 9), (1, 9)), ((4, 8), (2, 6)), ((4, 11), (0, 4)), ((5, 10), (5, 7)), ((5, 11), (1, 3)),
    ((6, 7), (4, 5)), ((7, 9), (3, 7)), ((7, 11), (6, 8)), ((8, 10), (1, 12)),
    ((9, 10), (0, 2)),
]

MIXTAS_B13 = [
    ((0, 7, 9), (8,)), ((1, 8, 12), (11,)), ((2, 5, 13), (12,)), ((3, 10, 11), (8,)),
    ((4, 7, 13), (10,)), ((6, 8, 13), (9,)), ((6, 9, 11), (11,)), ((6, 10, 12), (10,)),
    ((7, 11, 12), (9,)), ((8, 9, 10), (12,)), ((0, 2), (9, 10)), ((0, 3), (1, 11)),
    ((0, 6), (0, 12)), ((0, 10), (2, 3)), ((0, 11), (4, 5)), ((0, 12), (6, 7)),
    ((1, 3), (3, 9)), ((1, 5), (4, 10)), ((1, 7), (0, 7)), ((1, 9), (5, 6)), ((1, 11), (1, 12)),
    ((1, 13), (2, 8)), ((2, 4), (5, 11)), ((2, 6), (2, 6)), ((2, 8), (0, 4)), ((2, 11), (3, 7)),
    ((2, 12), (1, 8)), ((3, 7), (2, 12)), ((3, 8), (5, 7)), ((3, 9), (0, 10)),
    ((3, 13), (4, 6)), ((4, 6), (4, 8)), ((4, 8), (1, 2)), ((4, 9), (7, 9)), ((4, 10), (0, 6)),
    ((4, 12), (3, 12)), ((5, 6), (1, 7)), ((5, 7), (6, 11)), ((5, 8), (3, 8)),
    ((5, 10), (5, 9)), ((5, 11), (0, 2)), ((6, 7), (3, 5)), ((7, 10), (1, 4)),
    ((8, 11), (6, 10)), ((9, 12), (2, 4)), ((9, 13), (1, 3)), ((10, 13), (7, 11)),
    ((12, 13), (0, 5)),
]

MIXTAS_C13 = [
    ((0, 12, 15), (7,)), ((1, 4, 8), (10,)), ((2, 9, 11), (9,)), ((3, 7, 15), (9,)),
    ((5, 7, 8), (11,)), ((6, 7, 9), (12,)), ((6, 10, 12), (10,)), ((6, 13, 15), (8,)),
    ((8, 13, 14), (12,)), ((9, 10, 14), (8,)), ((10, 11, 13), (7,)), ((11, 12, 14), (11,)),
    ((0, 1), (1, 8)), ((0, 5), (9, 10)), ((0, 6), (0, 2)), ((0, 9), (3, 11)),
    ((0, 10), (4, 12)), ((0, 11), (5, 6)), ((1, 6), (3, 4)), ((1, 7), (0, 5)), ((1, 9), (6, 7)),
    ((1, 12), (2, 9)), ((1, 15), (11, 12)), ((2, 5), (7, 12)), ((2, 6), (5, 11)),
    ((2, 7), (3, 10)), ((2, 8), (0, 8)), ((2, 14), (1, 4)), ((2, 15), (2, 6)), ((3, 5), (6, 8)),
    ((3, 8), (3, 7)), ((3, 9), (0, 4)), ((3, 10), (2, 11)), ((3, 11), (10, 12)),
    ((3, 12), (1, 5)), ((4, 6), (1, 7)), ((4, 10), (0, 6)), ((4, 11), (2, 3)),
    ((4, 12), (8, 12)), ((4, 13), (9, 11)), ((4, 15), (4, 5)), ((5, 11), (0, 1)),
    ((5, 13), (2, 4)), ((5, 14), (3, 5)), ((6, 14), (6, 9)), ((7, 11), (4, 8)),
    ((7, 13), (1, 6)), ((7, 14), (2, 7)), ((8, 9), (1, 2)), ((8, 10), (5, 9)),
    ((8, 12), (4, 6)), ((9, 13), (5, 10)), ((10, 15), (1, 3)), ((12, 13), (0, 3)),
    ((14, 15), (0, 10)),
]


def controla(v, mixtas):
    with contextlib.redirect_stdout(io.StringIO()):
        realizables_m11.controla(v, mixtas)
    # Las rectas de dos puntos tienen a lo sumo dos puntos de T. Basta mirar las mixtas.
    assert max(len(B) for A, B in mixtas) <= 2
    n, m = v[0], v[1]
    carga = 3 * v[2] + 4 * v[3] + 2 * v[4] + 2 * v[5]
    tipos = {}
    for A, B in mixtas:
        tipos[(len(A), len(B))] = tipos.get((len(A), len(B)), 0) + 1
    print(f'{v}: espacio lineal con {n + m} puntos; rectas mixtas {dict(sorted(tipos.items()))}')
    print(f'  Q pavimento; carga {carga}, nm = {n * m}; T sin tres puntos alineados')


if __name__ == '__main__':
    for v, mixtas in ((V_A13, MIXTAS_A13), (V_B13, MIXTAS_B13), (V_C13, MIXTAS_C13)):
        controla(v, mixtas)
        if len(sys.argv) > 1 and sys.argv[1] == 'z3':
            import cuadricula_pb as cpb
            r, _ = cpb.relajado_q(*v)
            print(f'  cuadrícula relajada (cuadricula_pb.relajado_q): {r}')
            r, _ = cpb.partido(*v)
            print(f'  eje partido con σ = 0 (cuadricula_pb.partido): {r}')
