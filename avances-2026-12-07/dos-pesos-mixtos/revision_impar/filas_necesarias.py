"""¿Qué filas de la tabla hacen falta en vectores verdaderos del modelo?

Recorre el conjunto relajado. Para cada vector calcula el conjunto S de filas que
sirven. Si S = {i}, la fila i es la única que sirve en ese vector. Consulta
barrido.factible en hasta TOPE de esos vectores por fila, hasta hallar uno del modelo.

Uso: python3 filas_necesarias.py nmin nmax mmax tope
"""
import sys
import os
from collections import Counter, defaultdict

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'busquedas_cuadrados'))
from lib_impar import relajados, candidatos, HIP


def main():
    nmin, nmax, mmax, tope = map(int, sys.argv[1:5])
    from barrido import factible
    solo = Counter()
    probados = Counter()
    hallado = {}
    for n in range(nmin, nmax + 1, 2):
        for m in range(5, mmax + 1, 2):
            for vec in relajados(n, m):
                S = [f for f, t, F, Z in candidatos(vec) if HIP[t](vec, F, Z)]
                if len(S) != 1:
                    continue
                i = S[0]
                solo[i] += 1
                if i in hallado or probados[i] >= tope:
                    continue
                probados[i] += 1
                if factible(*vec):
                    hallado[i] = vec
                    print('fila %d: única que sirve en %s, que está en el modelo' % (i, vec), flush=True)
    print('vectores relajados donde una sola fila sirve, por fila:', dict(sorted(solo.items())))
    print('consultas a factible por fila:', dict(sorted(probados.items())))
    for i in range(1, 11):
        print('fila %2d: %s' % (i, ('hace falta en el modelo: %s' % (hallado[i],)) if i in hallado
                                else 'no se halló un vector del modelo donde sea la única'))


if __name__ == '__main__':
    main()
