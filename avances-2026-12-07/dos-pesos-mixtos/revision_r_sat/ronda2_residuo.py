"""Segunda ronda, control extra: residuo del modelo por punto con 3 <= delta <= p.

Uso: python3 ronda2_residuo.py N MMIN MMAX TOPE
m impar entre MMIN y MMAX, C = p mu + 1 - delta con 3 <= delta <= p, H >= 0, V >= 0, V3 >= 1, holgura >= 0.
El residuo reúne los vectores del modelo por punto sin R, R′, R-es ni R-ew (cajas negras, como tarea4_residuo.py).
Para cada vector del residuo:
- hipótesis R-sat con delta libre; si vale, arma y verifica toda tupla;
- solver exacto propio con smin = max(0, mu - delta);
- si no cumple R-sat: z3 (ds_prima.resolver2) con el tope dado.
"""
import sys
import time
from collections import Counter
import nucleo as N
import ds_exacto as D
import reduccion_r as R
import r_prima as RP
import reduccion_es as E
from barrido import factible
from ds_prima import resolver2


def vectores(n, m):
    p, mu = n // 2, m // 2
    for delta in range(3, p + 1):
        C = p * mu + 1 - delta
        base = n * m - 4 * C
        for H in range(0, base // 2 + 1):
            for V in range(0, (base - 2 * H) // 2 + 1):
                for V3 in range(1, (base - 2 * H - 2 * V) // 3 + 1):
                    yield H, C, V, V3, delta, base - 2 * H - 2 * V - 3 * V3


def controlar(sol, H, C, V, V3):
    P = N.armar_ds(sol)
    err, _ = N.control_completo(P, sol, H, C, V, V3)
    return err


def main(n, m0, m1, tope):
    t0 = time.time()
    for m in range(m0, m1 + 1):
        if m % 2 == 0:
            continue
        est = Counter()
        for H, C, V, V3, delta, hol in vectores(n, m):
            v = (n, m, H, C, V, V3)
            est['vectores'] += 1
            if any(R.hipotesis(n, m, H, C, V, V3, F) for F in R.admitidas(m, V, V3)):
                continue
            if not factible(*v):
                continue
            if RP.candidatas(*v):
                continue
            if E.admitidas(*v, 'es') or E.admitidas(*v, 'ew'):
                continue
            est['residuo'] += 1
            tu = N.tuplas_rsat(*v, dmax=None)
            dp = D.resolver_delta(*v)
            if dp is not None:
                err = controlar(dp, H, C, V, V3)
                if err:
                    est['FALLA verificación DP'] += 1
                    print('FALLA verificación DP', v, err[:3], flush=True)
            for tupla in tu:
                P, sol, sec, caso = N.armar(*v, tupla)
                err, _ = N.control_completo(P, sol, H, C, V, V3)
                est['tuplas R-sat armadas'] += 1
                if err:
                    est['FALLA R-sat'] += 1
                    print('FALLA R-sat', v, tupla, err[:3], flush=True)
            if tu:
                est['con R-sat'] += 1
                if dp is None:
                    est['R-sat sin DP (CONTRADICCIÓN)'] += 1
                print('   R-sat', v, 'delta', delta, 'holgura', hol, 'tuplas', tu, 'DP', dp is not None, flush=True)
                continue
            est['sin R-sat'] += 1
            r = resolver2(*v, tope=tope)
            if r == 'tope':
                z3r = 'tope'
            elif r is None:
                z3r = 'no'
            else:
                z3r = 'sí'
                err = controlar(r, H, C, V, V3)
                if err:
                    est['FALLA verificación z3'] += 1
                    print('FALLA verificación z3', v, err[:3], flush=True)
            est['sin R-sat, z3 ' + z3r] += 1
            dpr = 'sí' if dp is not None else 'no'
            if z3r != 'tope' and z3r != dpr:
                est['DP distinto de z3'] += 1
            print('   sin R-sat', v, 'delta', delta, 'holgura', hol, 'z3', z3r, 'DP', dpr, flush=True)
        print('n', n, 'm', m, dict(sorted(est.items())), flush=True)
    print('tiempo %.1f s' % (time.time() - t0), flush=True)


if __name__ == '__main__':
    main(int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]))
