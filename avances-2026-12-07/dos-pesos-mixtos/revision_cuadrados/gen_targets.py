# Busca por SAT espacios lineales reales para casos dirigidos: ew = 1 con K >= C, rama B2 con K >= C.
# Uso: python3 gen_targets.py TOPE_SEG SALIDA
import sys, signal, time, json, random
from itertools import combinations
from lib import *
from gen import KNOWN, z3_space, random_packing, cyc

TOPE = int(sys.argv[1]); OUT = sys.argv[2]
signal.alarm(TOPE + 60)
t0 = time.time()
rng = random.Random(7)
f = open(OUT, 'w')
found = 0
log = []


def targets_for(n, m, ntri, want):
    out = []
    for V3 in range(1, min(ntri, n * (m // 3)) + 1):
        for C in range(1, n * m // 4 + 1):
            for H in range(0, n * m // 2 + 1):
                Hp = H + 2 * C
                if Hp > m * (n // 2):
                    break
                for V in range(0, n * m // 2 + 1):
                    if 3 * V3 + 2 * Hp + 2 * V > n * m:
                        break
                    if V > Phi(m, n, V3):
                        break
                    if H + C > n * (n - 1) // 2:
                        continue
                    try:
                        sol = theorem_B(n, m, Hp, V3, V)
                    except AssertionError:
                        continue
                    K = K_of(n, sol['r'], sol['ew'])
                    if K < C:
                        continue
                    if want == 'ew' and sol['ew'] == 1:
                        out.append((V3, C, H, V))
                    if want == 'B2' and sol['branch'] == 'B2':
                        out.append((V3, C, H, V))
                    if want == 'B3' and sol['branch'] == 'B3':
                        out.append((V3, C, H, V))
    return out


def shift(tris, n):
    return [frozenset(x + n for x in L) for L in tris]


jobs = []
MK = KNOWN[8][0][1]
FANO = KNOWN[7][0][1]
DES = KNOWN[10][0][1]
for drop in (0, 1, 2):
    jobs.append((5, 8, 'MK-%d' % drop, MK[:8 - drop] if drop else MK, 'ew'))
    jobs.append((7, 8, 'MK-%d' % drop, MK[:8 - drop] if drop else MK, 'ew'))
for drop in (1, 2, 3):
    jobs.append((5, 7, 'Fano-%d' % drop, FANO[:7 - drop], 'ew'))
    jobs.append((7, 7, 'Fano-%d' % drop, FANO[:7 - drop], 'ew'))
jobs.append((5, 10, 'Desargues', DES, 'ew'))
jobs.append((7, 10, 'Desargues', DES, 'ew'))
for sd in range(3):
    pk = random_packing(11, random.Random(100 + sd), tries=4000)
    jobs.append((5, 11, 'azar11-%d' % len(pk), pk, 'ew'))
    pk = random_packing(10, random.Random(200 + sd), tries=4000)
    jobs.append((5, 10, 'azar10-%d' % len(pk), pk, 'ew'))
for n in (4, 5, 6, 7, 8, 9):
    pk = random_packing(9, random.Random(300 + n), tries=rng.randint(3, 10))
    jobs.append((n, 9, 'azar9-%d' % len(pk), pk, 'B2'))
    jobs.append((n, 9, 'Pappus', KNOWN[9][1][1], 'B2'))
for n in (6, 7, 8, 9):
    pk = random_packing(6, random.Random(400 + n), tries=20)
    jobs.append((n, 6, 'azar6-%d' % len(pk), pk, 'B3'))
    pk = random_packing(12, random.Random(500 + n), tries=30)
    jobs.append((n, 12, 'azar12-%d' % len(pk), pk, 'B3'))

for (n, m, name, tris, want) in jobs:
    if time.time() - t0 > TOPE:
        break
    tg = targets_for(n, m, len(tris), want)
    rng.shuffle(tg)
    got = 0
    tried = 0
    for (V3, C, H, V) in tg:
        if got >= 4 or time.time() - t0 > TOPE:
            break
        tried += 1
        for seed in range(2):
            lines, st = z3_space(n, m, shift(tris, n), targets=dict(V3=V3, C=C, H=H, V=V), seed=seed,
                                 timeout_ms=20000)
            if lines is not None:
                big = [L for L in lines if len(L) >= 3]
                f.write(json.dumps(dict(n=n, m=m, big=[sorted(L) for L in big],
                                        origin='%s:%s' % (want, name), target=(V3, C, H, V))) + '\n')
                f.flush()
                got += 1
                found += 1
                break
            if st == 'unsat':
                break
    log.append((n, m, name, want, len(tg), tried, got))
    print(n, m, name, want, 'objetivos', len(tg), 'probados', tried, 'hallados', got, flush=True)
print('total', found, 'segundos', round(time.time() - t0, 1))
