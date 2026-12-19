"""Las cuadrículas de R y R′ están en modo plano y no usan la unidad.

Arma con el código del autor una cuadrícula por cada candidato de R o R′ que sirve.
Anota el modo de la solución (plano o con es/ew) y si el verificador propio ve la unidad.

Uso: python3 plano.py nmax mmax
"""
import sys
from collections import Counter

import cuadriculas as CU
import verificador_propio as VP
from lib_impar import relajados, candidatos, HIP


def main():
    nmax, mmax = map(int, sys.argv[1:3])
    c = Counter()
    for n in range(5, nmax + 1, 2):
        for m in range(5, mmax + 1, 2):
            for vec in relajados(n, m):
                for fila, tipo, F, Z in candidatos(vec):
                    if tipo not in ('R', "R'") or not HIP[tipo](vec, F, Z):
                        continue
                    P, _, sol = CU.construir(vec, tipo, F, Z)
                    ok, _, unidad = VP.verificar(P, *vec)
                    modo = 'es/ew' if (sol.get('es') or sol.get('ew')) else 'plano'
                    c[(tipo, modo, 'usa la unidad' if unidad else 'sin unidad', 'acepta' if ok else 'rechaza')] += 1
    for k, v in sorted(c.items()):
        print(k, v)


if __name__ == '__main__':
    main()
