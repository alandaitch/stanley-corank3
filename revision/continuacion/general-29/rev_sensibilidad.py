"""Control de sensibilidad: sin (C1), ¿falla la identidad del Teorema 2.1 con k=1?"""
import itertools, random, sys
from rev_inflado import PartDFS, clausura, hilb, infl
rng = random.Random(int(sys.argv[1]))
tot = fal = 0
for _ in range(int(sys.argv[2])):
    d = rng.randint(2, 7); B = d + 4
    P = PartDFS(B, rng, rng.choice([0.0, 0.5, 0.9]))
    tri = [m for m in itertools.product(range(d + 1), repeat=3) if sum(m) == d]
    T = rng.sample(tri, rng.randint(1, len(tri)))
    G = clausura(T); G1 = clausura(infl(P, T, 1))
    if all(P.psi(m) in G1 for m in G):
        continue
    tot += 1
    hY = hilb({m for m in G if P.enY(m)}, d + 2)
    pred = [a + b for a, b in zip([0] + hilb(G, d + 1), hY)]
    if hilb(G1, d + 2) != pred:
        fal += 1
print('sin C1:', tot, 'identidad falla en', fal)
