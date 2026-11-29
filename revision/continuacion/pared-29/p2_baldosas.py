"""Teorema R (baldosas): enumeración de embaldosados de E, control de (M), (S), ideal y pila (revisor).

Para cada perfil chico y cada orden de rayos, enumera embaldosados de E por rectángulos (con tope).
Si la suma de contenidos coincide con sum c_l [l], controla:
 (S), (M), ideal del lema 0 contra h, y la pila de pisos E_s = {x : |x|+d(x) <= W-2-s}:
 cada E_s es la escalera de una composición de W-s con >=2 partes, ventanas 1, primer piso dentro de E
 con ventana 1 respecto de (g_1..g_t), e ideal de la pila contra h.
"""
import itertools
import sys
from p2_core import *


def tilings(cells, cap):
    cells = set(cells)
    order = sorted(cells, key=lambda c: (c[1], c[0]))
    res = []
    covered = set()
    tiles = []

    def rec():
        if len(res) >= cap:
            return
        first = None
        for c in order:
            if c not in covered:
                first = c
                break
        if first is None:
            res.append(list(tiles))
            return
        x0, y0 = first
        # rectángulos con esquina inferior izquierda en first
        maxw = 0
        while (x0 + maxw, y0) in cells and (x0 + maxw, y0) not in covered:
            maxw += 1
        for w in range(1, maxw + 1):
            hh = 0
            while all((x0 + i, y0 + hh) in cells and (x0 + i, y0 + hh) not in covered for i in range(w)):
                hh += 1
            for h in range(1, hh + 1):
                T = [(x0 + i, y0 + j) for i in range(w) for j in range(h)]
                for c in T:
                    covered.add(c)
                tiles.append((x0, y0, w, h))
                rec()
                tiles.pop()
                for c in T:
                    covered.discard(c)
    rec()
    return res


def content(tiles):
    cont = {}
    for (_, _, a, b_) in tiles:
        b = min(a, b_)
        d = abs(a - b_)
        if b >= 2:
            cont[b] = cont.get(b, 0) + (1 - d)
        cont[b + 1] = cont.get(b + 1, 0) + (d + 1)
    return {k: v for k, v in cont.items() if v != 0}


def marks_of(tiles):
    U = set()
    for (x0, y0, a, b) in tiles:
        for i in range(a):
            U.add((x0 + i, y0 + b - 1))
        for j in range(b):
            U.add((x0 + a - 1, y0 + j))
    return U


def comp_cuts(g):
    l = list(itertools.accumulate(g))
    return l[:-1]


def staircase_cells(pi):
    rows = staircase(list(pi))
    return {(x, y) for y in range(len(rows)) for x in range(rows[y])}


def check_stack(g, U, rows, W, ext_sizes, hv_fun):
    cells = {(x, y) for y in range(len(rows)) for x in range(rows[y])}
    corners = {(x, y) for (x, y) in cells if (x + 1, y) not in cells and (x, y + 1) not in cells}
    if not corners <= U:
        return 'faltan esquinas'
    # (S)
    for (x, y) in U:
        if (x, y) in corners:
            continue
        if (x + 1, y) not in U and (x, y + 1) not in U:
            return '(S) falla en %s' % ((x, y),)
    d = {}
    for c in cells:
        d[c] = min(u[0] + u[1] - c[0] - c[1] for u in U if u[0] >= c[0] and u[1] >= c[1])
    # (M)
    for v in range(0, max(ext_sizes) + 2):
        lhs = sum(1 for c in cells if d[c] == v)
        rhs = sum(max(l - 1 - v, 0) for l in ext_sizes)
        if lhs != rhs:
            return '(M) falla v=%d' % v
    # pisos
    floors = []
    s = 1
    prev_cuts = comp_cuts(g)
    while True:
        Es = {c for c in cells if c[0] + c[1] + d[c] <= W - 2 - s}
        if not Es:
            break
        Ws = W - s
        cor = sorted((x, y) for (x, y) in Es if (x + 1, y) not in Es and (x, y + 1) not in Es)
        if any(x + y != W - 2 - s for (x, y) in cor):
            return 'piso %d: esquina fuera de la antidiagonal' % s
        cuts = sorted(y + 1 for (x, y) in cor)
        pi = [b - a for a, b in zip([0] + cuts, cuts + [Ws])]
        if len(pi) < 2 or min(pi) < 1:
            return 'piso %d: composición mala' % s
        if staircase_cells(pi) != Es:
            return 'piso %d: no es escalera' % s
        for lc in cuts:
            if not any(lc <= l0 <= lc + 1 for l0 in prev_cuts):
                return 'piso %d: ventana' % s
        prev_cuts = cuts
        floors.append((1, pi))
        s += 1
    out = []
    for a in (1, 2):
        G = stack_ideal([(a, list(g))] + floors, W + a)
        out.append(check_ideal(G, hv_fun(a)))
    if any(o != 'ok' for o in out):
        return 'ideal de la pila: %s' % out
    return 'ok'


def main(maxm, cap, minm=0, tlim=1e9):
    import time
    t0 = time.time()
    cat = load_catalog(maxm)
    seen = set()
    stats = {}
    for mm in sorted(cat):
        if mm < minm:
            continue
        for big in cat[mm]:
            if time.time() - t0 > tlim:
                print('tope de tiempo', flush=True)
                break
            lines = all_lines(mm, big)
            for p in range(mm):
                if not q_rank3(mm, lines, p):
                    continue
                rays, ext = rays_ext(mm, lines, p)
                es = sorted(len(L) for L in ext)
                key = (tuple(sorted(len(L) for L in rays)), tuple(es))
                if key in seen:
                    continue
                seen.add(key)
                c = {}
                for v in es:
                    c[v] = c.get(v, 0) + 1
                target = {k: v for k, v in c.items()}
                done_orders = set()
                found = 0
                for perm in itertools.permutations(rays):
                    g = tuple(len(L) - 1 for L in perm)
                    if g in done_orders:
                        continue
                    done_orders.add(g)
                    if len(done_orders) > 6:
                        break
                    W = sum(g)
                    rows = staircase(list(g))
                    cells = [(x, y) for y in range(len(rows)) for x in range(rows[y])]
                    for T in tilings(cells, cap):
                        if content(T) != target:
                            continue
                        found += 1
                        U = marks_of(T)
                        def hv(a, perm=perm):
                            w = [1] * mm
                            w[p] = a
                            return hvec_dual(mm, lines, w)
                        r = check_stack(list(g), U, rows, W, es, hv)
                        # ideal del lema 0 también
                        r0 = verify_rows_marks(mm, lines, p, list(g), U)
                        k = (r, r0)
                        stats[k] = stats.get(k, 0) + 1
                        if r != 'ok' or r0 != 'ok':
                            print('R MAL', key, g, T, r, r0, flush=True)
                        if found >= 20:
                            break
                    if found >= 20:
                        break
        print(mm, stats, flush=True)


def verify_rows_marks(m, lines, p, g, U):
    W = sum(g)
    rows = staircase(g)
    for a in (1, 3):
        G, _ = ideal_from_marks(rows, U, W, a)
        w = [1] * m
        w[p] = a
        r = check_ideal(G, hvec_dual(m, lines, w))
        if r != 'ok':
            return r
    return 'ok'


if __name__ == '__main__':
    a = sys.argv
    main(int(a[1]), int(a[2]), int(a[3]) if len(a) > 3 else 0, float(a[4]) if len(a) > 4 else 1e9)
