"""Tarea 3: Proposición R-sat0 contra z3 (ds_prima.resolver2) en todo vector con C = p mu + 1.

Uso: python3 tarea3_rsat0.py NS MMIN MMAX TOPE
Recorre n en NS (impares >= 5), m impar entre MMIN y MMAX, H >= 0, V >= 0, V3 >= 1 y holgura >= 0.
Para cada vector compara tres cosas:
- el criterio de R-sat0: H <= p y max(0, X) <= min(V3, H + 1, p - H);
- z3 sobre DS′ (caja negra, tope en segundos);
- el solver exacto propio por programación dinámica (ds_exacto.py).
Toda solución hallada se arma con armar_ds y pasa el verificador propio y ds_alineada.verificar.
"""
import sys
import time
from collections import Counter
import nucleo as N
import ds_exacto as D
from ds_prima import resolver2


def vectores_delta0(n, m):
    p, mu = n // 2, m // 2
    C = p * mu + 1
    base = n * m - 4 * C
    for H in range(0, base // 2 + 1):
        for V in range(0, (base - 2 * H) // 2 + 1):
            for V3 in range(1, (base - 2 * H - 2 * V) // 3 + 1):
                yield H, C, V, V3


def controlar(sol, H, C, V, V3):
    P = N.armar_ds(sol)
    err, _ = N.control_completo(P, sol, H, C, V, V3)
    return err


def main(ns, m0, m1, tope):
    t0 = time.time()
    tot = Counter()
    for n in ns:
        for m in range(m0, m1 + 1):
            if m % 2 == 0:
                continue
            est = Counter()
            for H, C, V, V3 in vectores_delta0(n, m):
                v = (n, m, H, C, V, V3)
                est['vectores'] += 1
                crit = N.criterio_rsat0(n, m, H, V, V3)
                r = resolver2(*v, tope=tope)
                if r == 'tope':
                    z3r = 'tope'
                elif r is None:
                    z3r = False
                else:
                    z3r = True
                    err = controlar(r, H, C, V, V3)
                    if err:
                        est['FALLA verificación z3'] += 1
                        print('FALLA verificación z3', v, err[:3], flush=True)
                    if r['es'] != 1:
                        est['z3 sin la cadena'] += 1
                dp = D.resolver_saturado(*v)
                if dp is not None:
                    err = controlar(dp, H, C, V, V3)
                    if err:
                        est['FALLA verificación DP'] += 1
                        print('FALLA verificación DP', v, err[:3], flush=True)
                dpr = dp is not None
                est['criterio %s, z3 %s' % ('sí' if crit else 'no', {True: 'sí', False: 'no', 'tope': 'tope'}[z3r])] += 1
                if z3r != 'tope' and crit != z3r:
                    est['DISCREPANCIA'] += 1
                    print('DISCREPANCIA', v, 'criterio', crit, 'z3', z3r, 'DP', dpr, flush=True)
                if z3r != 'tope' and dpr != z3r:
                    est['DP distinto de z3'] += 1
                    print('DP distinto de z3', v, 'z3', z3r, 'DP', dpr, flush=True)
                if crit:
                    # el criterio debe venir de una tupla de R-sat con delta = 0
                    if not N.tuplas_rsat(*v):
                        est['criterio sin tupla R-sat'] += 1
                        print('criterio sin tupla R-sat', v, flush=True)
            print('n', n, 'm', m, dict(sorted(est.items())), flush=True)
            tot.update(est)
    print('TOTAL', dict(sorted(tot.items())), flush=True)
    print('tiempo %.1f s' % (time.time() - t0), flush=True)


if __name__ == '__main__':
    main([int(x) for x in sys.argv[1].split(',')], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]))
