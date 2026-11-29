"""Control de la observacion de dualidad: {p,q,r} bloque <=> apices sobre recta tropical min, uno por rayo."""
import random, itertools
from trop import analyze, is_PG
def on_min_one_per_ray(c3):
    # existe v con c = v + t e_j, t>0, j distintos. En (x,y,0): e1=(1,0), e2=(0,1), e3=(-1,-1).
    for perm in itertools.permutations(range(3)):
        P = {perm[k]: c3[k] for k in range(3)}  # P[j] = apice en el rayo j
        v = (P[1][0], P[0][1])  # rayo e1 fija y=v_y, rayo e2 fija x=v_x
        t1 = P[0][0] - v[0]; t2 = P[1][1] - v[1]
        d = (v[0] - P[2][0], v[1] - P[2][1])
        if P[0][1] == v[1] and P[1][0] == v[0] and t1 > 0 and t2 > 0 and d[0] == d[1] and d[0] > 0:
            return True
    return False
random.seed(11); bad = 0; tot = 0
while tot < 1500:
    m = random.randint(4, 7)
    ap = [(random.randint(-4, 4), random.randint(-4, 4)) for _ in range(m)]
    if len(set(ap)) < m or not is_PG(ap): continue
    tot += 1
    R = analyze(ap, [1]*m)
    B3 = set(B for B in R['blocks'] if len(B) == 3)
    for T in itertools.combinations(range(m), 3):
        if (frozenset(T) in B3) != on_min_one_per_ray([ap[i] for i in T]): bad += 1
print('arreglos', tot, 'discrepancias', bad)
