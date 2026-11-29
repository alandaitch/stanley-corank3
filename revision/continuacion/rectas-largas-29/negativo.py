# Control negativo: perturbaciones de una realización guardada deben romper a veces criterio y Hilbert, y siempre a la vez.
import json, pickle, random, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from geo import *
base = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..')
cat = pickle.load(open(os.path.join(base, 'catalog3_8.pkl'), 'rb'))
R = json.load(open(os.path.join(base, 'avances-2026-11-29', 'rectas-largas', 'realizaciones.json')))
random.seed(1)
tab = {}
for r in [x for x in R if x['realizada']][:12]:
    m, i = r['m'], r['idx']; bl = [list(b) for b in cat[m][i]]
    for _ in range(6):
        ap = [tuple(a) for a in r['apices']]
        p = random.randrange(m); ap[p] = (ap[p][0] + random.randint(-3, 3), ap[p][1] + random.randint(-3, 3))
        V, E, c = celdas(ap)
        cr = not criterio(m, bl, c)
        w = [random.randint(1, 2) for _ in range(m)]
        hb = hilb_gamma(ap, w, V)[0] == h_dual(m, bl, w)
        tab[(cr, hb)] = tab.get((cr, hb), 0) + 1
print('(criterio, hilbert): cantidad', tab)
