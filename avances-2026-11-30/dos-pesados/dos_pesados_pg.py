import sys, random, itertools
from collections import Counter
from dos_pesados import tablero_dos, corre
sys.path.insert(0, '../punto-arriba')
from caza_pg import pg_puntos, rectas_de
q = int(sys.argv[1]); M = int(sys.argv[2]); NT = int(sys.argv[3])
rng = random.Random(q * 31 + M)
P = pg_puntos(q); cnt = Counter()
for t in range(NT):
    sub = P if M >= len(P) else rng.sample(P, M)
    m = len(sub); L = rectas_de(sub, q)
    largas = [R for R in L if len(R) >= 3]
    for R in rng.sample(largas, min(6, len(largas))):
        for v1, v2 in list(itertools.combinations(R, 2))[:3]:
            k, u0, holes, nu, L0 = tablero_dos(m, L, v1, v2)
            if k < 1: continue
            ok, razon = corre(k, u0, holes, nu)
            cnt['ok' if ok else 'falla:' + razon] += 1
            if not ok: print('FALLA', q, M, len(L0), razon, flush=True)
print('q', q, 'M', M, dict(cnt), flush=True)
