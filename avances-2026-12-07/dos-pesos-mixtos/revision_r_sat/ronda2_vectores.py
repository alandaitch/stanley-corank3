"""Segunda ronda, tareas 3 y 4: los diez vectores con delta = 3 o 4 que dio el coordinador.

Uso: python3 ronda2_vectores.py [TOPE]
TOPE: segundos de z3 por vector (300 por defecto).
Seis vectores con solución de DS′ (tarea 3): hipótesis R-sat con delta libre, armado y control de
toda tupla, orden exacto con los mismos bloques y solver exacto propio.
Cuatro vectores sin solución de DS′ (tarea 4): diagnóstico de (S1) a (S6), orden exacto,
solver exacto propio sin cota sobre s (smin = 0), con smin = max(0, mu - delta), y z3 (ds_prima.resolver2).
En los diez: cajas negras R, R′, R-es, R-ew y modelo por punto (barrido.factible).
"""
import sys
import time
import nucleo as N
import ds_exacto as D
import reduccion_r as R
import r_prima as RP
import reduccion_es as E
from barrido import factible
from ds_prima import resolver2

SEIS = [(9, 11, 0, 18, 1, 8), (9, 13, 0, 22, 2, 8), (11, 11, 0, 22, 1, 10),
        (11, 11, 0, 23, 0, 9), (11, 11, 0, 23, 1, 8), (11, 11, 1, 23, 1, 8)]
CUATRO = [(9, 11, 0, 18, 0, 9), (9, 13, 0, 22, 1, 9), (11, 11, 0, 22, 0, 11), (11, 11, 1, 23, 0, 9)]


def datos(v):
    n, m, H, C, V, V3 = v
    p, mu = n // 2, m // 2
    delta = p * mu + 1 - C
    hol = n * m - 4 * C - 2 * H - 2 * V - 3 * V3
    return p, mu, delta, hol, N.demanda_X(m, V, V3)


def cajas_negras(v):
    n, m, H, C, V, V3 = v
    r = any(R.hipotesis(n, m, H, C, V, V3, F) for F in R.admitidas(m, V, V3))
    rp = bool(RP.candidatas(*v))
    res = bool(E.admitidas(*v, 'es'))
    rew = bool(E.admitidas(*v, 'ew'))
    fac = factible(*v)
    return 'R %s, R′ %s, R-es %s, R-ew %s, modelo por punto %s' % (r, rp, res, rew, fac)


def diagnostico(v):
    """Cuenta las tuplas que cumplen (S1)-(S3), (S1)-(S4), (S1)-(S5) y (S1)-(S6).
    Da el menor exceso de (S4), 3 cF + 2 vF - (m - 2), y el mayor aporte frente a X."""
    n, m, H, C, V, V3 = v
    p, mu, delta, hol, X = datos(v)
    c = [0, 0, 0, 0]
    exceso, aporte = None, None
    for G in range(0, p + 1):
        for (kT, k6, k5, k4, k2, k0) in N.composiciones(delta, 6):
            Z = p - delta - G - H
            cF = V3 - G - 2 * kT - 2 * k6 - k5
            vF = V + 1 + G - k5 - 2 * k4 - k2
            if Z < 0 or cF < 0 or vF < 0:
                continue
            c[0] += 1
            e = 3 * cF + 2 * vF - (m - 2)
            a = G + 6 * (kT + k6) + 5 * k5 + 4 * k4 + 2 * k2
            exceso = e if exceso is None else min(exceso, e)
            aporte = a if aporte is None else max(aporte, a)
            if e > 0:
                continue
            c[1] += 1
            phi = 1 if cF + vF >= 1 else 0
            if G > H + k6 + k5 + k4 + k2 + phi or (kT >= 1 and phi == 0):
                continue
            c[2] += 1
            if k6 > p - delta - (1 if G >= 1 else 0):
                continue
            c[3] += 1
    return c, exceso, aporte


def controlar(sol, H, C, V, V3):
    P = N.armar_ds(sol)
    err, _ = N.control_completo(P, sol, H, C, V, V3)
    return err


def resumen(sol):
    return 's %s h %s t %s g %s c %s v %s z %s es %d ew %d gl %d' % (
        sol['s'], sol['h'], sol['t'], sol['g'], sol['c'], sol['v'], sol['z'], sol['es'], sol['ew'], sol['gl'])


