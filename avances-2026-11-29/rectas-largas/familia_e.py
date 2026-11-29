# Reintento largo de la familia (e) y de (f) 3x4 con la busqueda por PL.
import os, sys, json, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rl import BASE
import familias, censo_lp
budget = float(sys.argv[1]); rng = random.Random(int(sys.argv[2])); out = []
for tok in sys.argv[3].split(';'):
    fam, par = tok.split(':'); par = tuple(int(x) for x in par.split(','))
    m, lines = familias.geom(fam, par)
    ap, dirs, st = censo_lp.search_lp(m, lines, budget, rng)
    out.append({'familia': fam, 'par': par, 'm': m, 'rectas': lines, 'realizada': ap is not None, 'apices': ap, 'stats': st})
    print(fam, par, m, 'SI' if ap else 'NO', st, flush=True)
json.dump(out, open(os.path.join(BASE, 'familias_reintento_%s.json' % sys.argv[2]), 'w'), indent=1)
