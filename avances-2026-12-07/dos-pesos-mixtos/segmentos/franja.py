"""Teorema de la franja (FRANJA.md): elección explícita de bloques de R-sat con bandas.

Sea n = 2p + 1 >= 5, m = 2mu + 1 >= 5 y C = p*mu + 1 - delta, con delta <= p.
Condiciones necesarias del modelo por punto (Lema del modelo, FRANJA.md, §1):
  (N1) holgura >= 0;  (N2) V + V3 <= mu - 2 + 2 delta;
  (N3) H <= p - 2 + 2 delta;  (N4) mu <= n.
El teorema pide además H <= p - delta. Da k y los bloques de la §2 de FRANJA.md.

Uso:
  python3 franja.py aritmetica NMAX [MMIN [MMAX]]   controla (B1)-(B6) en todo vector, n <= NMAX
  python3 franja.py cuadriculas NMAX [MMIN [MMAX]]  construye y verifica cada cuadrícula, n <= NMAX
  (MMIN y MMAX acotan m; por omisión, 5 <= m <= 2n + 1)
  python3 franja.py resto NMAX          cuenta los vectores con H > p - delta: R, R′, R-es o R-ew
"""
import sys
import collections

import saturados as S
import rsat_bandas as RB


def necesarias(n, m, H, C, V, V3):
    """(N1)-(N4), con m impar >= 5, V3 >= 1 y delta <= p."""
    p, mu = n // 2, m // 2
    delta = p * mu + 1 - C
    return (m % 2 == 1 and m >= 5 and n % 2 == 1 and n >= 5 and V3 >= 1 and delta <= p
            and n * m - 4 * C - 2 * H - 2 * V - 3 * V3 >= 0
            and V + V3 <= mu - 2 + 2 * delta and H <= p - 2 + 2 * delta and mu <= n)


