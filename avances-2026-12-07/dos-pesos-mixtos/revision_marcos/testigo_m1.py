"""Un marco desde una cuadrícula de una fila hacia (7, 3, 1, 1, 5, 2).

Uso: python3 -B testigo_m1.py
Busca: bloque genérico de ancho k y alto 3, dos filas agregadas (a sobre 0) y una fila v'.
Controla la cuadrícula de v' sola y la cuadrícula final con mezcla.verifica_grilla.
"""
from itertools import product

from comun import controla, mz
import residuo as rs

V = (7, 3, 1, 1, 5, 2)
OBJ = rs.a_conteo(V)
GEN = 1000


def bloques(m, k):
    gen = rs.columnas(GEN, m, 0)

    def rec(cols):
        if len(cols) == k:
            c = cols[-1]
            if all(t in (0, 1, 2) for t in c) and rs.col_pura(GEN, m, 0, c, None):
                yield cols
            return
        for c in gen:
            if not cols or rs.sigue(GEN, m, 1, cols[-1], c):
                yield from rec(cols + [c])
    yield from rec([])


def main():
    n, m = V[0], V[1]
    for k in range(1, 5):
        n1 = n - k
        if n1 < 3:
            continue
        filas1 = [f for f in product((0, 2, 4), repeat=n1)]
        for blo in bloques(m, k):
            for f in filas1:
                for na in range(0, n1 + 1):
                    arriba = [1] * na + [0] * (n1 - na)
                    g = [[blo[j][0] for j in range(k)] + arriba,
                         [blo[j][1] for j in range(k)] + [0] * n1,
                         [blo[j][2] for j in range(k)] + list(f)]
                    cnt = tuple(sum(r.count(t) for r in g) for t in (4, 3, 1, 2))
                    if cnt != OBJ:
                        continue
                    try:
                        vp = (n1, 1, f.count(4), 0, f.count(2) - f.count(4), 0)
                        controla(vp, [list(f)])
                    except AssertionError:
                        continue
                    controla(V, g)
                    print(f"k = {k}, h = 2, v' = {vp}: cuadrícula de v' controlada")
                    print(f'cuadrícula de {V} controlada:')
                    for r in g:
                        print('    ' + ' '.join(f'{mz.NOM[t]:>3}' for t in r))
                    return
    print('sin testigo')


if __name__ == '__main__':
    main()
