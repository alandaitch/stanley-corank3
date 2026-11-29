"""Teorema L y HT con b''=b: catálogo, TD con centro y perfiles numéricos (revisor)."""
import random
import sys
from p2_core import *
from p2_num import full_check
from p2_spaces import td_plus_center
from p2_ht import ht_parts, L_ranuras, S_of


def L_case(g, es):
    """g con el rayo libre primero. Devuelve filas o motivo."""
    t = len(g)
    E = sum(g[i] * g[j] for i in range(t) for j in range(i + 1, t))
    b1 = len(es)
    m = max(es) - 1
    if any(gj * b1 < m * E for gj in g[1:]):
        return None, 'sin hipótesis'
    Sw = S_of(es)
    ran = L_ranuras(g, Sw, E, m)
    if ran is None:
        return 'FALLA', 'suma de bases > g_j'
    Sd = {w: Sw.get(w, 0) for w in range(2, m + 2)}
    parts = ht_parts(g, ran, Sd)
    if parts is None:
        return 'FALLA', 'capacidad HT'
    return parts, 'ok'


def run_real(label, m, lines, p, rays, alist, stats):
    es = [len(L) for L in lines if p not in L]
    for free in range(len(rays)):
        rr = [rays[free]] + sorted(rays[:free] + rays[free + 1:], key=len)
        g = [len(L) - 1 for L in rr]
        parts, msg = L_case(g, es)
        if parts is None:
            continue
        stats['L'] = stats.get('L', 0) + 1
        if parts == 'FALLA':
            stats['L MAL'] = stats.get('L MAL', 0) + 1
            print('L MAL', label, g, msg)
            return
        ok, why = support_ok(parts)
        r = verify_rows(m, lines, p, rr, parts, alist)
        if not ok or any(x != 'ok' for x in r):
            stats['L MAL'] = stats.get('L MAL', 0) + 1
            print('L MAL', label, g, ok, r)
        else:
            stats['L ok'] = stats.get('L ok', 0) + 1
        return


if __name__ == '__main__':
    stats = {}
    seen = set()
    cat = load_catalog(10)
    for mm in sorted(cat):
        for big in cat[mm]:
            lines = all_lines(mm, big)
            for p in range(mm):
                if not q_rank3(mm, lines, p):
                    continue
                rays, ext = rays_ext(mm, lines, p)
                key = (tuple(sorted(len(L) for L in rays)), tuple(sorted(len(L) for L in ext)))
                if key in seen:
                    continue
                seen.add(key)
                run_real('cat', mm, lines, p, rays, (1, 2), stats)
    print('catálogo', stats, flush=True)
    rnd = random.Random(3)
    for (k, n, dels) in [(3, 7, 0), (3, 7, 3), (3, 7, 5), (3, 11, 0), (3, 11, 6), (4, 19, 0)]:
        m, big, p = td_plus_center(k, n, rnd.sample(range(k * n), dels))
        lines = all_lines(m, big)
        rays, ext = rays_ext(m, lines, p)
        run_real('TD(%d,%d)-%d' % (k, n, dels), m, lines, p, rays, (1,) if m > 40 else (1, 2), stats)
        print('TD', k, n, dels, stats, flush=True)
    # numéricos
    tot = bad = 0
    for it in range(int(sys.argv[1]) if len(sys.argv) > 1 else 2000):
        t = rnd.randint(3, 5)
        g = [rnd.randint(1, 40)] + [rnd.randint(4, 40) for _ in range(t - 1)]
        E = sum(g[i] * g[j] for i in range(t) for j in range(i + 1, t))
        es = []
        rem = E
        for _ in range(rnd.randint(1, 60)):
            lv = rnd.randint(3, t)
            if lv * (lv - 1) // 2 <= rem:
                es.append(lv)
                rem -= lv * (lv - 1) // 2
        es += [2] * rem
        parts, msg = L_case(g, es)
        if parts is None:
            continue
        tot += 1
        if parts == 'FALLA':
            bad += 1
            print('L MAL num', g, msg)
            continue
        al = (1,) if sum(g) <= 25 else ()
        ok, cok, r, why = full_check(g, es, parts, al)
        if not (ok and cok and all(z == 'ok' for z in r)):
            bad += 1
            print('L MAL num', g, ok, cok, r)
    print('numéricos L', tot, 'mal', bad)
