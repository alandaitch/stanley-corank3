# Revision: (a) formula de la fusion de dos pares y anidadas (TP1, seccion 5.1, Lecturas);
# (b) tasa de falla de R2 por regimen de pesos con k=7 (seccion 4: "falla sobre todo con pesos casi iguales").
import random, itertools
from collections import defaultdict
from revision_regla_lib import *
from revision_regla_r2 import probar, pesos_L

# (a)
n = bad = anid = anid_ok = 0
for k in range(4, 12):
    pares = [(s, t) for s in range(1, k + 1) for t in range(s + 1, k + 1)]
    for p, q in itertools.combinations(pares, 2):
        if set(p) & set(q):
            continue
        (s1, t1), (s2, t2) = (p, q) if p[1] < q[1] else (q, p)   # t1 < t2
        grupos = [[p, q]] + [[x] for x in pares if x not in (p, q)]
        inst = nueva(k, [1] * k, grupos, [1] * len(grupos), [1])
        formula = (s2 - s1 > t2 - t1)
        n += 1
        bad += (tp1(inst) != formula)
        if s1 < s2 < t2 < t1 or s2 < s1 < t1 < t2:
            pass
        # anidada: un par dentro del otro (s < s' < t' < t)
        if (min(p) < min(q) and max(q) < max(p)) or (min(q) < min(p) and max(p) < max(q)):
            anid += 1
            anid_ok += tp1(inst)
print('(a) pares de pares disjuntos probados (k=4..11):', n, '; discrepancias con la formula s2-s1 > t2-t1:', bad,
      '; anidados:', anid, ' de los cuales cumplen TP1:', anid_ok)

# (b)
rng = random.Random(7)
k = 7
est = defaultdict(lambda: [0, 0])
N = 6000
for i in range(N):
    grupos, host = grupos_azar(k, rng, rng.choice([0.6, 0.9, 0.97]), rng.choice([0.5, 1.0]))
    grupos = [[(s - 1, t - 1) for (s, t) in g] for g in grupos]
    reg = i % 4
    if reg == 0:
        v = [rng.randint(1, 9) for _ in range(k)]; nom = 'enteros 1..9'
    elif reg == 1:
        v = [rng.randint(1, 40) for _ in range(k)]; nom = 'enteros 1..40'
    elif reg == 2:
        v = [20 + rng.randint(0, 3) for _ in range(k)]; nom = 'casi iguales 20..23'
    else:
        v = [rng.choice([3, 7, 30]) for _ in range(k)]; nom = 'tres valores 3,7,30'
    pg, libres = pesos_L(rng, host, min(v))
    r = probar(dict(grupos=grupos, pg=pg, libres=libres), v, k)
    est[nom][0] += 1
    est[nom][1] += (r is None)
for nom, (t, f) in sorted(est.items()):
    print('(b) k=7 patrones densos, regimen %s: instancias %d, sin construccion de R2 (r_1 cualquiera): %d (%.1f%%)' % (nom, t, f, 100.0 * f / t))
