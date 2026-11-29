"""Corolarios C1 y C2: parámetros según sus pruebas, construcción con el teorema C y control (revisor)."""
import itertools
import random
import sys
from p2_core import *
from p2_spaces import pg2, ag2, td_plus_center, restrict
from p2_cintas import theorem_C_hyp, check_profile, rho


def reps(gj, parts):
    """todas las representaciones de gj como combinación de 'parts' (tupla de anchos)."""
    out = []
    def rec(i, rem, cur):
        if i == len(parts):
            if rem == 0:
                out.append(tuple(cur))
            return
        for k in range(rem // parts[i] + 1):
            rec(i + 1, rem - k * parts[i], cur + [k])
    rec(0, gj, [])
    return out


def try_C1(rays, c, rnd, stats, m, lines, p, label):
    ls = [lv for lv in c if lv >= 2]
    if len(ls) != 1 or ls[0] < 3:
        return
    lv = ls[0]
    cc = c[lv]
    for free in range(len(rays)):
        rr = [rays[free]] + rays[:free] + rays[free + 1:]
        g = [len(L) - 1 for L in rr]
        R = [reps(gj, (lv - 1, lv)) for gj in g[1:]]
        if any(not r for r in R):
            continue
        for _ in range(3):
            ch = [rnd.choice(r) for r in R]
            l = [0]
            for v in g:
                l.append(l[-1] + v)
            nfr = {}
            Lp = Ll = 0
            for j, (al, be) in enumerate(ch, start=2):
                if al:
                    nfr[(lv - 1, j)] = al
                if be:
                    nfr[(lv, j)] = be
                Lp += l[j - 1] * al
                Ll += l[j - 1] * be
            stats['C1'] += 1
            if (2 * Ll) % (lv - 1):
                stats['C1 no divide'] += 1
                print('C1: l-1 no divide a 2L', label, g, ch)
                continue
            x = {lv: 2 * Ll // (lv - 1)}
            if not (0 <= x[lv] <= cc):
                stats['C1 x fuera'] += 1
                print('C1: x fuera de rango', label, g, ch, x)
                continue
            # igualdad afirmada
            ylm1 = cc - x[lv]
            if rho(lv - 1, 0, ylm1) != Lp:
                stats['C1 sin igualdad en cinta %d' % (lv - 1)] += 1
            if not theorem_C_hyp(g, nfr, x, c):
                stats['C1 hipótesis C falla'] += 1
                print('C1: hipótesis de C falla', label, g, ch, x)
                continue
            out = check_profile(m, lines, p, rr, nfr, x, c, alist=(1, 2) if sum(g) <= 30 else (1,))
            if isinstance(out, list) or any(not (v[0] and v[1] and all(z == 'ok' for z in v[2])) for v in out.values()):
                stats['C1 MAL'] += 1
                print('C1 MAL', label, g, ch, out)
            else:
                stats['C1 ok'] += 1
        return


def try_C2(rays, c, rnd, stats, m, lines, p, label):
    ls = sorted(lv for lv in c if c[lv] > 0)
    if not ls or min(ls) < 3 or max(ls) - min(ls) > 1:
        return
    lv = min(ls)
    for free in range(len(rays)):
        rr = [rays[free]] + rays[:free] + rays[free + 1:]
        g = [len(L) - 1 for L in rr]
        R = [reps(gj, (lv - 1, lv, lv + 1)) for gj in g[1:]]
        if any(not r for r in R):
            continue
        for _ in range(4):
            ch = [rnd.choice(r) for r in R]
            l = [0]
            for v in g:
                l.append(l[-1] + v)
            nfr = {}
            Lp = Lpp = 0
            for j, (al, be, ga) in enumerate(ch, start=2):
                for a, k in ((lv - 1, al), (lv, be), (lv + 1, ga)):
                    if k:
                        nfr[(a, j)] = k
                Lp += l[j - 1] * al
                Lpp += l[j - 1] * ga
            if (2 * Lp) % lv or (2 * Lpp) % lv or 2 * Lp // lv > c.get(lv, 0) or 2 * Lpp // lv > c.get(lv + 1, 0):
                continue  # hipótesis de C2 no vale
            stats['C2'] += 1
            ylm1 = 2 * Lp // lv
            x = {lv: c.get(lv, 0) - ylm1, lv + 1: 2 * Lpp // lv}
            if not theorem_C_hyp(g, nfr, x, c):
                stats['C2 hipótesis C falla'] += 1
                print('C2: hipótesis de C falla', label, g, ch, x)
                continue
            out = check_profile(m, lines, p, rr, nfr, x, c, alist=(1, 2) if sum(g) <= 30 else (1,))
            if isinstance(out, list) or any(not (v[0] and v[1] and all(z == 'ok' for z in v[2])) for v in out.values()):
                stats['C2 MAL'] += 1
                print('C2 MAL', label, g, ch, out)
            else:
                stats['C2 ok'] += 1


def sources(maxm):
    cat = load_catalog(maxm)
    for mm in sorted(cat):
        for big in cat[mm]:
            for p in range(mm):
                yield 'cat%d' % mm, mm, big, p
    for q in (2, 3, 5):
        M, L = pg2(q)
        yield 'PG(2,%d)' % q, M, L, 0
        m2, b2 = restrict(M, L, list(range(1, M)))
        # p en una recta por el punto borrado y fuera
        for p in range(min(m2, 8)):
            yield 'PG(2,%d)-pt' % q, m2, b2, p
        M, L = ag2(q)
        yield 'AG(2,%d)' % q, M, L, 0
        M, L = ag2(q, (0,))
        for p in (0, M - 1):
            yield 'AG(2,%d)+inf' % q, M, L, p
        M, L = ag2(q, (0, 1))
        for p in (0, 1, M - 1):
            yield 'AG(2,%d)+2inf' % q, M, L, p
    for (k, n) in ((3, 5), (3, 7), (4, 5), (4, 7), (5, 7)):
        m, big, p = td_plus_center(k, n)
        yield 'TD(%d,%d)' % (k, n), m, big, p


if __name__ == '__main__':
    rnd = random.Random(5)
    from collections import Counter
    stats = Counter()
    seen = set()
    for label, m, big, p in sources(int(sys.argv[1])):
        lines = all_lines(m, big)
        if not q_rank3(m, lines, p):
            continue
        rays, ext = rays_ext(m, lines, p)
        es = [len(L) for L in ext]
        key = (tuple(sorted(len(L) for L in rays)), tuple(sorted(es)))
        if key in seen:
            continue
        seen.add(key)
        c = {}
        for v in es:
            c[v] = c.get(v, 0) + 1
        try_C1(rays, c, rnd, stats, m, lines, p, label)
        try_C2(rays, c, rnd, stats, m, lines, p, label)
    print(dict(stats))
