# Control A: 30 realizaciones guardadas. Γ_A vs h del dual de (N, a).
import json, pickle, random, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from geo import *

base = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..')
cat = pickle.load(open(os.path.join(base, 'catalog3_8.pkl'), 'rb'))
R = json.load(open(os.path.join(base, 'avances-2026-11-29', 'rectas-largas', 'realizaciones.json')))
R = [r for r in R if r['realizada']]
random.seed(29)
sel = random.sample(R, 30)
fallas = 0
for r in sel:
    m, i = r['m'], r['idx']
    bl = [list(b) for b in cat[m][i]]
    ap = [tuple(map(int, a)) for a in r['apices']]
    V, E, c = celdas(ap)
    crit = criterio(m, bl, c)
    pesos = [[1] * m] + [[random.randint(1, 3) for _ in range(m)] for _ in range(3)]
    res = []
    for w in pesos:
        H, _ = hilb_gamma(ap, w, V)
        h = h_dual(m, bl, w)
        h2 = h_dual_span(m, bl, w)
        assert h == h2, (h, h2)
        ok = (H == h)
        res.append(ok)
        if not ok:
            fallas += 1
            print('FALLA', m, i, w, H, h)
    print(f'{m}_{i}', 'celdas_ok' if not crit else ('celdas_mal', crit[:3]), 'hilb', res, flush=True)
print('fallas', fallas)
