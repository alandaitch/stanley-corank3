"""Búsqueda exacta de certificados de filas (regla de apoyo + conteos) y control del lema S.
Uso: python3 p1_search.py NMAX
"""
import sys, itertools, random
from functools import lru_cache
from p1_core import *


def compositions(n, maxpart):
    if n == 0:
        yield ()
        return
    for f in range(1, min(n, maxpart) + 1):
        for r in compositions(n - f, maxpart):
            yield (f,) + r


def search_cert(rows, demand, budget=200000):
    """rows: anchos (no crecientes). demand: dict w->cantidad para w>=2.
    Devuelve lista de filas (tuplas de anchos) o None."""
    if not rows:
        return [] if all(v == 0 for v in demand.values()) else None
    ws = sorted(demand)
    mx = max([w for w in ws if demand[w] > 0], default=1)
    calls = [0]

    @lru_cache(maxsize=None)
    def rec(y, prev_ends, rem):
        calls[0] += 1
        if calls[0] > budget:
            raise TimeoutError
        if y == len(rows):
            return () if all(v == 0 for v in rem) else None
        # poda: área restante
        area = sum(rows[y:])
        need = sum(w * c for w, c in zip(ws, rem))
        if need > area:
            return None
        for comp in compositions(rows[y], mx):
            ends = set(itertools.accumulate(comp))
            if prev_ends is not None and any((e not in prev_ends and e + 1 not in prev_ends) for e in ends):
                continue
            r = list(rem); okc = True
            for w in comp:
                if w >= 2:
                    i = ws.index(w) if w in ws else None
                    if i is None or r[i] == 0:
                        okc = False; break
                    r[i] -= 1
            if not okc:
                continue
            sub = rec(y + 1, frozenset(ends), tuple(r))
            if sub is not None:
                return (comp,) + sub
        return None
    try:
        res = rec(0, None, tuple(demand[w] for w in ws))
    except TimeoutError:
        return 'timeout'
    return None if res is None else [list(c) for c in res]


def lemmaS_test(n, lines, p, order, s):
    rays, ext = profile(n, lines, p)
    rays = [rays[i] for i in order]
    gs = [len(r) for r in rays]
    t = len(gs)
    NA = set([p]).union(*[set(r) for r in rays[:s]])
    lam = [len(L & NA) for L in ext]
    sizes = [len(L) for L in ext]
    # (a) certificado para (N_A,p) con demanda b^A_w = #{L: lambda_L > w}
    rowsA = staircase_rows(gs[:s]) if s >= 2 else []
    mA = max(lam)
    demA = {w: sum(1 for x in lam if x > w) for w in range(2, max(mA, 2) + 1)}
    certA = search_cert(rowsA, demA)
    if certA is None or certA == 'timeout':
        return 'sinA' if certA is None else 'timeoutA'
    # (b) certificado en E(l_s, g_{s+1},...,g_t) con b''
    ls_ = sum(gs[:s])
    rowsL = staircase_rows([ls_] + gs[s:])
    mx = max(sizes)
    demL = {w: sum(1 for x, l in zip(lam, sizes) if max(x, 1) <= w <= l - 1) for w in range(2, mx + 1)}
    certL = search_cert(rowsL, demL)
    if certL is None or certL == 'timeout':
        return 'sinB' if certL is None else 'timeoutB'
    W = sum(gs)
    Gs = W - ls_
    U = marks_from_rows(certL) | {(x + Gs, y) for (x, y) in marks_from_rows(certA)}
    err = full_check(n, lines, p, gs, None, U=U)
    return 'ok' if err is None else 'FALLA ' + err


def main():
    nmax = int(sys.argv[1])
    rng = random.Random(5)
    stats = {}; fails = []
    seen = set()
    for n in range(5, nmax + 1):
        for big in load_catalog(n):
            lines = full_lines(n, big)
            for p in range(n):
                Q = [x for x in range(n) if x != p]
                if not is_rank3(Q, lines):
                    continue
                rays, ext = profile(n, lines, p)
                t = len(rays)
                # firma con la geometría relevante: tamaños y matriz de incidencias rayo-exterior
                key = (tuple(sorted(len(r) for r in rays)), tuple(sorted(len(L) for L in ext)), n, id(big) if n <= 7 else None)
                if key in seen:
                    continue
                seen.add(key)
                for _ in range(2):
                    order = list(range(t)); rng.shuffle(order)
                    s = rng.randint(1, t - 1)
                    r = lemmaS_test(n, lines, p, order, s)
                    tag = r.split(' ')[0]
                    stats[tag] = stats.get(tag, 0) + 1
                    if tag == 'FALLA':
                        fails.append((n, big, p, order, s, r))
    print(stats)
    for f in fails[:10]:
        print(f)


if __name__ == '__main__':
    main()
