# Experimento 2: como e1, pero la posición A se prueba en todos los lugares posibles.
import random, itertools, sys
from disjuntas_ag_lib import config, check_sym, ins
from disjuntas_ag_e1 import g1_row, rank_slot, ins_last

def qtype(Q2, a):
    o = sorted(Q2, key=lambda x: -a[x])
    partner = {4: 5, 5: 4, 6: 7, 7: 6}
    return o.index(partner[o[0]])  # 1,2,3: rango de la pareja del más pesado

def run(trials, k, seed=2):
    rng = random.Random(seed)
    stats = {}
    for _ in range(trials):
        pts, pos = config(2, k)
        a = {x: rng.random() for x in pts}
        Q1, Q2 = pts[:4], pts[4:8]
        sig, om = g1_row(Q1, a, pos)
        privs = pts[8:]
        for e in privs:
            sig, om = ins(sig, om, pos, e, rank_slot(sig, e, a))
        ordQ = sorted(Q2, key=lambda x: -a[x])
        ty = qtype(Q2, a)
        for perm in itertools.permutations(range(4)):
            seq = [ordQ[i] for i in perm]
            s2, o2 = sig, om
            for e in seq[:3]:
                s2, o2 = ins(s2, o2, pos, e, rank_slot(s2, e, a))
            e = seq[3]
            s3, o3 = ins_last(s2, o2, pos, e, rank_slot(s2, e, a), 'move')
            A = ('A', 1)
            base = [u for u in o3 if u != A]
            good = []
            for i in range(len(base) + 1):
                if check_sym(s3, base[:i] + [A] + base[i:], pos) is None:
                    good.append(i)
            key = (ty, perm)
            stats.setdefault(key, [0, 0])
            stats[key][0] += bool(good)
            stats[key][1] += 1
    return stats

if __name__ == '__main__':
    k = int(sys.argv[1]); T = int(sys.argv[2])
    st = run(T, k)
    for ty in (1, 2, 3):
        print('tipo', ty, [(p, v) for (t, p), v in sorted(st.items()) if t == ty and v[0] == v[1]])
