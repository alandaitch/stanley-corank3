# Variante: entre todas las construcciones C validas en el punto, elegir la de mayor holgura minima.
import itertools, sys, time, json, math
import numpy as np
import z3
from cubrir import *
from arena import find_A2
import l5_v2

def best_chain(ray_forms, windows, w):
    """Cadena anidada de subconjuntos que maximiza la holgura minima. Devuelve (holgura, mascaras) o None."""
    n = len(ray_forms)
    vals = [ev(v, w) for v in ray_forms]
    sums = np.zeros(1 << n, dtype=np.int64)
    for x in range(n):
        sums[(1 << x):(1 << (x + 1))] = sums[:(1 << x)] + vals[x]
    cand = []
    for (lo, hi) in windows:
        ok = np.nonzero((sums >= lo) & (sums <= hi))[0]
        if len(ok) == 0: return None
        sl = np.minimum(sums[ok] - lo, hi - sums[ok])
        idx = np.argsort(-sl)
        cand.append([(int(sl[i]), int(ok[i])) for i in idx])
    best = [None]
    def rec(i, prev, cur_min, acc):
        if best[0] is not None and cur_min <= best[0][0]: return
        if i == len(cand):
            best[0] = (cur_min, list(acc)); return
        for sl, m in cand[i]:
            if best[0] is not None and min(cur_min, sl) <= best[0][0]: break
            if m & prev == prev:
                acc.append(m); rec(i + 1, m, min(cur_min, sl), acc); acc.pop()
    rec(0, 0, 10 ** 30, [])
    return best[0]

def find_C_best(conf, w):
    k, nh = conf.k, conf.nh
    best = None
    for p1, p2 in itertools.permutations(range(k), 2):
        rest = [q for q in range(k) if q not in (p1, p2)]
        k0_host = conf.pos(p1, p2)
        k0_pts = [q for q in rest if conf.L[p1][q] == conf.L[p1][p2]]
        rays2 = rays(conf, p2, rest, excl_host=k0_host, excl_pts=k0_pts)
        rays1 = rays(conf, p1, rest, excl_host=k0_host, excl_pts=k0_pts)
        for sg in itertools.permutations(rest):
            good, levels = good_sets(conf, sg, w)
            if not good[(1 << nh) - 1]: continue
            for a in range(nh):
                if not good[1 << a]: continue
                for b in range(nh):
                    if a == b: continue
                    sd = stage_data(conf, sg, [a, b])
                    win2 = [(ev(C, w), ev(C, w) + ev(f, w)) for (C, f, u) in sd]
                    win1 = [(ev(C, w), ev(C, w) + ev(u, w)) for (C, f, u) in sd]
                    r2 = best_chain(rays2, win2, w)
                    if r2 is None or (best is not None and r2[0] <= best[0]): continue
                    r1 = best_chain(rays1, win1, w)
                    if r1 is None: continue
                    sc = min(r2[0], r1[0])
                    if best is not None and sc <= best[0]: continue
                    om = chain(nh, good, levels, first=a, last=b)
                    if om is None: continue
                    best = (sc, p1, p2, sg, om, r2[1], r1[1], sd, rays2, rays1)
    if best is None: return None
    sc, p1, p2, sg, om, ch2, ch1, sd, rays2, rays1 = best
    cone = token_cone(conf, sg, om)
    for s, (C, f, u) in enumerate(sd):
        S2 = form(conf)
        for i, v in enumerate(rays2):
            if ch2[s] >> i & 1: S2 = add(S2, v)
        S1 = form(conf)
        for i, v in enumerate(rays1):
            if ch1[s] >> i & 1: S1 = add(S1, v)
        cone += [sub(S2, C), sub(add(C, f), S2), sub(S1, C), sub(add(C, u), S1)]
    return ("C", (p1, p2), sg, om, ch2, ch1), cone

if __name__ == "__main__":
    which = sys.argv[1]; ci = int(sys.argv[2]); cam = int(sys.argv[3]); tmax = float(sys.argv[4])
    from l5_v3 import STRUCT
    k, big = STRUCT[which]
    rl = rlines_from_triples(k, big)
    cls = l5_v2.pattern_classes(k, rl)
    pat = list(cls[ci])
    host, nh = hosts_from_groups(len(rl), pat)
    conf = Conf(k, rl, host, nh)
    G = l5_v2.stabilizer(k, rl, pat)
    reps = l5_v2.chamber_reps(k, G)
    def log(s):
        print(s); sys.stdout.flush()
    order = reps[cam]
    ok, cons = l5_v2.cover_chamber(conf, order, (find_A, find_C_best, find_A2), log, tmax, "ROBUSTO %s_%d camara %d %s" % (which, ci, cam, order))
