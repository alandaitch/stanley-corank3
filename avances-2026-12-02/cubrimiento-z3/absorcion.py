# Control numerico del Lema de absorcion: solucion de (F) para N - e  =>  solucion para N con e al final
# y sus posiciones b_1 < ... < b_{k-1} al principio de omega.
import itertools, random
from fichas import *
from fichas2 import rlines_from_triples

def check_F(k, rl, host, w, sg, om):
    L = [[line_of(rl, p, q) if p != q else -1 for q in range(k)] for p in range(k)]
    for s in range(k - 1):
        D = 0
        for x in om[:-1]:
            for t in range(s + 1, k):
                if host[L[sg[s]][sg[t]]] == x: D += w[sg[t]]
            for t in range(s + 2, k):
                if host[L[sg[s + 1]][sg[t]]] == x: D -= w[sg[t]]
            if D < 0 or D > w[sg[s + 1]]: return False
    return True

rng = random.Random(21)
hechos = 0; fallas = 0; saltos = 0
for it in range(4000):
    k = rng.choice([4, 5, 6])
    rl = rlines_from_triples(k, [])
    n = len(rl)
    e = k - 1
    # fusiones solo entre rectas que no pasan por e
    cand = [(i, j) for i in range(n) for j in range(i + 1, n) if not (rl[i] & rl[j]) and e not in rl[i] and e not in rl[j]]
    rng.shuffle(cand); used = set(); pat = []
    for (i, j) in cand:
        if len(pat) >= rng.randint(0, 2): break
        if i in used or j in used: continue
        pat.append((i, j)); used |= {i, j}
    host, nh = hosts_from_groups(n, pat)
    w = [rng.randint(2, 60) for _ in range(k)]
    w[e] = rng.randint(1, min(w[:e]))          # e es el mas liviano
    # subconfiguracion sin e: mismas rectas entre 0..k-2
    rl2 = rlines_from_triples(k - 1, [])
    idx2 = {l: i for i, l in enumerate(rl2)}
    pat2 = [tuple(idx2[rl[i]] for i in g) for g in pat]
    host2, nh2 = hosts_from_groups(len(rl2), pat2)
    r = solve_tokens(k - 1, rl2, host2, nh2, w[:e])
    if r is None:
        saltos += 1; continue
    sg2, om2 = r
    # traducir anfitriones de la subconfiguracion a los de N
    tr = {}
    for i2, l in enumerate(rl2):
        tr[host2[i2]] = host[rl.index(l)]
    sg = list(sg2) + [e]
    L = [[line_of(rl, p, q) if p != q else -1 for q in range(k)] for p in range(k)]
    bloque = [host[L[sg[s]][e]] for s in range(k - 1)]
    om = bloque + [tr[x] for x in om2]
    assert sorted(om) == list(range(nh))
    hechos += 1
    if not check_F(k, rl, host, w, sg, om):
        fallas += 1; print("FALLA", k, pat, w, sg, om)
print("Lema de absorcion: casos", hechos, "fallas", fallas, "(sin solucion base:", saltos, ")")
