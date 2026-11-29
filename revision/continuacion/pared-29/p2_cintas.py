"""Teorema C (cintas) y corolarios C1, C2: construcción propia y control (revisor).

cintas_parts(g, n, x, c, tower_order) arma las filas según la sección 5.1:
 franjas desde el borde izquierdo de cada torre; cinta a = franjas de ancho a torre por torre;
 lista de filas de abajo hacia arriba: relleno, F (a par, n impar), y_a filas U,
 S_{a-1}..S_{a/2+1} (a par, n impar), luego n medios ciclos (a impar) o n//2 ciclos (a par).
"""
import itertools
import random
import sys
from p2_core import *


def S(a, i):
    return [i, a - i]


def cinta_list(a, xa, ya):
    rows = []
    n = xa + ya
    if a == 2:
        return [[2]] * ya
    if a % 2 == 0 and n % 2 == 1:
        rows.append([a // 2] + [1] * (a // 2))
    rows += [[a]] * ya
    if a % 2 == 0 and n % 2 == 1:
        for i in range(a - 1, a // 2, -1):
            rows.append(S(a, i))
    if a % 2 == 1:
        for _ in range(n):
            for i in range(a - 1, (a + 1) // 2 - 1, -1):
                rows.append(S(a, i))
    else:
        for _ in range(n // 2):
            for i in range(a - 1, 0, -1):
                rows.append(S(a, i))
    return rows


def rho(a, xa, ya):
    if a == 2:
        return ya
    return -(-(xa * (a - 1) + ya * (a + 1)) // 2)


def cintas_parts(g, nfr, x, c, tower_order=None, width_order=None):
    """g: rayos en orden; nfr[(a,j)] franjas; x[l] para l>=3; c[l] exteriores de l puntos."""
    t = len(g)
    W = sum(g)
    l = [0]
    for v in g:
        l.append(l[-1] + v)
    rows = staircase(g)
    # contenido de cada celda: grid[y][col] = (id tramo) ; construimos por columnas de franja
    cellpart = [[None] * w for w in rows]
    franjas = {}  # a -> lista de (col, j)
    for j in range(2, t + 1):
        Gj = W - l[j]
        col = Gj
        widths = sorted([a for (a, jj) in nfr for _ in range(nfr[(a, jj)]) if jj == j], reverse=bool(width_order))
        assert sum(widths) <= g[j - 1]
        for a in widths:
            franjas.setdefault(a, []).append((col, j))
            col += a
    if tower_order == 'rev':
        for a in franjas:
            franjas[a] = franjas[a][::-1]
    maxl = max(c) if c else 2
    for a in franjas:
        xa = 0 if a == 2 else x.get(a, 0)
        ya = c.get(a + 1, 0) - x.get(a + 1, 0)
        lst = cinta_list(a, xa, ya)
        La = sum(l[j - 1] for (col, j) in franjas[a])
        if La < len(lst):
            return None, 'cinta %d corta' % a
        lst = [[1] * a] * (La - len(lst)) + lst
        pos = 0
        for (col, j) in franjas[a]:
            hj = l[j - 1]
            for y in range(hj):
                P = lst[pos]
                pos += 1
                cc = col
                for w in P:
                    for q in range(w):
                        cellpart[y][cc + q] = (cc, w)
                    cc += w
    # contenido sin cinta: también las rectas en cintas sin franjas deben ser 0
    for a in range(2, maxl + 1):
        if a not in franjas:
            xa = 0 if a == 2 else x.get(a, 0)
            ya = c.get(a + 1, 0) - x.get(a + 1, 0)
            if xa + ya > 0 and rho(a, xa, ya) > 0:
                return None, 'cinta %d sin franjas' % a
    parts = []
    for y, w in enumerate(rows):
        P = []
        col = 0
        while col < w:
            if cellpart[y][col] is None:
                P.append(1)
                col += 1
            else:
                st, ww = cellpart[y][col]
                assert st == col
                P.append(ww)
                col += ww
        parts.append(P)
    return parts, 'ok'


def check_profile(m, lines, p, rays, nfr, x, c, alist=(1, 2)):
    g = [len(L) - 1 for L in rays]
    out = {}
    for to in (None, 'rev'):
        for wo in (None, 1):
            parts, msg = cintas_parts(g, nfr, x, c, to, wo)
            if parts is None:
                return [msg]
            ok, why = support_ok(parts)
            es = [len(L) for L in lines if p not in L]
            b = bvec(es)
            cnt = counts(parts)
            cok = all(cnt.get(w, 0) == b.get(w, 0) for w in range(2, max(list(b) + list(cnt)) + 1))
            r = verify_rows(m, lines, p, rays, parts, alist)
            out[(to, wo)] = (ok, cok, tuple(r))
    return out


def theorem_C_hyp(g, nfr, x, c):
    t = len(g)
    l = [0]
    for v in g:
        l.append(l[-1] + v)
    for j in range(2, t + 1):
        if sum(a * nfr.get((a, j), 0) for a in range(2, max(g) + 2)) > g[j - 1]:
            return False
    for lv in x:
        if not (0 <= x[lv] <= c.get(lv, 0)):
            return False
    maxa = max(list(c) + [3])
    for a in range(2, maxa + 1):
        xa = 0 if a == 2 else x.get(a, 0)
        ya = c.get(a + 1, 0) - x.get(a + 1, 0)
        La = sum(l[j - 1] * nfr.get((a, j), 0) for j in range(2, t + 1))
        if La < rho(a, xa, ya):
            return False
    return True


def random_search(maxm, tries, seed):
    rnd = random.Random(seed)
    cat = load_catalog(maxm)
    tot = bad = 0
    seen = set()
    for mm in sorted(cat):
        for big in cat[mm]:
            lines = all_lines(mm, big)
            for p in range(mm):
                if not q_rank3(mm, lines, p):
                    continue
                rays, ext = rays_ext(mm, lines, p)
                es = [len(L) for L in ext]
                if max(es) < 3:
                    continue
                c = {}
                for v in es:
                    c[v] = c.get(v, 0) + 1
                key = (tuple(sorted(len(L) for L in rays)), tuple(sorted(es)))
                if key in seen:
                    continue
                seen.add(key)
                for _ in range(tries):
                    rr = rays[:]
                    rnd.shuffle(rr)
                    g = [len(L) - 1 for L in rr]
                    nfr = {}
                    for j in range(2, len(g) + 1):
                        cap = g[j - 1]
                        while cap >= 2 and rnd.random() < 0.85:
                            a = rnd.randint(2, min(cap, max(es)))
                            nfr[(a, j)] = nfr.get((a, j), 0) + 1
                            cap -= a
                    x = {lv: rnd.randint(0, c.get(lv, 0)) for lv in range(3, max(es) + 1)}
                    if not theorem_C_hyp(g, nfr, x, c):
                        continue
                    tot += 1
                    out = check_profile(mm, lines, p, rr, nfr, x, c)
                    if isinstance(out, list) or any(not (v[0] and v[1] and all(z == 'ok' for z in v[2])) for v in out.values()):
                        bad += 1
                        print('MAL', mm, key, g, nfr, x, out, flush=True)
        print(mm, 'casos C', tot, 'mal', bad, flush=True)
    return tot, bad


if __name__ == '__main__':
    random_search(int(sys.argv[1]), int(sys.argv[2]), 1)
