"""E3 y Q en espacios grandes: TD(3,n) y TD(4,n) con centro y borrados al azar (revisor)."""
import random
import sys
from p2_core import *
from p2_spaces import td_plus_center
from p2_e3q import e3_parts, q_parts


def run(k, n, ndel, seed, alist):
    rnd = random.Random(seed)
    m0 = k * n
    dele = rnd.sample(range(m0), ndel)
    m, big, p = td_plus_center(k, n, dele)
    lines = all_lines(m, big)
    if not q_rank3(m, lines, p):
        return None
    rays, ext = rays_ext(m, lines, p)
    rays = sorted(rays, key=len)
    g = [len(L) - 1 for L in rays]
    es = [len(L) for L in ext]
    c3, c4 = es.count(3), es.count(4)
    t = len(g)
    res = {}
    if max(es) <= 3:
        for mode in (0, 1):
            parts, left = e3_parts(g, c3, mode)
            res['E3.%d' % mode] = verify_rows(m, lines, p, rays, parts, alist) if not left else ['sin lugar']
    if max(es) == 4:
        cap = sum((g[j - 1] // 3) * sum(g[:j - 1]) for j in range(2, t + 1))
        if g[-1] >= 3 and c4 <= cap:
            parts, msg = q_parts(g, c3, c4)
            res['Q'] = verify_rows(m, lines, p, rays, parts, alist) if parts else [msg]
        else:
            res['Q'] = ['sin hipótesis']
        if t == 4 and g[-1] >= 3 and not (c4 <= g[0] * g[1] <= cap):
            res['Q4'] = ['FALLA cadena']
    return g, (c3, c4), res


if __name__ == '__main__':
    tot = 0
    bad = 0
    for (k, n) in [(3, 3), (3, 5), (3, 7), (4, 3), (4, 5), (4, 7)]:
        for ndel in range(0, k * n - 2 * n + 1, max(1, n // 2)):
            for seed in range(3):
                r = run(k, n, ndel, seed, (1, 2))
                if r is None:
                    continue
                g, cc, res = r
                for key, v in res.items():
                    if v == ['sin hipótesis']:
                        continue
                    tot += 1
                    if any(x != 'ok' for x in v):
                        bad += 1
                        print('MAL', k, n, ndel, seed, g, cc, key, v)
                print(k, n, ndel, seed, g, cc, {a: b[0] for a, b in res.items()}, flush=True)
    print('total', tot, 'mal', bad)
