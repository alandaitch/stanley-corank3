# Barrido del Teorema I sobre espacios lineales reales al azar.
# Uso: python3 run_teoI.py TOPE_SEG N_CONFIG SEMILLA SALIDA [extra.json]
import sys, signal, time, json, random, traceback
from collections import Counter, defaultdict
from lib import *
from gen import random_space
from teoI import run_config

TOPE = int(sys.argv[1]); NCONF = int(sys.argv[2]); SEED = int(sys.argv[3]); OUT = sys.argv[4]
EXTRA = sys.argv[5] if len(sys.argv) > 5 else None
signal.alarm(TOPE + 30)
t0 = time.time()
rng = random.Random(SEED)

W_EQ = [(1, 1), (2, 2)]
W_LT2 = [(3, 2), (4, 3), (5, 4)]
W_MID = [(2, 1), (5, 2), (3, 1)]
W_BIG = [(7, 2), (4, 1), (9, 2), (5, 1)]


def pick_weights(n, m):
    small = n * m > 60
    ws = [W_EQ[0] if small else rng.choice(W_EQ),
          (3, 2) if small else rng.choice(W_LT2),
          (2, 1) if small else rng.choice(W_MID),
          (4, 1) if small else rng.choice(W_BIG)]
    return ws


stats = Counter()
cats = Counter()
seen = set()
fails = []
nid = 0
nmon = 0
nconf = 0
f = open(OUT, 'w')


def handle(n, m, big, origin):
    global nid, nmon, nconf
    key = (n, m, frozenset(big))
    if key in seen:
        return
    seen.add(key)
    # variante: reparto parejo de los bloques de 3 y orden inverso de conversión
    try:
        recb = run_config(n, m, big, [(1, 1), (7, 2)], fill='balanced',
                          order=list(range(n // 2))[::-1], want_ideals=True)
        if 'skip' not in recb:
            stats['variante_parejo_ok'] += 1
            for (wa, ok, sz) in recb['ideals']:
                stats['variante_ideales'] += 1
                stats['variante_monomios'] += sz
        elif recb['skip'] == 'K<C':
            stats['variante_parejo_K<C'] += 1
    except Exception as ex:
        fails.append(('variante', n, m, [sorted(L) for L in big], traceback.format_exc()[-1500:]))
        stats['FALLA_variante'] += 1
    try:
        rec = run_config(n, m, big, pick_weights(n, m), want_ideals=False)
    except Exception as ex:
        fails.append((origin, n, m, [sorted(L) for L in big], repr(ex)[:400]))
        stats['falla_previa'] += 1
        return
    if 'skip' in rec:
        stats[rec['skip']] += 1
        if rec['skip'] == 'K<C':
            stats['K<C:' + rec['branch']] += 1
        return
    cat = (rec['branch'][:2], rec['ew'], rec['ord'], rec['corol'])
    if cats[cat] >= max(8, NCONF // 6) and origin == 'azar':
        stats['cupo_lleno'] += 1
        return
    try:
        rec = run_config(n, m, big, pick_weights(n, m), want_ideals=True)
    except Exception as ex:
        fails.append((origin, n, m, [sorted(L) for L in big], traceback.format_exc()[-1500:]))
        stats['FALLA'] += 1
        return
    cats[cat] += 1
    nconf += 1
    for (wa, ok, sz) in rec['ideals']:
        nid += 1
        nmon += sz
    rec['origin'] = origin
    rec['big'] = [sorted(L) for L in big]
    f.write(json.dumps(rec) + '\n')
    f.flush()


if EXTRA:
    for line in open(EXTRA):
        o = json.loads(line)
        handle(o['n'], o['m'], [frozenset(L) for L in o['big']], o.get('origin', 'extra'))

NMAX = int(sys.argv[6]) if len(sys.argv) > 6 else 9
MMAX = int(sys.argv[7]) if len(sys.argv) > 7 else 12
while nconf < NCONF and time.time() - t0 < TOPE:
    n = rng.randint(3, NMAX)
    m = rng.randint(4, MMAX)
    big, info = random_space(n, m, rng)
    handle(n, m, big, 'azar')

summary = dict(configs=nconf, ideales=nid, monomios=nmon, stats=dict(stats),
               categorias={str(k): v for k, v in cats.items()}, fallas=len(fails),
               segundos=round(time.time() - t0, 1))
print(json.dumps(summary, indent=1))
for fl in fails[:20]:
    print('FALLA', fl)
f.close()
