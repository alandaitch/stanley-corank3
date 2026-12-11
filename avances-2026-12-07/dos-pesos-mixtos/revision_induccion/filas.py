"""Bloques de filas de INDUCCION, §5: una fila nula arriba y una franja de a sobre 0.

Recorre todas las cuadrículas relajadas chicas. Agrega arriba una fila nula, o dos filas:
una de a sobre una de 0. Controla la cuadrícula nueva con mi verificador.

Uso: python3 filas.py n,m [n,m ...]
"""
import sys

import nucleo as nu
from lema2 import todas


def main(pares):
    for n, m in pares:
        casos = 0
        for cs in todas(n, m):
            filas = [[cs[j][i] for j in range(n)] for i in range(m)]
            nu.verifica(n, m + 1, [[nu.CERO] * n] + filas)
            nu.verifica(n, m + 2, [[nu.A_] * n, [nu.CERO] * n] + filas)
            casos += 1
        print(f'n={n} m={m}: {casos} cuadrículas; con una fila nula arriba siguen relajadas '
              f'(m + 1 filas); con una franja de a sobre 0 también (m + 2 filas, V sube en n)',
              flush=True)


if __name__ == '__main__':
    main([tuple(int(x) for x in a.split(',')) for a in sys.argv[1:]])
