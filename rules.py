"""Prueba reglas de eleccion del punto a borrar. Busca solo ordenes de clases.

La regla devuelve los candidatos permitidos en cada etapa.
Modo 'exists': alguna eleccion de candidatos funciona. Modo 'all': toda eleccion funciona.
"""
import itertools
import random
import sys
from activity import CATALOG, line_table
from forced import random_linear_space
from pgplanes import pg2, restrict
from nested import classes_through, collinear, orders_ok


def cand_lex(Q, a, tab):
    best, out = None, []
    for j in sorted(Q):
        cls = classes_through(Q, j, tab)
        if len(cls) < 2:
            continue
        key = tuple(sorted((sum(a[p] for p in c) for c in cls), reverse=True))
        if best is None or key < best:
            best, out = key, [j]
        elif key == best:
            out.append(j)
    return out


def cand_heavy(Q, a, tab):
    hv = max(a[p] for p in Q)
    return [p for p in sorted(Q) if a[p] == hv]


def cand_lexw(Q, a, tab):
    """Minimiza el vector de pesos de clases menos el peso propio."""
    best, out = None, []
    for j in sorted(Q):
        cls = classes_through(Q, j, tab)
        if len(cls) < 2:
            continue
        key = tuple(sorted((sum(a[p] for p in c) - a[j] for c in cls), reverse=True))
        if best is None or key < best:
            best, out = key, [j]
        elif key == best:
            out.append(j)
    return out


def cand_area(Q, a, tab):
    """Maximiza el area de la escalera: e_2 de los pesos de las clases."""
    best, out = None, []
    for j in sorted(Q):
        cls = classes_through(Q, j, tab)
        if len(cls) < 2:
            continue
        ws = [sum(a[p] for p in c) for c in cls]
        key = -(sum(ws) ** 2 - sum(w * w for w in ws)) // 2
        if best is None or key < best:
            best, out = key, [j]
        elif key == best:
            out.append(j)
    return out


def _generic(key):
    def cand(Q, a, tab):
        best, out = None, []
        for j in sorted(Q):
            cls = classes_through(Q, j, tab)
            if len(cls) < 2:
                continue
            ws = sorted((sum(a[p] for p in c) for c in cls), reverse=True)
            k = key(ws)
            if best is None or k < best:
                best, out = k, [j]
            elif k == best:
                out.append(j)
        return out
    return cand


cand_maxline = _generic(lambda ws: ws[0])
cand_degree = _generic(lambda ws: -len(ws))
cand_two = _generic(lambda ws: (ws[0], ws[1]))
cand_nlong = _generic(lambda ws: sum(1 for w in ws if w >= 3))
cand_any = _generic(lambda ws: 0)


cand_w2 = _generic(lambda ws: ws[1])
cand_w2w1 = _generic(lambda ws: (ws[1], ws[0]))
cand_rest = _generic(lambda ws: sum(ws[1:]))


def cand_light(Q, a, tab):
    lo = min(a[p] for p in Q)
    return [p for p in sorted(Q) if a[p] == lo]


RULES = {"lex": cand_lex, "heavy": cand_heavy, "lexw": cand_lexw, "area": cand_area, "maxline": cand_maxline, "degree": cand_degree, "two": cand_two, "nlong": cand_nlong, "any": cand_any, "w2": cand_w2, "w2w1": cand_w2w1, "rest": cand_rest, "light": cand_light}


def run(m, lines, a, rule, mode, limit=10**6):
    tab = line_table(m, lines)
    cand = RULES[rule]
    nodes = [0]

    def rec(Q, prev):
        """Devuelve True si existe pila (exists) o si toda eleccion sirve (all)."""
        nodes[0] += 1
        if nodes[0] > limit:
            raise TimeoutError
        results = []
        for j in cand(Q, a, tab):
            cls = classes_through(Q, j, tab)
            ws = [sum(a[p] for p in c) for c in cls]
            allowed = None
            if prev is not None:
                allowed = set()
                for l in prev:
                    allowed.update(range(l - a[j], l + 1))
            Q2 = Q - {j}
            ok = False
            seen = set()
            for od in orders_ok(ws, allowed):
                sums, t = [], 0
                for i in od[:-1]:
                    t += ws[i]
                    sums.append(t)
                key = tuple(sums)
                if key in seen:
                    continue
                seen.add(key)
                if collinear(Q2, tab) or rec(Q2, set(sums)):
                    ok = True
                    break
            if mode == "exists" and ok:
                return True
            if mode == "all" and not ok:
                return False
            results.append(ok)
        return mode == "all" and bool(results)

    return rec(frozenset(range(m)), None)


if __name__ == "__main__":
    rule, mode = sys.argv[1], sys.argv[2]
    mmax, amax, trials, seed = (int(v) for v in sys.argv[3:7])
    kind = sys.argv[7] if len(sys.argv) > 7 else "rand"
    rng = random.Random(seed)
    bad = lim = shown = 0
    for tr in range(trials):
        if kind == "rand":
            m = rng.randint(5, mmax)
            m, lines = random_linear_space(m, rng, tries=rng.randint(2, 40), maxsize=rng.randint(3, 6))
        elif kind in CATALOG:
            m, lines = CATALOG[kind]
        else:
            M, L = pg2(int(kind))
            while True:
                m, lines = restrict(M, L, rng.sample(range(M), rng.randint(5, mmax)))
                if len(lines) > 1:
                    break
        a = [rng.randint(1, amax) for _ in range(m)]
        try:
            ok = run(m, lines, a, rule, mode)
        except TimeoutError:
            lim += 1
            continue
        if not ok:
            bad += 1
            if shown < 4:
                shown += 1
                print("FALLA", [H for H in lines if len(H) > 2], a)
    print(rule, mode, kind, "mmax", mmax, "amax", amax, "pruebas", trials, "fallas", bad, "limite", lim)
