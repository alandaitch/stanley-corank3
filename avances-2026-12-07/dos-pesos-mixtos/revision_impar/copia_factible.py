"""Compara la copia de las restricciones (hechos_modelo.restricciones) con barrido.factible.

Toma una muestra al azar del conjunto relajado en cada par (n, m) del modo simbolico
con n > 7 o m > 11. Cuenta las diferencias.

Uso: python3 copia_factible.py tam_muestra [n m]
  con n y m, toma la muestra solo en ese par.
"""
import sys
import os
import random
from z3 import Solver, sat

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'busquedas_cuadrados'))
from lib_impar import relajados
from hechos_modelo import restricciones


def pares():
    for n, mmax in ((5, 19), (7, 19), (9, 19), (11, 13), (13, 13)):
        for m in range(5, mmax + 1, 2):
            if n <= 7 and m <= 11:
                continue
            yield n, m


def main():
    k = int(sys.argv[1])
    lista = [tuple(map(int, sys.argv[2:4]))] if len(sys.argv) >= 4 else list(pares())
    from barrido import factible
    rng = random.Random(1209)
    tot = dif = en_modelo = 0
    for n, m in lista:
        todos = list(relajados(n, m))
        muestra = rng.sample(todos, min(k, len(todos)))
        d = e = 0
        for vec in muestra:
            _, _, H, C, V, V3 = vec
            s = Solver()
            restricciones(s, n, m, H, C, V, V3)
            mio = s.check() == sat
            suyo = factible(*vec)
            e += suyo
            if mio != suyo:
                d += 1
                print('DIF copia/factible', vec, mio, suyo, flush=True)
        tot += len(muestra)
        dif += d
        en_modelo += e
        print('n=%d m=%d muestra %d en el modelo %d diferencias %d' % (n, m, len(muestra), e, d), flush=True)
    print('total: vectores', tot, 'en el modelo', en_modelo, 'diferencias', dif)


if __name__ == '__main__':
    main()
