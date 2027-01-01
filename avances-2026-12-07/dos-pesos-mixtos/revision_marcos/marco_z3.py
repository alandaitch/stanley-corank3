"""Control de la Proposición B8 (ii) con z3, sin pasar por v'.

Uso: python3 -B marco_z3.py M [M ...]
Para cada v de D_m y cada (h, k) con 1 <= h <= m - 1 y 0 <= k <= 2h:
busca una cuadrícula relajada de v con dos condiciones necesarias de un marco:
  - las filas 0 a h - 1 llevan solo 0 y a en las columnas >= k;
  - con k >= 1, la columna k - 1 lleva solo 0, a y w, con w solo en la fila de abajo.
La prueba dice que no hay ninguna: z3 debe responder unsat.
Control del programa: con h = 0 y k = 0 debe responder sat.
"""
import sys

import z3

from comun import familia_D
import cuadricula_pb as cpb


def busca(v, h, k):
    n, m, H3, C, H, V = v
    s = cpb.solver(600)
    UQ = [z3.Bool(f'uq{j}', s.ctx) for j in range(n)]
    dom, x = cpb.grilla(s, 'a', n, m, set(), UQ)
    cpb.conteos(s, [(dom, x)], H3, C, H, V)
    for i in range(h):
        for j in range(k, n):
            for t in dom[j, i]:
                if t not in (0, 1):
                    s.add(z3.Not(x[j, i, t]))
    if k >= 1:
        for i in range(m):
            for t in dom[k - 1, i]:
                if t in (3, 4) or (t == 2 and i < m - 1):
                    s.add(z3.Not(x[k - 1, i, t]))
    return str(s.check())


def main(ms):
    for m in ms:
        for v in familia_D(m):
            assert busca(v, 0, 0) == 'sat'
            res = {}
            for h in range(1, m):
                for k in range(0, min(2 * h, v[0] - 3) + 1):
                    res[h, k] = busca(v, h, k)
            malos = {hk: r for hk, r in res.items() if r != 'unsat'}
            print(f'{v}: {len(res)} pares (h, k); unsat en {len(res) - len(malos)}; '
                  f'otros: {malos}', flush=True)


if __name__ == '__main__':
    main([int(a) for a in sys.argv[1:]])
