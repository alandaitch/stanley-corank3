# Detalle del caso K4 -> Fano: arreglos con h=(1,3,6,6) y transversal (2,2,2).
import os, json, random, itertools, collections, time
from base import *

def transv(apex, w, R, lam):
    for x in range(-R, R + 1):
        for y in range(-R, R + 1):
            cL = (x, y, 0)
            if all(gp(cL, c) for c in apex) and tuple(crossing_masses(apex, w, cL)) == lam: return cL
    return None

def estructura(apex):
    sup = sum(1 for a, b in itertools.combinations(apex, 2) if not gp(a, b))
    vert = {}
    for i, j in itertools.combinations(range(len(apex)), 2):
        if gp(apex[i], apex[j]):
            v = inter(apex[i], apex[j]); vert.setdefault(v, set()).update([i, j])
    tri = sorted(tuple(sorted(B)) for B in vert.values() if len(B) >= 3)
    return sup, tri

T0 = time.time()
for fn in ['especiales.jsonl', 'fijo.jsonl']:
    for ln in open(os.path.join(REAL, fn)):
        d = json.loads(ln)
        if d['nombre'] == 'cuadrilatero w=1':
            apex = [(x, y, 0) for x, y, _ in d['arreglo']]
            print('hallado', fn, apex, 'pares superpuestos, bloques>=3:', estructura(apex), '| (2,2,2) en R=60:', transv(apex, [1]*6, 60, (2, 2, 2)))
# fiel en PG: cuadrilatero por construccion inductiva (tres libres + dos pasos 'uno' + uno con dos ejes no hace falta)
random.seed(7); res = collections.Counter(); ej = None
while time.time() - T0 < 70:
    apex = list({(random.randint(-5, 5), random.randint(-5, 5), 0) for _ in range(6)})
    if len(apex) < 6 or H_A(apex, [1]*6) != [1, 3, 6, 6]: continue
    sup, tri = estructura(apex)
    t = transv(apex, [1]*6, 25, (2, 2, 2))
    key = ('PG' if sup == 0 else 'sup%d' % sup, 'K4fiel' if len(tri) == 4 and all(len(b) == 3 for b in tri) else 'nofiel', t is not None)
    res[key] += 1
    if t is not None and ej is None: ej = (apex, t, H_A(apex + [t], [1]*7))
print('arreglos al azar h=(1,3,6,6): (PG/superpuestos, fiel a K4, tiene (2,2,2)) ->')
for k, v in sorted(res.items()): print('  ', k, v)
print('ejemplo:', ej)
