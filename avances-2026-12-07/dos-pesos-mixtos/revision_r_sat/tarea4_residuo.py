"""Tarea 4: saturados del modelo por punto que no cumplen R, R′, R-es ni R-ew.

Uso: python3 tarea4_residuo.py N MMIN MMAX TOPE
Recorre m impar entre MMIN y MMAX, C >= p mu - 1, H >= 0, V >= 0, V3 >= 1 y holgura >= 0.
Saturado: C = p mu + 1 - delta con delta en {0, 1, 2}. Exceso: C >= p mu + 2 (se informa aparte).
Cajas negras: reduccion_r (hipótesis R), r_prima.candidatas (R′), reduccion_es.admitidas (R-es, R-ew),
barrido.factible (modelo por punto) y ds_prima.resolver2 (z3, tope en segundos).
Para cada vector del residuo:
- hipótesis R-sat (implementación propia) y, si vale, arma y verifica toda tupla;
- orden exacto con los mismos nueve bloques (nucleo.tuplas_exactas);
- solver exacto propio (ds_exacto.py);
- si no cumple R-sat: z3 con el tope dado.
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
    for C in range(max(1, p * mu - 1), n * m // 4 + 1):
        base = n * m - 4 * C
        for H in range(0, base // 2 + 1):
            for V in range(0, (base - 2 * H) // 2 + 1):
                for V3 in range(1, (base - 2 * H - 2 * V) // 3 + 1):
                    yield H, C, V, V3, base - 2 * H - 2 * V - 3 * V3


def controlar(sol, H, C, V, V3):
    P = N.armar_ds(sol)
    err, _ = N.control_completo(P, sol, H, C, V, V3)
    return err


def main(n, m0, m1, tope):
    t0 = time.time()
    p = n // 2
    for m in range(m0, m1 + 1):
        if m % 2 == 0:
            continue
        mu = m // 2
        est = Counter()
        for H, C, V, V3, Dh in vectores(n, m):
            v = (n, m, H, C, V, V3)
            if any(R.hipotesis(n, m, H, C, V, V3, F) for F in R.admitidas(m, V, V3)):
                continue
            if not factible(*v):
                continue
            if RP.candidatas(*v):
                continue
            if E.admitidas(*v, 'es') or E.admitidas(*v, 'ew'):
                continue
            delta = p * mu + 1 - C
            clase = 'saturado' if delta >= 0 else 'exceso'
            est['residuo ' + clase] += 1
            tu = N.tuplas_rsat(*v)
            ex = N.tuplas_exactas(*v)
            dp = D.resolver_saturado(*v) if delta >= 0 else D.resolver(*v)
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
            for tupla, sec in ex:
                P, sol = N.armar_secuencia(*v, tupla, sec)
                err, _ = N.control_completo(P, sol, H, C, V, V3)
                if err:
                    est['FALLA orden exacto'] += 1
                    print('FALLA orden exacto', v, tupla, sec, err[:3], flush=True)
            if tu:
                est[clase + ' con R-sat'] += 1
                print('   R-sat', v, 'delta', delta, 'holgura', Dh, 'tuplas', len(tu), 'DP', dp is not None, flush=True)
                if dp is None:
                    est['R-sat sin DP (CONTRADICCIÓN)'] += 1
                continue
            est[clase + ' sin R-sat'] += 1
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
            est[clase + ' sin R-sat, z3 ' + z3r] += 1
            if ex:
                est[clase + ' sin R-sat, con orden exacto'] += 1
            dpr = 'sí' if dp is not None else 'no'
            if z3r != 'tope' and z3r != dpr:
                est['DP distinto de z3'] += 1
            extra = ''
            if isinstance(r, dict):
                extra = 's %s h %s t %s g %s es %d ew %d gl %d c %s v %s z %s' % (
                    r['s'], r['h'], r['t'], r['g'], r['es'], r['ew'], r['gl'], r['c'], r['v'], r['z'])
            print('   sin R-sat', v, 'delta', delta, 'holgura', Dh, 'z3', z3r, 'DP', dpr,
                  'orden exacto', [t for t, s in ex][:3], extra, flush=True)
        print('n', n, 'm', m, dict(sorted(est.items())), flush=True)
    print('tiempo %.1f s' % (time.time() - t0), flush=True)


if __name__ == '__main__':
    main(int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]))
