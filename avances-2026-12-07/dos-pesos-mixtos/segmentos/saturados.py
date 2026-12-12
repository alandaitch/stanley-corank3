"""Teorema R-sat (TEOREMA_R_SAT.md): la familia saturada con la cadena es.

Sea n = 2p + 1 >= 5, m = 2mu + 1 >= 5 y C = p*mu + 1 - delta, con delta >= 0.
La familia saturada tiene delta en {0, 1, 2}. El teorema vale con todo delta (§3).
Los pares son bloques. Llenos (s = mu): Z0 (ceros), G0 (colgante), H (una recta
(2,1) arriba, t = 1). Con un cuadrado menos (s = mu - 1): DT, D6, D5, D4, D2, D0.
La hipótesis R-sat pide enteros G, kT, k6, k5, k4, k2, k0 >= 0 con suma de las k
igual a delta y:
  (S1) Z = p - delta - G - H >= 0
  (S2) cF = V3 - G - 2kT - 2k6 - k5 >= 0
  (S3) vF = V + 1 + G - k5 - 2k4 - k2 >= 0
  (S4) 3cF + 2vF <= m - 2
  (S5) G <= H + k6 + k5 + k4 + k2 + phi, con phi = 1 si cF + vF >= 1;
       y kT >= 1 pide phi = 1
  (S6) k6 <= p - delta - [G >= 1]

Uso:
  python3 saturados.py todos NS MMIN MMAX     # todo vector saturado con holgura >= 0
  python3 saturados.py residuo NS MMIN MMAX   # vectores saturados del modelo por punto
  python3 saturados.py gen NS MMIN MMAX       # todo vector con 0 <= delta <= p: construye si vale R-sat
NS es una lista de n separados por comas. Con C = p*mu + 1 compara además el
criterio exacto de la Proposición R-sat0 con el solver exacto ds_dp.
"""
import sys
import collections
from itertools import product

import ds_dp
import reduccion_r as R
import r_prima as RP
import reduccion_es as E
from ds_alineada import verificar
from barrido import factible

TIPOS_D = ('DT', 'D6', 'D5', 'D4', 'D2', 'D0')


def hipotesis(n, m, H, C, V, V3):
    """Primera elección de bloques que cumple R-sat, o None."""
    p, mu = n // 2, (m - 1) // 2
    delta = p * mu + 1 - C
    if m % 2 == 0 or n % 2 == 0 or n < 5 or m < 5 or delta < 0 or delta > p or V3 < 1:
        return None
    for G in range(0, V3 + 1):
        for k in product(range(delta + 1), repeat=5):
            kT, k6, k5, k4, k2 = k
            k0 = delta - sum(k)
            if k0 < 0:
                continue
            Z = p - delta - G - H
            cF = V3 - G - 2 * kT - 2 * k6 - k5
            vF = V + 1 + G - k5 - 2 * k4 - k2
            if Z < 0 or cF < 0 or vF < 0 or 3 * cF + 2 * vF > m - 2:
                continue
            phi = 1 if cF + vF >= 1 else 0
            if G > H + k6 + k5 + k4 + k2 + phi or (kT >= 1 and phi == 0):
                continue
            if k6 > p - delta - (1 if G >= 1 else 0):
                continue
            return dict(G=G, Z=Z, H=H, DT=kT, D6=k6, D5=k5, D4=k4, D2=k2, D0=k0, cF=cF, vF=vF, phi=phi)
    return None


def criterio0(n, m, H, C, V, V3):
    """Proposición R-sat0: con C = p*mu + 1, DS′ tiene solución si y solo si esto vale."""
    p, mu = n // 2, (m - 1) // 2
    X = 3 * V3 + 2 * V + 3 - 2 * mu
    return H <= p and max(0, X) <= min(V3, H + 1, p - H)


