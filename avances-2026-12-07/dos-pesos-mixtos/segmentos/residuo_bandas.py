"""Residuo total con R-sat con bandas (TEOREMA_R_SAT_BANDAS.md, §4).

Uso: python3 residuo_bandas.py N MMIN MMAX [CMIN CMAX]
Recorre todo vector con C >= 1, V3 >= 1 y holgura >= 0, en todo m entre MMIN y MMAX.
CMIN y CMAX acotan C, para repartir un rango entre procesos.
Prueba en orden: R, modelo por punto, R′, R-es, R-ew, R-sat y R-sat con k bandas.
Con k bandas construye la cuadrícula de DS″ y la verifica (rsat_bandas.py).
Imprime cada vector que ninguna hipótesis cubre.
"""
import sys
import time
import collections
import reduccion_r as R  # importa ds_alineada, que fija las rutas
import r_prima as RP
import reduccion_es as E
import saturados as S
import rsat_bandas as RB


def clase(v):
    n, m, H, C, V, V3 = v
    if any(R.hipotesis(*v, F) for F in R.admitidas(m, V, V3)):
        return 'R'
    if not R.factible(*v):
        return 'fuera del modelo'
    if RP.candidatas(*v):
        return 'R′'
    if E.admitidas(*v, 'es') or E.admitidas(*v, 'ew'):
        return 'R-es o R-ew'
    if S.hipotesis(*v):
        return 'R-sat'
    if m >= 7:
        r = RB.menor_k(*v, kmin=1)
        if r is not None:
            return 'R-sat con %d banda%s' % (r[0], '' if r[0] == 1 else 's')
    return 'sin hipótesis'


def main(n, m0, m1, c0=1, c1=None):
    p = n // 2
    for m in range(m0, m1 + 1):
        mu = m // 2
        t0 = time.time()
        est = collections.Counter()
        for C in range(max(1, c0), min(n * m // 4, c1 or n * m) + 1):
            for H in range(0, (n * m - 4 * C) // 2 + 1):
                for V in range(0, (n * m - 4 * C - 2 * H) // 2 + 1):
                    for V3 in range(1, (n * m - 4 * C - 2 * H - 2 * V) // 3 + 1):
                        v = (n, m, H, C, V, V3)
                        est['vectores'] += 1
                        c = clase(v)
                        est[c] += 1
                        if c.startswith('R-sat con') or c == 'sin hipótesis':
                            Dh = n * m - 4 * C - 2 * H - 2 * V - 3 * V3
                            print('   ', c, v, 'holgura', Dh, 'delta', p * mu + 1 - C, flush=True)
        print('n', n, 'm', m, 'C', c0, c1, dict(sorted(est.items())), 'segundos', int(time.time() - t0), flush=True)


if __name__ == '__main__':
    a = [int(x) for x in sys.argv[1:]]
    main(*a)