def eleccion(n, m, H, C, V, V3):
    """k y los bloques de la prueba (FRANJA.md, §2). Pide necesarias() y H <= p - delta."""
    p, mu = n // 2, m // 2
    delta = p * mu + 1 - C
    kmin = max(0, -delta)
    Y = 3 * V3 + 2 * V + 4 - m - 6 * delta
    if V3 >= 2 * (delta + kmin):
        # caso A: delta + k bloques D_T
        k = max(kmin, -(-Y // 2))
        kT, k5, k4, k2, k0 = delta + k, 0, 0, 0, 0
    elif V == 0 and V3 % 2 == 1:
        # caso B1: V3 impar sin verticales; una terna queda en la columna libre
        # con m = 5 la vertical va a un D_2: la columna libre tiene lugar para una sola terna
        k = 0
        kT, k5, k4, k2 = (V3 - 1) // 2, 0, 0, 1 if m == 5 else 0
        k0 = delta - kT - k2
    else:
        # caso B2: D_T, a lo sumo un D_5, y D_4 / D_2 para bajar v_F a mu - 1
        k = 0
        kT, k5 = V3 // 2, V3 % 2
        vmax = V + 1 - k5
        baja = vmax - min(vmax, mu - 1)
        k4, k2 = baja // 2, baja % 2
        k0 = delta - kT - k5 - k4 - k2
    d = delta + k
    cF = V3 - 2 * kT - k5
    vF = V + 2 * k + 1 - k5 - 2 * k4 - k2
    b = dict(G=0, Z=p - d - H, H=H, DT=kT, D6=0, D5=k5, D4=k4, D2=k2, D0=k0,
             cF=cF, vF=vF, phi=1 if cF + vF >= 1 else 0)
    return k, b


def controla(n, m, H, C, V, V3, k, b):
    """(B1)-(B6): la hipótesis R-sat del vector corrido, con los bloques dados."""
    p = n // 2
    d = p * (m // 2) + 1 - C + k
    ks = [b[t] for t in ('DT', 'D6', 'D5', 'D4', 'D2', 'D0')]
    G, cF, vF = b['G'], b['cF'], b['vF']
    phi = 1 if cF + vF >= 1 else 0
    return (min(ks + [G, b['Z']]) >= 0 and sum(ks) == d and b['Z'] == p - d - G - H
            and cF == V3 - G - 2 * b['DT'] - 2 * b['D6'] - b['D5']
            and vF == V + 2 * k + 1 + G - b['D5'] - 2 * b['D4'] - b['D2']
            and cF >= 0 and vF >= 0 and 3 * cF + 2 * vF <= m - 2
            and G <= H + b['D6'] + b['D5'] + b['D4'] + b['D2'] + phi and not (b['DT'] >= 1 and phi == 0)
            and b['D6'] <= p - d - (1 if G >= 1 else 0) and 0 <= k <= p - 1)


def vectores(nmax, mmin=5, mmax=None):
    """Todo vector con necesarias() y H <= p - delta, con n <= nmax y mmin <= m <= mmax."""
    for n in range(5, nmax + 1, 2):
        p = n // 2
        for m in range(mmin, min(2 * n + 1, mmax or 2 * n + 1) + 1, 2):
            mu = m // 2
            for delta in range(-mu, p + 1):
                C = p * mu + 1 - delta
                if C < 1:
                    continue
                for V3 in range(1, mu - 2 + 2 * delta + 1):
                    for V in range(0, mu - 2 + 2 * delta - V3 + 1):
                        for H in range(0, min(p - delta, p - 2 + 2 * delta) + 1):
                            v = (n, m, H, C, V, V3)
                            if necesarias(*v):
                                yield v


def aritmetica(nmax, mmin=5, mmax=None):
    est = collections.Counter()
    for v in vectores(nmax, mmin, mmax):
        k, b = eleccion(*v)
        est['k = %d' % k if controla(*v, k, b) else 'FALLA'] += 1
        if not controla(*v, k, b):
            print('FALLA', v, k, b, flush=True)
    print('n <=', nmax, 'm en', (mmin, mmax or '2n + 1'), dict(sorted(est.items())), flush=True)


def cuadriculas(nmax, mmin=5, mmax=None):
    est = collections.Counter()
    for v in vectores(nmax, mmin, mmax):
        k, b = eleccion(*v)
        assert controla(*v, k, b), v
        # el Teorema R-sat (k = 0) o el Teorema R-sat con bandas (k >= 1); cada uno verifica la cuadrícula
        if k == 0:
            S.construir(*v, b)
        else:
            RB.construir_k(*v, k, b)
        est['k = %d' % k] += 1
    print('n <=', nmax, 'm en', (mmin, mmax or '2n + 1'), 'cuadrículas verificadas', dict(sorted(est.items())), flush=True)


def resto(nmax):
    """Vectores con necesarias() y H > p - delta: ¿R, R′, R-es o R-ew? (sin el modelo por punto)."""
    import reduccion_r as R
    import r_prima as RP
    import reduccion_es as E
    for n in range(5, nmax + 1, 2):
        p = n // 2
        est = collections.Counter()
        for m in range(7, 2 * n + 2, 2):
            mu = m // 2
            for delta in range(1, p + 1):
                C = p * mu + 1 - delta
                for V3 in range(1, mu - 2 + 2 * delta + 1):
                    for V in range(0, mu - 2 + 2 * delta - V3 + 1):
                        for H in range(p - delta + 1, p - 2 + 2 * delta + 1):
                            v = (n, m, H, C, V, V3)
                            if not necesarias(*v):
                                continue
                            if any(R.hipotesis(*v, F) for F in R.admitidas(m, V, V3)):
                                est['R'] += 1
                            elif RP.candidatas(*v):
                                est['R′'] += 1
                            elif E.admitidas(*v, 'es') or E.admitidas(*v, 'ew'):
                                est['R-es o R-ew'] += 1
                            else:
                                est['ninguna'] += 1
                                print('   ninguna', v, 'delta', delta, flush=True)
        print('n', n, dict(sorted(est.items())), flush=True)


if __name__ == '__main__':
    modo, args = sys.argv[1], [int(x) for x in sys.argv[2:]]
    {'aritmetica': aritmetica, 'cuadriculas': cuadriculas, 'resto': resto}[modo](*args)
