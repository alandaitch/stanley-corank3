# Junta los censos, reverifica cada realizacion (criterio de celdas + Hilbert universal) y arma la tabla.
import os, sys, json, glob, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rl import *
import censo

real = {}
recstats = {}
for f in sorted(glob.glob(os.path.join(BASE, '*.json'))):
    name = os.path.basename(f)
    if not (name.startswith('censo_') or name.startswith('reintento_') or name.startswith('lp_')): continue
    for r in json.load(open(f)):
        key = (r['m'], r['idx'])
        for k, v in r.get('stats', {}).items(): recstats[k] = recstats.get(k, 0) + v
        if r.get('apices') and key not in real:
            real[key] = [tuple(a) for a in r['apices']]
rng = random.Random(5)
out = []; rows = {}
for m in range(5, 9):
    for idx, bigs in enumerate(censo.cat[m]):
        larga = any(len(B) >= 4 for B in bigs)
        tag = censo.is_fano_like(m, bigs)
        if not larga and tag is None: continue
        ap = real.get((m, idx))
        ok = ap is not None and cell_criterion(ap, m, bigs) and is_universal(m, bigs, ap, rng)
        out.append({'m': m, 'idx': idx, 'rectas_largas': [list(B) for B in bigs], 'grupo': 'largas' if larga else tag,
                    'realizada': bool(ok), 'apices': ap if ok else None})
        g = 'largas' if larga else 'fano'
        rows.setdefault((m, g), [0, 0, []])
        rows[(m, g)][0] += 1
        if ok: rows[(m, g)][1] += 1
        else: rows[(m, g)][2].append((idx, [list(B) for B in bigs], tag))
json.dump(out, open(os.path.join(BASE, 'realizaciones.json'), 'w'), indent=1)
for k in sorted(rows): print(k, rows[k][0], rows[k][1], rows[k][2])
print('estadistica receta/celdas/universal:', recstats)