def orden(b):
    """Secuencia de bloques de la prueba (§2)."""
    G, k6 = b['G'], b['D6']
    seq = ['D0'] * b['D0']
    ceros, haches = b['Z'], b['H']
    medio = []
    if k6 >= 1 and G <= k6:
        # cada D6 lleva su G0 delante mientras haya; los demás toman un Z0 o una H detrás
        for i in range(k6):
            if i < G:
                medio.append('G0')
            medio.append('D6')
            if i >= G - 1:
                if ceros:
                    medio.append('Z0'); ceros -= 1
                else:
                    assert haches, 'falta un par lleno tras D6'
                    medio.append('H'); haches -= 1
        g = 0
        acc = ['H'] * haches + ['D5'] * b['D5'] + ['D4'] * b['D4'] + ['D2'] * b['D2']
        medio += acc
    else:
        g = G
        acc = ['D6'] * k6 + ['H'] * haches + ['D5'] * b['D5'] + ['D4'] * b['D4'] + ['D2'] * b['D2']
        for a in acc:
            if g:
                medio.append('G0'); g -= 1
            medio.append(a)
        haches = 0
    if g:
        medio.append('G0'); g -= 1
    assert g == 0
    seq += ['Z0'] * ceros + medio + ['DT'] * b['DT']
    return seq


def columnas(tipo, m, mu):
    """Las dos columnas de un bloque, sin la cadena."""
    llenoL = [4, 3] * mu
    llenoR = [1, 0] * mu
    if tipo == 'Z0':
        return [0] + llenoL, [0] + llenoR
    if tipo == 'G0':
        return [0] + llenoL, [2] + llenoR
    if tipo == 'H':
        return [3] + llenoL, [0] + llenoR
    L = {'DT': [2, 1, 0], 'D6': [2, 1, 0], 'D5': [2, 1, 0], 'D4': [1, 0, 0], 'D2': [1, 0, 0], 'D0': [0, 0, 0]}[tipo]
    Rz = {'DT': [2, 1, 0], 'D6': [1, 0, 2], 'D5': [1, 0, 0], 'D4': [1, 0, 0], 'D2': [0, 0, 0], 'D0': [0, 0, 0]}[tipo]
    return L + [4, 3] * (mu - 1), Rz + [1, 0] * (mu - 1)


def construir(n, m, H, C, V, V3, b):
    p, mu = n // 2, (m - 1) // 2
    seq = orden(b)
    assert len(seq) == p, (seq, p)
    P, cs = [], []
    ternas = {'Z0': (0, 0), 'G0': (0, 1), 'H': (0, 0), 'DT': (1, 1), 'D6': (1, 1),
              'D5': (1, 0), 'D4': (0, 0), 'D2': (0, 0), 'D0': (0, 0)}
    for i, tipo in enumerate(seq):
        L, Rc = columnas(tipo, m, mu)
        if i == p - 1:
            Rc[m - 2], Rc[m - 1] = 4, 3
        P += [L, Rc]
        cs += list(ternas[tipo])
    cF, vF = b['cF'], b['vF']
    F = [2, 1, 0] * cF + [1, 0] * vF
    F += [0] * (m - 2 - len(F)) + [1, 0]
    P.append(F)
    cs.append(cF)
    verificar(P, n, m, H, C, V, V3, dict(c=cs, es=1, ew=0))
    return seq


def vectores_sat(n, m):
    p, mu = n // 2, (m - 1) // 2
    for C in range(p * mu - 1, p * mu + 2):
        for H in range(0, n * m):
            for V3 in range(1, n * m):
                for V in range(0, n * m):
                    D = n * m - 4 * C - 2 * H - 2 * V - 3 * V3
                    if D < 0:
                        break
                    yield H, C, V, V3, D


def vectores_gen(n, m):
    """Todo vector con C = p*mu + 1 - delta, 0 <= delta <= p, C >= 1, V3 >= 1 y holgura >= 0."""
    p, mu = n // 2, (m - 1) // 2
    for C in range(max(1, p * mu + 1 - p), p * mu + 2):
        for H in range(0, n * m):
            for V3 in range(1, n * m):
                for V in range(0, n * m):
                    D = n * m - 4 * C - 2 * H - 2 * V - 3 * V3
                    if D < 0:
                        break
                    yield H, C, V, V3, D


