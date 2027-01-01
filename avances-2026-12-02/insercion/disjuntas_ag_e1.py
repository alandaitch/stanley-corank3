# Experimento 1: insertar la cuádrupla 2 sobre una fila de (cuádrupla 1 + privados).
# Tres puntos con INS en su rango; el cuarto con INS, y la posición A tratada de tres maneras.
import random, itertools, sys
from disjuntas_ag_lib import config, check_sym, ins

def g1_row(Q, a, pos):
    # Núcleo de G1: q el más pesado, p su pareja, a(r) >= a(s).
    p0, q0, r0, s0 = Q
    pairs = [(p0, q0), (r0, s0)]
    q = max(Q, key=lambda x: a[x])
    pq = [pr for pr in pairs if q in pr][0]
    p = pq[0] if pq[1] == q else pq[1]
    other = [pr for pr in pairs if q not in pr][0]
    r, s = sorted(other, key=lambda x: -a[x])
    sig = [p, q, r, s]
    om = [pos(p, s), pos(q, s), pos(p, q), pos(q, r), pos(p, r)]
    return sig, om

def rank_slot(sigma, e, a):
    # j = cantidad de puntos antes de e: r_1 y los r_i (i>=2) con peso >= a(e)
    j = 1
    while j < len(sigma) and a[sigma[j]] >= a[e]:
        j += 1
    return j

def ins_last(sigma, omega, pos, e, j, mode, Apos=None):
    n = len(sigma)
    B = [pos(e, sigma[i]) for i in range(j)]
    before = {}
    if j < n:
        rj = sigma[j - 1]
        for t in range(j, n):
            before[pos(rj, sigma[t])] = pos(e, sigma[t])
    old = set(omega)
    if mode == 'leave':
        B = [u for u in B if u not in old]
        before = {k: v for k, v in before.items() if v not in old}
        base = omega
    else:
        base = omega
    moved = set(B) | set(before.values())
    new = list(B)
    for u in base:
        if u in before:
            new.append(before[u])
        if mode == 'leave' or u not in moved:
            new.append(u)
    assert len(new) == len(set(new))
    return sigma[:j] + [e] + sigma[j:], new

def run(trials, k, seed=1):
    rng = random.Random(seed)
    stats = {}
    for _ in range(trials):
        pts, pos = config(2, k)
        a = {x: rng.random() for x in pts}
        Q1, Q2 = pts[:4], pts[4:8]
        sig, om = g1_row(Q1, a, pos)
        privs = pts[8:]
        rng.shuffle(privs)
        for e in privs:
            sig, om = ins(sig, om, pos, e, rank_slot(sig, e, a))
        assert check_sym(sig, om, pos) is None
        # etiqueta de la cuádrupla 2 por pesos: orden decreciente dentro de Q2
        ordQ = sorted(Q2, key=lambda x: -a[x])
        for perm in itertools.permutations(range(4)):
            seq = [ordQ[i] for i in perm]
            s2, o2 = sig, om
            for e in seq[:3]:
                s2, o2 = ins(s2, o2, pos, e, rank_slot(s2, e, a))
            e = seq[3]
            for mode in ('leave', 'move'):
                s3, o3 = ins_last(s2, o2, pos, e, rank_slot(s2, e, a), mode)
                ok = check_sym(s3, o3, pos) is None
                # tipo: rango del último dentro de Q2, y si su pareja es más pesada
                partner = {4: 5, 5: 4, 6: 7, 7: 6}[e]
                key = (perm, mode)
                stats.setdefault(key, [0, 0])
                stats[key][0] += ok
                stats[key][1] += 1
    return stats

if __name__ == '__main__':
    k = int(sys.argv[1]) if len(sys.argv) > 1 else 0
    st = run(int(sys.argv[2]) if len(sys.argv) > 2 else 100, k)
    for key in sorted(st, key=lambda x: -st[x][0]):
        print(key, st[key])
