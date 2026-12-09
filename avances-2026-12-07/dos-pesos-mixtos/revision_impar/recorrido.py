"""Recorrido propio del conjunto relajado de TEOREMA_IMPAR, §5.

Conjunto: m impar >= 5, C >= 1, V3 >= 1, delta > p, (N1), (N2), (N3) y V3 <= nM.
Para cada vector busca el primer candidato de la tabla (§2) que cumple su hipótesis.
Sin candidato, consulta barrido.factible.

Uso: python3 recorrido.py nmin nmax mmax
"""
import sys
import os
from collections import Counter

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'busquedas_cuadrados'))
from lib_impar import relajados, primer_candidato, parte

COLS = ['A por R', "A por R'", 'A por R-es', 'A por R-ew',
        'B por R', "B por R'", 'B por R-es', 'B por R-ew']


def main():
    nmin, nmax, mmax = map(int, sys.argv[1:4])
    from barrido import factible
    total = Counter()
    filas_tot = Counter()
    sin = []
    for n in range(nmin, nmax + 1, 2):
        for m in range(5, mmax + 1, 2):
            cnt = Counter()
            for vec in relajados(n, m):
                cnt['vectores'] += 1
                pc = primer_candidato(vec)
                if pc is None:
                    if factible(*vec):
                        cnt['FALLA en el modelo'] += 1
                        print('FALLA', vec, flush=True)
                    else:
                        cnt['fuera del modelo'] += 1
                        sin.append(vec)
                    continue
                fila, tipo = pc[0], pc[1]
                cnt['%s por %s' % (parte(vec), tipo)] += 1
                filas_tot[fila] += 1
            print(n, m, dict(cnt), flush=True)
            total.update(cnt)
    print('TOTAL', dict(total))
    print('columnas:', ' | '.join('%s %d' % (c, total[c]) for c in COLS + ['fuera del modelo', 'FALLA en el modelo']))
    print('primer candidato por fila:', dict(sorted(filas_tot.items())))
    print('ejemplos sin candidato (fuera del modelo):', sin[:10])


if __name__ == '__main__':
    main()
