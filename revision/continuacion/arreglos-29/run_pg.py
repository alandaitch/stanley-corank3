"""Arreglos en PG al azar: verifica (i) finito/puro, (ii) maximos = regiones, (iii) Hilbert = h dual."""
import random, sys, time, pickle
from trop import *
random.seed(int(sys.argv[1]) if len(sys.argv) > 1 else 1)
N = int(sys.argv[2]) if len(sys.argv) > 2 else 300
BS = int(sys.argv[3]) if len(sys.argv) > 3 else 0
stats = defaultdict(int); fails = []
t0 = time.time()
while stats['tot'] < N and time.time() - t0 < 160:
    m = random.randint(4, 9)
    nb3 = random.choice([0, 0, 1, 1, 2, 3])
    ap = []
    for _ in range(nb3):
        if len(ap) + 3 > m: break
        v = (random.randint(-6, 6), random.randint(-6, 6))
        t = random.sample(range(1, 8), 3)
        ap += [(v[0] + t[0], v[1]), (v[0], v[1] + t[1]), (v[0] - t[2], v[1] - t[2])]
    while len(ap) < m:
        ap.append((random.randint(-8, 8), random.randint(-8, 8)))
    if len(set(ap)) < m or not is_PG(ap):
        stats['rejPG'] += 1; continue
    a = [random.randint(1, 5) for _ in range(m)]
    R = analyze(ap, a, check_bs=(BS and stats['tot'] < BS))
    if any(len(B) == m for B in R['blocks']):
        stats['allconc'] += 1; continue
    stats['tot'] += 1
    b3 = sum(1 for B in R['blocks'] if len(B) == 3)
    if b3: stats['with3'] += 1
    stats['b3sum'] += b3
    h, r = h_dual(R['blocks'], a)
    n = sum(a)
    ok = (R['pairs_once'] and R['finite'] and R['pure'] and R['max_eq_regions'] and R['lcm_ok']
          and R['chi'] == 1 and R['hilb'][:len(h)] == h and sum(R['hilb'][len(h):]) == 0 and r == 3)
    if 'bs_ok' in R:
        stats['bs_checked'] += 1
        if not R['bs_ok'][0]: ok = False; stats['bs_fail'] += 1
    # chequeo (b): numerador
    if not ok:
        stats['fail'] += 1
        fails.append((ap, a, {k: R[k] for k in ('pairs_once','finite','pure','max_eq_regions','lcm_ok','chi')}, R['hilb'], h, R.get('bs_ok')))
print(dict(stats), 'time', round(time.time() - t0, 1))
for f in fails[:5]: print(f)
pickle.dump(fails, open('fallas_pg_%s.pkl' % (sys.argv[1] if len(sys.argv) > 1 else 1), 'wb'))
