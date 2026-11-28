# Autocontrol del núcleo: conteo por rectas = definición; TD válidos.
import random, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rev_nucleo import *
rng = random.Random(5)
n_ok = 0
for it in range(400):
    q = rng.choice([2, 3, 5])
    P, L = pg(q)
    S = rng.sample(P, rng.randint(3, min(9, len(P))))
    Ls = restrict(S, L)
    if not is_rank3(S, Ls):
        continue
    w = {p: rng.choice([1, 1, 2, 3]) for p in S}
    a, b = hvec_count(w, Ls), hvec_brute(w, Ls)
    assert a == b, (S, w, a, b)
    n_ok += 1
print("conteo = definición en", n_ok, "geometrías")
for q in (2, 3, 4, 5, 7, 8, 9, 11):
    for t in range(2, q + 1):
        pts, lines, c = td_affine(t, q)
        check_space(pts, lines)
        assert sum(1 for l in lines if c not in l) == q * q and all(len(l) == t for l in lines if c not in l)
for q in (2, 3, 5, 7, 11):
    pts, lines, c = td_projective(q); check_space(pts, lines)
for g in range(2, 10):
    sq = random_latin(g, rng)
    pts, lines, c = td_from_mols([sq], g); check_space(pts, lines)
print("TD afines, proyectivos y latinos: espacios lineales válidos")
