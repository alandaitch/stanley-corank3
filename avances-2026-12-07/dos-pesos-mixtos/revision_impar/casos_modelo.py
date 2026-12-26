"""Un vector verdadero del modelo en cada uno de los quince casos.

Recorre el conjunto relajado con n impar de 5 a NMAX y m impar de 5 a MMAX.
Clasifica cada vector en su caso: r con la parte A, o r con (V, D) en la parte B.
Consulta barrido.factible hasta hallar un vector del modelo por caso.
Cuenta además los vectores relajados de cada caso.

Uso: python3 casos_modelo.py nmax mmax
"""
import sys
import os
from collections import Counter

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'busquedas_cuadrados'))
from lib_impar import relajados, holgura


def caso(vec):
    n, m, H, C, V, V3 = vec
    D = holgura(*vec)
    r = m % 3
    if V <= 1 and D <= 1:
        return (r, 'B', V, D)
    return (r, 'A')


def main():
    nmax, mmax = map(int, sys.argv[1:3])
    from barrido import factible
    cuenta = Counter()
    hallado = {}
    intentos = Counter()
    for n in range(5, nmax + 1, 2):
        for m in range(5, mmax + 1, 2):
            for vec in relajados(n, m):
                k = caso(vec)
                cuenta[k] += 1
                if k in hallado or intentos[k] >= 400:
                    continue
                intentos[k] += 1
                if factible(*vec):
                    hallado[k] = vec
    todos = [(r, 'A') for r in (0, 1, 2)] + [(r, 'B', v, d) for r in (0, 1, 2) for v in (0, 1) for d in (0, 1)]
    for k in todos:
        print('%-16s relajados %8d  ejemplo del modelo: %s' % (k, cuenta[k], hallado.get(k)))
    print('casos con ejemplo del modelo:', len(hallado), 'de 15')


if __name__ == '__main__':
    main()
