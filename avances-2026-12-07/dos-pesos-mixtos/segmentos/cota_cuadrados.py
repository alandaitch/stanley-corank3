"""Control de la Proposición E con z3: patrones válidos en dos pesos, sin unidades de G_T.

Para cada (n, m, C) busca una cuadrícula con C rebajas w, C rebajas a y C rebajas w + a,
válida para w/a = 3/2 y 7/2. La cota es floor(n/2) floor(m/2) + (n impar).
Uso: python3 cota_cuadrados.py 6000
"""
import os
import signal
import sys

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(AQUI), 'busquedas_cuadrados'))
from unif import buscar_unif  # noqa

if __name__ == '__main__':
    signal.alarm(int(sys.argv[1]))
    casos = [(5, 8, 10), (7, 8, 14), (5, 6, 7), (5, 8, 9), (7, 8, 13), (4, 8, 8), (4, 8, 9), (6, 8, 13)]
    for (n, m, C) in casos:
        cota = (n // 2) * (m // 2) + (n % 2)
        for uq in (None, n - 3):
            P = buscar_unif(n, m, {'W': C, 'A': C, 'WA': C}, filas2a=(), unidadQ=uq, tope=600)
            est = 'sat' if (P is not None and P != 'tope') else P
            print((n, m, C), 'cota', cota, 'unidadQ', uq, '->', est, flush=True)
