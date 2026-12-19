# Valida las familias A, A2 y C construyendo el ideal 3D explicito y comparando con el vector h.
import itertools, random, sys
from base import Geo, check_ideal
from cubrir import *
from arena import find_A2, class_forms

def geo_of(conf):
    k, nh = conf.k, conf.nh
    big = []
    if nh >= 3: big.append(frozenset(range(k, k + nh)))
    for i, l in enumerate(conf.rl):
        big.append(frozenset(l) | {k + conf.host[i]})
    return Geo(k + nh, big)

def stack_cuts(conf, sg, orders, w):
    """Para cada etapa: lista de cortes numericos. orders[s] = lista de anfitriones."""
    W = class_forms(conf, sg)
    res = []
    for s in range(len(sg)):
        acc = 0; cs = []
        for x in orders[s][:-1]:
            acc += ev(W[s][x], w); cs.append(acc)
        res.append(cs)
    return res

def ideal_stack(conf, sg, orders, w, total):
    """Pila a lo largo de y; escalera en (z, x): z < M_s - l, x < l."""
    G = set(); C = 0
    cuts = stack_cuts(conf, sg, orders, w)
    for s, j in enumerate(sg):
        Cs = C + w[j]
        M = total - Cs
        for l in cuts[s]:
            for x in range(l):
                for z in range(M - l):
                    for y in range(C, Cs):
                        G.add((x, y, z))
        C = Cs
    return G

def ideal_C(conf, desc, w):
    _, (p1, p2), sg, om, ch2, ch1 = desc
    k, nh = conf.k, conf.nh
    rest = [q for q in range(k) if q not in (p1, p2)]
    a1, a2 = w[p1], w[p2]
    tot = sum(w)
    m2 = tot - a1 - a2          # m''
    m1 = m2 + a2                # m'
    k0_host = conf.pos(p1, p2)
    k0_pts = [q for q in rest if conf.L[p1][q] == conf.L[p1][p2]]
    rays2 = rays(conf, p2, rest, excl_host=k0_host, excl_pts=k0_pts)
    rays1 = rays(conf, p1, rest, excl_host=k0_host, excl_pts=k0_pts)
    def prefix_sums(rf, chain_masks):
        order = []
        for msk in chain_masks:
            for i in range(len(rf)):
                if msk >> i & 1 and i not in order: order.append(i)
        for i in range(len(rf)):
            if i not in order: order.append(i)
        acc = 0; out = []
        for i in order:
            acc += ev(rf[i], w); out.append(acc)
        return out
    Mt = prefix_sums(rays2, ch2)     # todas son propias: K_0 va ultimo y pesa > 0
    Lr = prefix_sums(rays1, ch1)     # incluye el total de N'' - K_0
    orders = [om] * len(sg)
    Gpp = ideal_stack(conf, sg, orders, w, m2)
    G = set()
    # E_{p1} x [0, a1): (x, y) con x < m' - L_r, y < L_r
    for L_ in Lr:
        for x in range(m1 - L_):
            for y in range(L_):
                for z in range(a1): G.add((x, y, z))
    # [0, a2) x E_{p2}, subido a1 en z: (y, z) con y < M_t, z < m'' - M_t
    for M_ in Mt:
        for y in range(M_):
            for z in range(m2 - M_):
                for x in range(a2): G.add((x, y, z + a1))
    for (x, y, z) in Gpp:
        G.add((x + a2, y, z + a1))
    return G

def verify(conf, desc, w):
    geo = geo_of(conf)
    tot = sum(w)
    hv = geo.hvec(w)
    if desc[0] == "A":
        G = ideal_stack(conf, desc[1], [desc[2]] * conf.k, w, tot)
    elif desc[0] == "A2":
        G = ideal_stack(conf, desc[1], desc[2], w, tot)
    else:
        G = ideal_C(conf, desc, w)
    return check_ideal(G, hv, tot)

if __name__ == "__main__":
    rng = random.Random(11)
    k = int(sys.argv[1]) if len(sys.argv) > 1 else 4
    n = int(sys.argv[2]) if len(sys.argv) > 2 else 60
    rl = rlines_from_triples(k, [])
    nl = len(rl)
    pe = [(i, j) for i in range(nl) for j in range(i + 1, nl) if not (rl[i] & rl[j])]
    cnt = {"A": [0, 0], "C": [0, 0], "A2": [0, 0]}
    for it in range(n):
        rng.shuffle(pe); used = set(); pat = []
        nm = rng.randint(0, 3 if k == 4 else 5)
        for (i, j) in pe:
            if len(pat) == nm: break
            if i in used or j in used: continue
            pat.append((i, j)); used |= {i, j}
        host, nh = hosts_from_groups(nl, pat)
        conf = Conf(k, rl, host, nh)
        w = [rng.randint(1, 3) for _ in range(k)] + [rng.randint(1, 3) for _ in range(nh)]
        for name, fam in (("A", find_A), ("C", find_C), ("A2", lambda c, ww: find_A2(c, ww, max_sigmas=6))):
            r = fam(conf, w)
            if r is None: continue
            desc, cone = r
            ok, msg = verify(conf, desc, w)
            cnt[name][0] += 1
            if not ok:
                cnt[name][1] += 1
                print("FALLA", name, "pat", pat, "w", w, msg, desc)
    print("k", k, "construcciones verificadas [hechas, fallas]:", cnt)
