# Barrido aritmético: Teorema B con H' cualquiera y conversión de K bloques (y de 1 bloque).
# Comprueba las reglas locales simbólicas (para todo w >= a) y el multiconjunto.
# Uso: python3 arit.py TOPE_SEG NMAX MMAX
import sys, signal, time, json
from collections import Counter
from lib import *

TOPE = int(sys.argv[1]); NMAX = int(sys.argv[2]); MMAX = int(sys.argv[3])
signal.alarm(TOPE + 30)
t0 = time.time()
cnt = Counter()
fails = []
for n in range(3, NMAX + 1):
    for m in range(4, MMAX + 1):
        if time.time() - t0 > TOPE:
            break
        p = n // 2
        for V3 in range(1, n * (m // 3) + 1):
            for Hp in range(1, m * p + 1):
                if 3 * V3 + 2 * Hp > n * m:
                    break
                for V in range(0, Phi(m, n, V3) + 1):
                    if 3 * V3 + 2 * Hp + 2 * V > n * m:
                        break
                    for fill in ('greedy', 'balanced'):
                        try:
                            sol = theorem_B(n, m, Hp, V3, V, fill=fill)
                        except AssertionError as ex:
                            cnt['excepcion_B'] += 1
                            if len(fails) < 30: fails.append(('B', n, m, Hp, V3, V, fill, repr(ex)[:300]))
                            continue
                        if sol['anom']:
                            cnt['anomalia_B'] += 1
                            if len(fails) < 30: fails.append(('anom', n, m, Hp, V3, V, fill, sol['anom']))
                        cnt['B_' + sol['branch'][:2]] += 1
                        if sol['ew']: cnt['ew=1'] += 1
                        if sol['ord']: cnt['respaldo_ord'] += 1
                        dB = grid_B(n, m, sol)
                        unitQ = {n - 3} if sol['ew'] else set()
                        e = check_symbolic(n, m, dB, unitQ_cols=unitQ, cT=sol['c'][n - 1])
                        if e:
                            cnt['falla_grilla_B'] += 1
                            if len(fails) < 30: fails.append(('gridB', n, m, Hp, V3, V, fill, e[:5], sol))
                            continue
                        K = K_of(n, sol['r'], sol['ew'])
                        for C in sorted(set([1, K])):
                            if C < 1 or C > K:
                                continue
                            d = [col[:] for col in dB]
                            done = convert(n, m, d, sol, C)
                            assert done == C
                            ms = multiset(d)
                            want = Counter({W_: Hp - C, A_: V + V3 + C, WA: C, A2: V3})
                            want = Counter({k: v for k, v in want.items() if v})
                            if ms != want:
                                cnt['falla_multiconjunto'] += 1
                                continue
                            e = check_symbolic(n, m, d, unitQ_cols=unitQ, cT=sol['c'][n - 1])
                            cnt['conversiones_probadas'] += 1
                            if e:
                                cnt['falla_conversion'] += 1
                                if len(fails) < 30: fails.append(('conv', n, m, Hp, V3, V, fill, C, e[:5]))
                        cnt['vectores'] += 1
print(json.dumps(dict(cnt), indent=1), 'segundos', round(time.time() - t0, 1))
for fl in fails:
    print('FALLA', fl)
