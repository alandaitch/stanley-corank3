import sys, random
from construye_arriba import prueba
from caza_pg import pg_puntos, rectas_de
from collections import Counter
q = int(sys.argv[1]); M = int(sys.argv[2]); NT = int(sys.argv[3]); pesos = [int(x) for x in sys.argv[4].split(',')]
rng = random.Random(q * 1000 + M)
P = pg_puntos(q)
res = Counter()
for t in range(NT):
    sub = P if M >= len(P) else rng.sample(P, M)
    m = len(sub)
    L = rectas_de(sub, q)
    ps = list(range(m)); rng.shuffle(ps)
    for p in ps[:4]:
        cands = [x for x in L if p not in x and len(x) < m - 1]
        if not cands: continue
        K = max(len(x) for x in cands)
        L0 = [x for x in cands if len(x) == K][0]
        for a_p in pesos:
            res[prueba(m, L, p, L0, a_p)] += 1
print('q', q, 'M', M, dict(res), flush=True)
