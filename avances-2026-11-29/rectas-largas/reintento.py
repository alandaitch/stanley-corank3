# Reintento de los casos no realizados: mas tiempo y opcion de apice en el centro de la estrella.
import os, sys, json, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import censo
from rl import BASE
censo.CENTRO = True
m, budget, seed = int(sys.argv[1]), float(sys.argv[2]), int(sys.argv[3])
idxs = [int(x) for x in sys.argv[4].split(',')]
rng = random.Random(seed)
out = []
for idx in idxs:
    bigs = censo.cat[m][idx]
    apex, dirs, stats, tries = censo.search(m, bigs, budget, rng)
    out.append({'m': m, 'idx': idx, 'rectas': [list(B) for B in bigs], 'realizada': apex is not None, 'apices': apex,
                'muestras': tries, 'stats': {'receta=%s,celdas=%s,universal=%s' % k: v for k, v in stats.items()}})
    print(m, idx, [len(B) for B in bigs], 'SI' if apex else 'NO', tries, out[-1]['stats'], flush=True)
json.dump(out, open(os.path.join(BASE, 'reintento_%d_%s.json' % (m, sys.argv[4].replace(',', '-')[:20])), 'w'), indent=1)
