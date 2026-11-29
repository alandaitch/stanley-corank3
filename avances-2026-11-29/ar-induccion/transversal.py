# Tarea 2: problema de la transversal. Caso clave: arreglos con h = (1,3,6,6) y lambda = (2,2,2).
import os, json, random, sys, time, collections
from base import *

def transversales(apex, w, R):
    """Todas las particiones de cruce que se logran con apice de L en [-R,R]^2."""
    out = collections.defaultdict(list)
    for x in range(-R, R + 1):
        for y in range(-R, R + 1):
            cL = (x, y, 0)
            if not all(gp(cL, c) for c in apex): continue
            out[tuple(crossing_masses(apex, w, cL))].append(cL)
    return out

random.seed(int(sys.argv[1]) if len(sys.argv) > 1 else 1)
T0 = time.time()
objetivo = [1, 3, 6, 6]
arrs = []
for fn in ['especiales.jsonl', 'fijo.jsonl']:
    for ln in open(os.path.join(REAL, fn)):
        d = json.loads(ln)
        if d['nombre'] == 'cuadrilatero w=1':
            arrs.append(('hallado ' + fn, [(x, y, 0) for x, y, _ in d['arreglo']], [1] * 6))
# arreglos al azar con la misma funcion de Hilbert (6 rectas de peso 1, grilla chica)
tries = 0
while time.time() - T0 < 50 and len(arrs) < 60:
    tries += 1
    apex = list({(random.randint(-5, 5), random.randint(-5, 5), 0) for _ in range(6)})
    if len(apex) < 6: continue
    if H_A(apex, [1] * 6) == objetivo: arrs.append(('azar', apex, [1] * 6))
print("intentos al azar:", tries, "arreglos con h=(1,3,6,6):", len(arrs))
cnt = collections.Counter()
ej = {}
for nom, apex, w in arrs:
    tv = transversales(apex, w, 25)
    for lam in tv:
        cnt[lam] += 1
        ej.setdefault(lam, (nom, apex, tv[lam][0]))
print("particiones lambda logradas (cantidad de arreglos):")
for lam, c in sorted(cnt.items()): print("  ", lam, c)
for lam in [(2, 2, 2)]:
    print("lambda", lam, "->", ej.get(lam))
    if lam in ej:
        nom, apex, cL = ej[lam]
        print("   H(A+L) =", H_A(apex + [cL], [1] * 7), "objetivo Fano (1,3,6,10,8)")
print("segundos:", round(time.time() - T0, 1))
