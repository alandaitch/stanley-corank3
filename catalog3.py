"""Catalogo de matroides simples de rango 3 (espacios lineales) salvo isomorfismo.

Construccion: extensiones de un punto. El punto nuevo se agrega a un conjunto de
rectas disjuntas dos a dos; con los demas puntos forma rectas de 2 puntos.
Cantidades conocidas para m = 3..9: 1, 2, 4, 9, 23, 68, 383.
"""
import itertools
import pickle
import sys


def all_lines(m, big):
    """Devuelve todas las rectas (grandes y de 2 puntos)."""
    covered = set()
    for H in big:
        covered.update(itertools.combinations(H, 2))
    return list(big) + [p for p in itertools.combinations(range(m), 2) if p not in covered]


def invariant(m, big):
    per = [[] for _ in range(m)]
    for H in big:
        for p in H:
            per[p].append(len(H))
    return tuple(sorted(tuple(sorted(x)) for x in per)), tuple(sorted(len(H) for H in big))


def point_inv(m, big):
    per = [[] for _ in range(m)]
    for H in big:
        for p in H:
            per[p].append(len(H))
    return [tuple(sorted(x)) for x in per]


def isomorphic(m, big1, big2):
    """Prueba de isomorfismo por retroceso sobre los puntos."""
    inv1, inv2 = point_inv(m, big1), point_inv(m, big2)
    set2 = set(frozenset(H) for H in big2)
    lines1 = sorted(big1, key=lambda H: -len(H))
    # orden de asignacion: puntos por rectas grandes primero
    order = []
    for H in lines1:
        for p in H:
            if p not in order:
                order.append(p)
    for p in range(m):
        if p not in order:
            order.append(p)
    img = {}
    used = set()

    def consistent(p):
        # toda recta de big1 completamente asignada debe ir a una recta de big2
        for H in big1:
            if p in H and all(q in img for q in H):
                if frozenset(img[q] for q in H) not in set2:
                    return False
        return True

    def rec(i):
        if i == m:
            return True
        p = order[i]
        for q in range(m):
            if q in used or inv2[q] != inv1[p]:
                continue
            img[p] = q
            used.add(q)
            if consistent(p) and rec(i + 1):
                return True
            del img[p]
            used.discard(q)
        return False

    return rec(0)


def extensions(m, big):
    """Genera las extensiones de un punto (punto nuevo = m)."""
    lines = all_lines(m, big)
    out = []

    def rec(i, chosen, usedpts):
        if i == len(lines):
            newbig = [H for H in big if H not in chosen]
            newbig += [tuple(sorted(H + (m,))) for H in chosen]
            out.append(tuple(sorted(newbig)))
            return
        rec(i + 1, chosen, usedpts)
        H = lines[i]
        if not (set(H) & usedpts):
            rec(i + 1, chosen + [H], usedpts | set(H))

    rec(0, [], set())
    return out


def build(mmax):
    cat = {3: [()]}
    for m in range(4, mmax + 1):
        buckets = {}
        for big in cat[m - 1]:
            for ext in extensions(m - 1, big):
                key = invariant(m, ext)
                lst = buckets.setdefault(key, [])
                if not any(isomorphic(m, ext, other) for other in lst):
                    lst.append(ext)
        cat[m] = [x for lst in buckets.values() for x in lst]
        print("m =", m, "matroides:", len(cat[m]), flush=True)
    return cat


def load_catalog(m):
    """Devuelve la lista de matroides de m puntos. Usa un archivo catalog3_K.pkl con K >= m."""
    import os
    here = os.path.dirname(os.path.abspath(__file__))
    for K in range(m, 13):
        path = os.path.join(here, "catalog3_%d.pkl" % K)
        if os.path.exists(path):
            return pickle.load(open(path, "rb"))[m]
    cat = build(m)
    with open(os.path.join(here, "catalog3_%d.pkl" % m), "wb") as f:
        pickle.dump(cat, f)
    return cat[m]


if __name__ == "__main__":
    mmax = int(sys.argv[1])
    cat = build(mmax)
    with open("catalog3_%d.pkl" % mmax, "wb") as f:
        pickle.dump(cat, f)