def gen(ns, m0, m1):
    """Modo gen: construye y verifica R-sat con todo delta entre 0 y p."""
    for n in ns:
        p = n // 2
        for m in range(m0 + (1 - m0 % 2), m1 + 1, 2):
            mu = (m - 1) // 2
            est = collections.Counter()
            for H, C, V, V3, D in vectores_gen(n, m):
                delta = p * mu + 1 - C
                b = hipotesis(n, m, H, C, V, V3)
                if not b:
                    est['sin R-sat (delta %d)' % delta] += 1
                    continue
                try:
                    construir(n, m, H, C, V, V3, b)
                    est['R-sat construida (delta %d)' % delta] += 1
                except Exception as e:
                    est['FALLA'] += 1
                    print('FALLA', (n, m, H, C, V, V3), b, repr(e)[:120], flush=True)
            print('n', n, 'm', m, dict(sorted(est.items())), flush=True)


def cubre_r(n, m, H, C, V, V3):
    if any(R.hipotesis(n, m, H, C, V, V3, F) for F in R.admitidas(m, V, V3)):
        return 'R'
    if RP.candidatas(n, m, H, C, V, V3):
        return 'R′'
    if E.admitidas(n, m, H, C, V, V3, 'es'):
        return 'R-es'
    if E.admitidas(n, m, H, C, V, V3, 'ew'):
        return 'R-ew'
    return None


def main(modo, ns, m0, m1):
    for n in ns:
        p = n // 2
        for m in range(m0 + (1 - m0 % 2), m1 + 1, 2):
            mu = (m - 1) // 2
            est = collections.Counter()
            for H, C, V, V3, D in vectores_sat(n, m):
                delta = p * mu + 1 - C
                if modo == 'residuo':
                    if not factible(n, m, H, C, V, V3):
                        continue
                    est['modelo'] += 1
                    previo = cubre_r(n, m, H, C, V, V3)
                    if previo:
                        est['con ' + previo] += 1
                        continue
                    est['residuo de R, R′, R-es y R-ew'] += 1
                b = hipotesis(n, m, H, C, V, V3)
                if b:
                    try:
                        construir(n, m, H, C, V, V3, b)
                        est['R-sat construida'] += 1
                    except Exception as e:
                        est['FALLA'] += 1
                        print('FALLA', (n, m, H, C, V, V3), b, repr(e)[:120], flush=True)
                    if modo == 'todos' and delta == 0 and not criterio0(n, m, H, C, V, V3):
                        est['R-sat sin criterio0'] += 1
                        print('DISCREPA R-sat0', (n, m, H, C, V, V3), flush=True)
                    continue
                r = ds_dp.resolver(n, m, H, C, V, V3, smin=mu - 2)
                if r:
                    Pd, sol = ds_dp.grilla(n, m, r)
                    verificar(Pd, n, m, H, C, V, V3, sol)
                    est['sin R-sat, DS′ por el DP (delta %d)' % delta] += 1
                    if modo == 'residuo':
                        print('   queda con DS′', (n, m, H, C, V, V3), 'D', D, 'delta', delta, flush=True)
                else:
                    est['sin DS′ (delta %d)' % delta] += 1
                    if modo == 'residuo':
                        print('   sin DS′', (n, m, H, C, V, V3), 'D', D, 'delta', delta, flush=True)
                if modo == 'todos' and delta == 0 and criterio0(n, m, H, C, V, V3):
                    est['criterio0 sin R-sat'] += 1
                    print('DISCREPA R-sat0', (n, m, H, C, V, V3), flush=True)
                if modo == 'todos' and delta == 0 and bool(r) != criterio0(n, m, H, C, V, V3):
                    est['DP distinto de criterio0'] += 1
                    print('DISCREPA DP', (n, m, H, C, V, V3), flush=True)
            print('n', n, 'm', m, dict(sorted(est.items())), flush=True)


if __name__ == '__main__':
    if sys.argv[1] == 'gen':
        gen([int(x) for x in sys.argv[2].split(',')], int(sys.argv[3]), int(sys.argv[4]))
    else:
        main(sys.argv[1], [int(x) for x in sys.argv[2].split(',')], int(sys.argv[3]), int(sys.argv[4]))
