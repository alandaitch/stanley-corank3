"""Cuarta ronda, tarea 7: menor k sin el modelo por punto.

Uso: python3 ronda4_barrido.py N MMIN MMAX
Recorre m impar entre MMIN y MMAX y todo vector (n, m, H, C, V, V3) con V3 >= 1,
C >= p mu + 1 - p (delta <= p) y holgura >= 0. No usa el modelo por punto para elegir vectores.
Para cada vector busca el menor k en 0..p-1 con R-sat en (n, m, H, C - k, V + 2k, V3).
Arma y verifica toda tupla de ese k (ronda4_bandas.construir, con la caja negra de bandas).
Controla las cotas inferiores propias de k, que salen de (S1), (S4) y (S5):
  3k >= X - H - 1 - 7 delta  y  k >= X + H - 5 delta - p,  con X = 3V3 + 2V + 3 - 2 mu.
Para los vectores sin k, cuenta cuántos están en el modelo por punto (barrido.factible, caja negra).
"""
import sys
import time
from collections import Counter
import nucleo as N
import ronda4_bandas as B
from reduccion_r import factible   # es barrido.factible (busquedas_cuadrados)


def vectores(n, m):
    p, mu = n // 2, m // 2
    for C in range(max(1, p * mu + 1 - p), n * m // 4 + 1):
        base = n * m - 4 * C
        for H in range(0, base // 2 + 1):
            for V in range(0, (base - 2 * H) // 2 + 1):
                for V3 in range(1, (base - 2 * H - 2 * V) // 3 + 1):
                    yield H, C, V, V3


def ceil_div(a, b):
    return -((-a) // b)


def cota_inferior(n, m, H, C, V, V3):
    p, mu = n // 2, m // 2
    delta = p * mu + 1 - C
    X = 3 * V3 + 2 * V + 3 - 2 * mu
    return max(0, -delta, ceil_div(X - H - 1 - 7 * delta, 3), X + H - 5 * delta - p)


def main(n, m0, m1):
    t0 = time.time()
    p = n // 2
    total = Counter()
    for m in range(m0, m1 + 1):
        if m % 2 == 0:
            continue
        est = Counter()
        for H, C, V, V3 in vectores(n, m):
            v = (n, m, H, C, V, V3)
            est['vectores'] += 1
            kmin = None
            for k in range(0, p):
                tu = B.tuplas_k(*v, k)
                if tu:
                    kmin = k
                    break
            inf = cota_inferior(*v)
            if kmin is None:
                est['sin k'] += 1
                if factible(*v):
                    est['sin k, en el modelo'] += 1
                continue
            est['k=%d' % kmin] += 1
            if kmin < inf:
                est['VIOLA la cota inferior'] += 1
                print('   viola la cota inferior', v, 'k', kmin, 'cota', inf, flush=True)
            elif kmin == inf:
                est['k igual a la cota inferior'] += 1
            for tupla in tu:
                try:
                    r = B.construir(*v, kmin, tupla, caja=True)
                except N.Falla as e:
                    est['FALLA'] += 1
                    print('   FALLA armado', v, kmin, tupla, e, flush=True)
                    continue
                est['cuadrículas'] += 1
                if not r['ok']:
                    est['FALLA'] += 1
                    print('   FALLA', v, kmin, tupla, B.resumen_falla(r), flush=True)
                if r['caja'] is not True:
                    est['caja negra rechaza'] += 1
                    print('   caja negra', v, kmin, tupla, r['caja'], flush=True)
        total.update(est)
        cols = ['vectores'] + ['k=%d' % k for k in range(p)] + ['sin k', 'sin k, en el modelo', 'cuadrículas',
                                                              'FALLA', 'caja negra rechaza',
                                                              'VIOLA la cota inferior', 'k igual a la cota inferior']
        print('n %d m %d %s (%.0f s)' % (n, m, ' '.join('%s=%d' % (c, est[c]) for c in cols),
                                         time.time() - t0), flush=True)
    print('total n %d: %s (%.0f s)' % (n, dict(sorted(total.items())), time.time() - t0), flush=True)


if __name__ == '__main__':
    main(int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]))
