# Generación dirigida (segunda versión): cobertura exacta, ruptura de simetría y empaquetamientos al azar.
# Uso: python3 gen_ew.py TOPE_SEG SALIDA
import sys, signal, time, json, random
from lib import *
from gen import KNOWN, z3_space, random_packing

TOPE = int(sys.argv[1]); OUT = sys.argv[2]
signal.alarm(TOPE + 60)
t0 = time.time()
rng = random.Random(23)
f = open(OUT, 'w')


def targets_for(n, m, maxV3, want):
    out = []
    for V3 in range(1, min(maxV3, n * (m // 3)) + 1):
        for C in range(1, n * m // 4 + 1):
            for H in range(0, n * m // 2 + 1):
                Hp = H + 2 * C
                if Hp > m * (n // 2):
                    break
                if H + C > n * (n - 1) // 2:
                    break
                for V in range(0, n * m // 2 + 1):
                    if 3 * V3 + 2 * Hp + 2 * V > n * m or V > Phi(m, n, V3):
                        break
                    sol = theorem_B(n, m, Hp, V3, V)
                    if K_of(n, sol['r'], sol['ew']) < C:
                        continue
                    if (want == 'ew' and sol['ew'] == 1) or (want == sol['branch']):
                        out.append((V3, C, H, V))
    return out


def tstructs(m, V3, k=6):
    out = []
    for nm, tr in KNOWN.get(m, []):
        if len(tr) >= V3:
            out.append((nm, list(tr)))
            for _ in range(2):
                sub_ = rng.sample(list(tr), min(len(tr), V3 + rng.randint(0, 2)))
                out.append((nm + '-sub%d' % len(sub_), sub_))
    for _ in range(k):
        pk = random_packing(m, rng, tries=rng.randint(30, 3000))
        if len(pk) >= V3:
            pk = rng.sample(pk, min(len(pk), V3 + rng.randint(0, 2)))
            out.append(('azar%d' % len(pk), pk))
    return out


JOBS = [(5, 8, 'ew'), (7, 8, 'ew'), (9, 8, 'ew'), (5, 11, 'ew'), (5, 10, 'ew'), (7, 7, 'ew'), (7, 11, 'ew'),
        (5, 7, 'ew'), (7, 10, 'ew'),
        (6, 9, 'B2'), (8, 9, 'B2'), (7, 9, 'B2'), (5, 9, 'B2'), (4, 9, 'B2'), (9, 9, 'B2'),
        (6, 6, 'B3'), (8, 6, 'B3'), (7, 12, 'B3'), (9, 6, 'B3')]
budget = TOPE / len(JOBS)
total = 0
for (n, m, want) in JOBS:
    tj = time.time()
    if tj - t0 > TOPE:
        break
    maxV3 = {7: 7, 8: 8, 9: 12, 10: 13, 11: 17, 12: 20, 6: 4}.get(m, 3 * m)
    tg = targets_for(n, m, maxV3, want)
    rng.shuffle(tg)
    got = 0
    tried = 0
    status = []
    for (V3, C, H, V) in tg:
        if got >= 3 or time.time() - tj > budget:
            break
        for (nm, tr) in tstructs(m, V3):
            if time.time() - tj > budget:
                break
            tried += 1
            sh = [frozenset(x + n for x in L) for L in tr]
            lines, st = z3_space(n, m, sh, targets=dict(V3=V3, C=C, H=H, V=V), seed=rng.randint(0, 99),
                                 timeout_ms=6000)
            status.append(st)
            if lines is not None:
                big = [L for L in lines if len(L) >= 3]
                f.write(json.dumps(dict(n=n, m=m, big=[sorted(L) for L in big], origin='%s:%s' % (want, nm),
                                        target=(V3, C, H, V))) + '\n')
                f.flush()
                got += 1
                total += 1
                break
    print(n, m, want, 'objetivos', len(tg), 'llamadas', tried, 'hallados', got,
          'unsat', status.count('unsat'), 'unknown', status.count('unknown'), flush=True)
print('total', total, 'segundos', round(time.time() - t0, 1))
