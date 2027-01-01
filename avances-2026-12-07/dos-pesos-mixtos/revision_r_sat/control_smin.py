"""Control de la §6: en la familia saturada, la cota s >= mu - 2 no pierde soluciones de DS′.

Uso: python3 control_smin.py NS MMIN MMAX
Compara el solver exacto propio con smin = 0 y con smin = mu - 2 en todo vector saturado con
holgura >= 0 y V3 >= 1. Mide además el menor s de las soluciones halladas sin cota.
"""
import sys
from collections import Counter
import ds_exacto as D
from tarea2_construccion import saturados


def main(ns, m0, m1):
    tot = Counter()
    for n in ns:
        for m in range(m0, m1 + 1):
            if m % 2 == 0:
                continue
            mu = m // 2
            est = Counter()
            for H, C, V, V3, delta, Dh in saturados(n, m):
                a = D.resolver(n, m, H, C, V, V3, smin=0)
                b = D.resolver(n, m, H, C, V, V3, smin=max(0, mu - 2))
                est['vectores'] += 1
                if (a is None) != (b is None):
                    est['DISTINTOS'] += 1
                    print('DISTINTOS', (n, m, H, C, V, V3), flush=True)
                if a is not None:
                    est['con solución'] += 1
                    est['menor s = mu - %d' % (mu - min(a['s']))] += 1
            print('n', n, 'm', m, dict(sorted(est.items())), flush=True)
            tot.update(est)
    print('TOTAL', dict(sorted(tot.items())), flush=True)


if __name__ == '__main__':
    main([int(x) for x in sys.argv[1].split(',')], int(sys.argv[2]), int(sys.argv[3]))
