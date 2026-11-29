"""Q4, caso g_4<=2: busca por retroceso un certificado de filas propio y verifica el ideal (revisor).
Es control adicional; la prueba del autor cita el teorema 10.1 de PUD."""
import itertools
from p2_core import *


def compositions(n):
    if n == 0:
        yield []
        return
    for f in range(1, n + 1):
        for r in compositions(n - f):
            yield [f] + r


def ends(P):
    s, e = set(), 0
    for w in P:
        e += w
        s.add(e)
    return s


def search(rows, b):
    need = dict(b)
    sol = []

    def rec(y, prev_ends):
        if y == len(rows):
            return all(v == 0 for w, v in need.items() if w >= 2)
        for P in compositions(rows[y]):
            if any(w >= 2 and need.get(w, 0) <= 0 for w in P):
                continue
            c = {}
            for w in P:
                if w >= 2:
                    c[w] = c.get(w, 0) + 1
            if any(c[w] > need.get(w, 0) for w in c):
                continue
            E_ = ends(P)
            if prev_ends is not None and any(e not in prev_ends and e + 1 not in prev_ends for e in E_):
                continue
            for w in c:
                need[w] -= c[w]
            sol.append(P)
            if rec(y + 1, E_):
                return True
            sol.pop()
            for w in c:
                need[w] += c[w]
        return False
    return sol if rec(0, None) else None


cat = load_catalog(9)
seen = set()
tot = ok = 0
for mm in sorted(cat):
    for big in cat[mm]:
        lines = all_lines(mm, big)
        for p in range(mm):
            if not q_rank3(mm, lines, p):
                continue
            rays, ext = rays_ext(mm, lines, p)
            if len(rays) != 4 or max(len(L) for L in rays) > 3:
                continue
            es = sorted(len(L) for L in ext)
            key = (tuple(sorted(len(L) for L in rays)), tuple(es))
            if key in seen:
                continue
            seen.add(key)
            tot += 1
            found = None
            for perm in set(itertools.permutations(sorted(rays, key=len), 4)):
                g = [len(L) - 1 for L in perm]
                sol = search(staircase(g), bvec(es))
                if sol:
                    r = verify_rows(mm, lines, p, list(perm), sol, (1, 2, 3))
                    if all(x == 'ok' for x in r):
                        found = (g, sol)
                        break
            if found:
                ok += 1
            else:
                print('sin certificado de filas', key)
print('perfiles t=4, g<=2:', tot, 'con certificado propio verificado:', ok)