def seis():
    print('== TAREA 3: seis vectores con solución de DS′', flush=True)
    for v in SEIS:
        n, m, H, C, V, V3 = v
        p, mu, delta, hol, X = datos(v)
        print('vector', v, 'p', p, 'mu', mu, 'delta', delta, 'holgura', hol, 'X', X, flush=True)
        print('   cajas negras:', cajas_negras(v), flush=True)
        print('   R-sat con delta <= 2 (primera ronda):', N.tuplas_rsat(*v), flush=True)
        tu = N.tuplas_rsat(*v, dmax=None)
        print('   R-sat con delta libre: %d tuplas %s' % (len(tu), tu), flush=True)
        for i, tupla in enumerate(tu):
            P, sol, sec, caso = N.armar(*v, tupla)
            err, usa = N.control_completo(P, sol, H, C, V, V3)
            G, kT, k6, k5, k4, k2, k0 = tupla
            cF = V3 - G - 2 * kT - 2 * k6 - k5
            vF = V + 1 + G - k5 - 2 * k4 - k2
            print('   tupla', tupla, 'caso', caso, 'cF', cF, 'vF', vF, 'secuencia', ' '.join(sec) + ' F',
                  'unidad', usa, 'errores', err, flush=True)
            if i == 0:
                print('\n'.join('      ' + fila for fila in N.mostrar(P).split('\n')), flush=True)
        ex = N.tuplas_exactas(*v, dmax=None)
        print('   orden exacto con los mismos bloques: %d tuplas %s' % (len(ex), [t for t, s in ex]), flush=True)
        t0 = time.time()
        dp = D.resolver_delta(*v)
        if dp is None:
            print('   solver exacto (smin = max(0, mu - delta)): sin solución (CONTRADICCIÓN)', flush=True)
        else:
            print('   solver exacto (smin = max(0, mu - delta)): solución, errores %s, %.1f s'
                  % (controlar(dp, H, C, V, V3), time.time() - t0), flush=True)
            print('      ' + resumen(dp), flush=True)


def cuatro(tope):
    print('== TAREA 4: cuatro vectores sin solución de DS′', flush=True)
    for v in CUATRO:
        n, m, H, C, V, V3 = v
        p, mu, delta, hol, X = datos(v)
        print('vector', v, 'p', p, 'mu', mu, 'delta', delta, 'holgura', hol, 'X', X, flush=True)
        print('   cajas negras:', cajas_negras(v), flush=True)
        tu = N.tuplas_rsat(*v, dmax=None)
        c, exceso, aporte = diagnostico(v)
        print('   R-sat con delta libre: %d tuplas' % len(tu), flush=True)
        print('   tuplas con (S1)-(S3) %d, con (S1)-(S4) %d, con (S1)-(S5) %d, con (S1)-(S6) %d'
              % tuple(c), flush=True)
        print('   menor exceso de (S4): %s; mayor aporte G + 6(kT + k6) + 5 k5 + 4 k4 + 2 k2: %s frente a X = %d'
              % (exceso, aporte, X), flush=True)
        ex = N.tuplas_exactas(*v, dmax=None)
        print('   orden exacto con los mismos bloques: %d tuplas' % len(ex), flush=True)
        for nombre, f in (('smin = max(0, mu - delta)', D.resolver_delta),
                          ('smin = 0', lambda *w: D.resolver(*w, smin=0))):
            t0 = time.time()
            dp = f(*v)
            txt = 'sin solución' if dp is None else 'SOLUCIÓN, errores %s, %s' % (controlar(dp, H, C, V, V3),
                                                                                 resumen(dp))
            print('   solver exacto (%s): %s, %.1f s' % (nombre, txt, time.time() - t0), flush=True)
        t0 = time.time()
        r = resolver2(*v, tope=tope)
        if r == 'tope':
            txt = 'tope'
        elif r is None:
            txt = 'sin solución'
        else:
            txt = 'SOLUCIÓN, errores %s, %s' % (controlar(r, H, C, V, V3), resumen(r))
        print('   z3 (tope %d s): %s, %.1f s' % (tope, txt, time.time() - t0), flush=True)


if __name__ == '__main__':
    tope = int(sys.argv[1]) if len(sys.argv) > 1 else 300
    t0 = time.time()
    seis()
    cuatro(tope)
    print('tiempo %.1f s' % (time.time() - t0), flush=True)
