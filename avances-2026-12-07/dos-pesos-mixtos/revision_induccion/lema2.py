"""Lema 2 de INDUCCION: anteponer una terna, un par o una columna nula.

Recorre todas las cuadrículas relajadas de tamaño chico (búsqueda propia, sin tope de
conteo). A cada una le antepone los tres bloques y controla la cuadrícula nueva con
mi verificador. Controla también el cambio del conteo. Cuenta los casos borde: 2w en la
columna n-3, w abajo en la columna n-2, celdas de altura cero y (R3') en la columna n-3.

Uso: python3 lema2.py n,m [n,m ...]
"""
import sys
from collections import Counter

import nucleo as nu

BLOQUES = {'terna': [nu.DW, nu.W_, nu.CERO], 'par': [nu.W_, nu.CERO], 'cero': [nu.CERO]}


def todas(n, m):
    """Todas las cuadrículas relajadas n x m, de derecha a izquierda."""
    cols = [nu.columnas(n, m, j) for j in range(n)]

    def rec(j, der, sufijo):
        for c in cols[j]:
            if nu.encaja(n, m, j, c, der):
                if j == 0:
                    yield [c] + sufijo
                else:
                    yield from rec(j - 1, c, [c] + sufijo)
    yield from rec(n - 1, None, [])


def conteo(filas):
    c = Counter(t for f in filas for t in f)
    return (c[nu.DW], c[nu.WA], c[nu.W_], c[nu.A_])


def main(pares):
    for n, m in pares:
        casos, borde = 0, Counter()
        for cs in todas(n, m):
            filas = [[cs[j][i] for j in range(n)] for i in range(m)]
            nu.verifica(n, m, filas)
            d2, dc, dw, da = conteo(filas)
            if filas[m - 1][n - 3] == nu.DW:
                borde['2w en n-3'] += 1
            if filas[m - 1][n - 2] == nu.W_:
                borde['w abajo en n-2'] += 1
            if filas[m - 1][n - 3] == nu.W_ and filas[m - 1][n - 2] != nu.CERO:
                borde["(R3') en n-3"] += 1
            if any(filas[i][j] != nu.CERO and nu.altura(n, m, j, i, filas[i][j]) == (0, 0)
                   for i in range(m) for j in range(n)):
                borde['altura cero con rebaja'] += 1
            for nombre, b in BLOQUES.items():
                k = len(b)
                nuevas = [list(b) + f for f in filas]
                nu.verifica(n + k, m, nuevas)
                e2, ec, ew, ea = conteo(nuevas)
                if nombre == 'terna':
                    assert (e2, ec, ew, ea) == (d2 + m, dc, dw + m, da)
                elif nombre == 'par':
                    assert (e2, ec, ew, ea) == (d2, dc, dw + m, da)
                else:
                    assert (e2, ec, ew, ea) == (d2, dc, dw, da)
            casos += 1
        print(f'n={n} m={m}: {casos} cuadrículas relajadas; las tres anteposiciones son relajadas '
              f'y cambian el conteo como dice el lema; casos borde {dict(sorted(borde.items()))}',
              flush=True)


if __name__ == '__main__':
    main([tuple(int(x) for x in a.split(',')) for a in sys.argv[1:]])
