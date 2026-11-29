"""E3, Q y Q4 en subconjuntos de PG(2,3) y de AG(2,5) con puntos del infinito (revisor)."""
import itertools
import random
from p2_core import *
from p2_spaces import pg2, ag2, restrict
from p2_e3q import e3_parts, q_parts

seen = set()
tot = bad = 0
rnd = random.Random(7)
sources = [pg2(3), ag2(5, ()), ag2(5, (0, 1, 2))]
for (M, L) in sources:
    for trial in range(400):
        keep = sorted(rnd.sample(range(M), rnd.randint(max(6, M - 9), M)))
        m, big = restrict(M, L, keep)
        lines = all_lines(m, big)
        for p in range(m):
            if not q_rank3(m, lines, p):
                continue
            rays, ext = rays_ext(m, lines, p)
            rays = sorted(rays, key=len)
            g = [len(x) - 1 for x in rays]
            es = sorted(len(x) for x in ext)
            key = (tuple(g), tuple(es))
            if key in seen:
                continue
            seen.add(key)
            c3, c4 = es.count(3), es.count(4)
            t = len(g)
            if max(es) <= 3:
                for mode in (0, 1):
                    parts, left = e3_parts(g, c3, mode)
                    r = verify_rows(m, lines, p, rays, parts, (1, 2)) if not left else ['sin lugar']
                    tot += 1
                    if any(x != 'ok' for x in r):
                        bad += 1
                        print('MAL E3', key, r)
            if max(es) == 4:
                cap = sum((g[j - 1] // 3) * sum(g[:j - 1]) for j in range(2, t + 1))
                if g[-1] >= 3 and c4 <= cap:
                    parts, msg = q_parts(g, c3, c4)
                    r = verify_rows(m, lines, p, rays, parts, (1, 2)) if parts else [msg]
                    tot += 1
                    if any(x != 'ok' for x in r):
                        bad += 1
                        print('MAL Q', key, r)
            if t == 4 and g[-1] >= 3:
                cap = sum((g[j - 1] // 3) * sum(g[:j - 1]) for j in range(2, t + 1))
                if not (c4 <= g[0] * g[1] <= cap):
                    bad += 1
                    print('MAL Q4', key)
print('perfiles', len(seen), 'controles', tot, 'mal', bad)
