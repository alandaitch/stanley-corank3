# Version numpy de la solucion simbolica por camara (para k = 6).
import itertools, random, sys
import numpy as np
from fichas import line_of, hosts_from_groups, bits
from fichas2 import rlines_from_triples

def solve_symbolic_np(k, rlines, host, nh, sg):
    L = [[line_of(rlines, p, q) if p != q else -1 for q in range(k)] for p in range(k)]
    B, levels = bits(nh)
    good = np.ones(1 << nh, dtype=bool)
    for s in range(k - 1):
        delta = np.zeros((nh, k), dtype=np.int64)
        for t in range(s + 1, k):
            delta[host[L[sg[s]][sg[t]]], t] += 1
        for t in range(s + 2, k):
            delta[host[L[sg[s + 1]][sg[t]]], t] -= 1
        C = B @ delta            # (2^nh x k) coeficientes de D_s(P)
        pre = np.cumsum(C[:, 1:], axis=1)
        good &= (C[:, 0] == 0) & (pre >= 0).all(axis=1)
        U = -C
        U[:, s + 1] += 1
        pre2 = np.cumsum(U[:, 1:], axis=1)
        good &= (pre2 >= 0).all(axis=1)
    reach = np.zeros(1 << nh, dtype=bool)
    reach[0] = True
    for l in range(1, nh + 1):
        ml = levels[l]
        r = np.zeros(len(ml), dtype=bool)
        for x in range(nh):
            has = ((ml >> x) & 1) == 1
            r |= has & reach[ml ^ (1 << x)]
        reach[ml] = good[ml] & r
    full = (1 << nh) - 1
    if not reach[full]:
        return None
    order = []
    cur = full
    while cur:
        for x in range(nh):
            if (cur >> x) & 1 and reach[cur ^ (1 << x)]:
                order.append(x); cur ^= 1 << x; break
    return order[::-1]

if __name__ == "__main__":
    k = int(sys.argv[1]); nm = int(sys.argv[2]); ns = int(sys.argv[3])
    rng = random.Random(5)
    rl = rlines_from_triples(k, [])
    E = [tuple(sorted(l)) for l in rl]
    n = len(rl)
    pe = [(i, j) for i in range(n) for j in range(i + 1, n) if not (rl[i] & rl[j])]
    fails = 0; tot = 0
    for it in range(ns):
        # patron aleatorio con nm fusiones (pares de aristas disjuntas, sin repetir aristas)
        while True:
            rng.shuffle(pe)
            used = set(); pat = []
            for (i, j) in pe:
                if i in used or j in used: continue
                pat.append((i, j)); used |= {i, j}
                if len(pat) == nm: break
            if len(pat) == nm: break
        host, nh = hosts_from_groups(n, pat)
        perm = list(range(k)); rng.shuffle(perm)
        ok = False
        for f in range(k):
            sg = tuple([f] + [p for p in perm if p != f])
            if solve_symbolic_np(k, rl, host, nh, sg) is not None:
                ok = True; break
        tot += 1
        if not ok:
            fails += 1
            print("SIN SOLUCION simbolica: fusiones", [(E[i], E[j]) for i, j in pat], "orden", perm)
            sys.stdout.flush()
    print("k", k, "fusiones", nm, "casos", tot, "sin solucion simbolica", fails)
