"""Teorema C en espacios grandes con exteriores de hasta 6 puntos (revisor).
TD(k,7)+centro con borrados y AG(2,5), PG(2,5) con un punto; x al azar; franjas por voraz.
"""
import random
import sys
from p2_core import *
from p2_spaces import td_plus_center, ag2, pg2, restrict
from p2_cintas import theorem_C_hyp, check_profile, rho


def greedy_franjas(g, x, c, rnd):
    t = len(g)
    l = [0]
    for v in g:
        l.append(l[-1] + v)
    maxa = max(c)
    need = {}
    for a in range(2, maxa + 1):
        xa = 0 if a == 2 else x.get(a, 0)
        ya = c.get(a + 1, 0) - x.get(a + 1, 0)
        need[a] = rho(a, xa, ya)
    nfr = {}
    towers = list(range(2, t + 1))
    rnd.shuffle(towers)
    for j in towers:
        cap = g[j - 1]
        hj = l[j - 1]
        while True:
            cand = [a for a in need if need[a] > 0 and a <= cap]
            if not cand:
                break
            a = max(cand, key=lambda a: (need[a] * a, a)) if rnd.random() < 0.7 else rnd.choice(cand)
            nfr[(a, j)] = nfr.get((a, j), 0) + 1
            need[a] -= hj
            cap -= a
    return nfr


def spaces(rnd):
    out = []
    for k in (4, 5, 6):
        for nd in (0, 2, 4, 7, 10):
            for s in range(2):
                dele = rnd.sample(range(k * 7), nd)
                m, big, p = td_plus_center(k, 7, dele)
                out.append(('TD(%d,7)-%d' % (k, nd), m, big, p))
    m, L = ag2(5)
    for nd in (0, 3, 6):
        keep = sorted(rnd.sample(range(m), m - nd))
        m2, big = restrict(m, L, keep)
        out.append(('AG5-%d' % nd, m2, big, 0))
    m, L = pg2(5)
    for nd in (0, 3, 6):
        keep = sorted(rnd.sample(range(m), m - nd))
        m2, big = restrict(m, L, keep)
        out.append(('PG5-%d' % nd, m2, big, 0))
    return out


if __name__ == '__main__':
    rnd = random.Random(int(sys.argv[1]) if len(sys.argv) > 1 else 3)
    tot = bad = 0
    stat = {}
    for name, m, big, p in spaces(rnd):
        lines = all_lines(m, big)
        if not q_rank3(m, lines, p):
            continue
        rays, ext = rays_ext(m, lines, p)
        es = [len(L) for L in ext]
        c = {}
        for v in es:
            c[v] = c.get(v, 0) + 1
        found = 0
        for trial in range(60):
            rr = rays[:]
            rnd.shuffle(rr)
            if trial % 2 == 0:
                rr.sort(key=len)
            g = [len(L) - 1 for L in rr]
            x = {lv: rnd.randint(0, c.get(lv, 0)) for lv in range(3, max(es) + 1)}
            if trial % 3 == 0:
                x = {lv: c.get(lv, 0) for lv in range(3, max(es) + 1)}
            nfr = greedy_franjas(g, x, c, rnd)
            if not theorem_C_hyp(g, nfr, x, c):
                continue
            found += 1
            tot += 1
            for (a, j) in nfr:
                n = (0 if a == 2 else x.get(a, 0)) + c.get(a + 1, 0) - x.get(a + 1, 0)
                stat[(a, n % 2)] = stat.get((a, n % 2), 0) + 1
            out = check_profile(m, lines, p, rr, nfr, x, c, alist=(1,))
            if isinstance(out, list) or any(not (v[0] and v[1] and all(z == 'ok' for z in v[2])) for v in out.values()):
                bad += 1
                print('MAL', name, g, nfr, x, out, flush=True)
            if found >= 4:
                break
        print(name, 'W', m - 1, 'ext', sorted(c.items()), 'casos', found, flush=True)
    print('total', tot, 'mal', bad)
    print('franjas por (ancho, paridad de n):', sorted(stat.items()))
