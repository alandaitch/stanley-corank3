# Censo: realizacion universal de geometrias con rectas largas por construccion dirigida.
# Uso: python3 censo.py m segundos_por_geometria grupo(largas|fano) semilla
import os, sys, pickle, random, itertools, json, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rl import *
ROOT = os.path.abspath(os.path.join(BASE, '..', '..'))
cat = pickle.load(open(os.path.join(ROOT, 'catalog3_8.pkl'), 'rb'))

def is_fano_like(m, bigs):
    if any(len(B) > 3 for B in bigs):
        return None
    # Mobius-Kantor: 8 puntos, 8 rectas de 3, cada punto en 3
    if m == 8 and len(bigs) == 8 and all(sum(p in B for B in bigs) == 3 for p in range(8)):
        return 'Mobius-Kantor'
    for S in itertools.combinations(range(m), 7):
        k = sum(1 for B in bigs if set(B) <= set(S))
        if k == 7: return 'contiene Fano'
    for S in itertools.combinations(range(m), 7):
        k = sum(1 for B in bigs if set(B) <= set(S))
        if k == 6: return 'contiene no-Fano'
    return None

CENTRO = False
def search(m, bigs, budget, rng):
    lines = [tuple(B) for B in bigs]
    inc = [(li, p) for li, L in enumerate(lines) for p in L]
    stats = {}
    t0 = time.time(); tries = 0
    while time.time() - t0 < budget:
        dirs = {}
        for li, L in enumerate(lines):
            while True:
                d = [rng.randrange(3) for _ in L]
                if CENTRO and rng.random() < 0.5: d[rng.randrange(len(L))] = 3
                if len(set(d) - {3}) >= 2 or (3 in d and len(set(d)) >= 2): break
            for p, j in zip(L, d): dirs[(li, p)] = j
        basis, ineq = setup(m, lines, dirs)
        for _ in range(12):
            apex = sample2(basis, ineq, m, rng, 6)
            if apex is None: break
            tries += 1
            rec = recipe_ok(apex, lines)
            crit = cell_criterion(apex, m, bigs)
            r = gamma(apex, [1] * m)
            ok1 = r is not None and r[1] and r[0] == hvec(m, bigs, [1] * m)
            uni = ok1 and is_universal(m, bigs, apex, rng)
            key = (rec, crit, uni)
            stats[key] = stats.get(key, 0) + 1
            if uni:
                return apex, dirs, stats, tries
    return None, None, stats, tries

if __name__ == '__main__':
    m, budget, grupo, seed = int(sys.argv[1]), float(sys.argv[2]), sys.argv[3], int(sys.argv[4])
    CENTRO = len(sys.argv) > 5
    if CENTRO: grupo_arch = grupo + '_centro'
    else: grupo_arch = grupo
    rng = random.Random(seed)
    out = []
    for idx, bigs in enumerate(cat[m]):
        if grupo == 'largas':
            if not any(len(B) >= 4 for B in bigs): continue
            tag = None
        else:
            tag = is_fano_like(m, bigs)
            if tag is None: continue
        apex, dirs, stats, tries = search(m, bigs, budget, rng)
        rec = {'m': m, 'idx': idx, 'rectas': [list(B) for B in bigs], 'tag': tag,
               'realizada': apex is not None, 'apices': apex, 'muestras': tries,
               'direcciones': None if dirs is None else {'%d,%d' % k: v for k, v in dirs.items()},
               'stats': {'receta=%s,celdas=%s,universal=%s' % k: v for k, v in stats.items()}}
        out.append(rec)
        print(m, idx, [len(B) for B in bigs], tag, 'SI' if apex else 'NO', tries, rec['stats'], flush=True)
    json.dump(out, open(os.path.join(BASE, 'censo_%s_%d.json' % (grupo_arch, m)), 'w'), indent=1)
