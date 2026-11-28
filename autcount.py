"""Cruce de conteos: suma de m!/|Aut| sobre el catalogo = cantidad de espacios etiquetados."""
import sys
from math import factorial
from catalog3 import load_catalog, point_inv


def count_aut(m, big):
    inv = point_inv(m, big)
    setb = set(frozenset(H) for H in big)
    lines = sorted(big, key=lambda H: -len(H))
    order = []
    for H in lines:
        for p in H:
            if p not in order:
                order.append(p)
    for p in range(m):
        if p not in order:
            order.append(p)
    img, used = {}, set()
    cnt = [0]

    def consistent(p):
        for H in big:
            if p in H and all(q in img for q in H):
                if frozenset(img[q] for q in H) not in setb:
                    return False
        return True

    def rec(i):
        if i == m:
            cnt[0] += 1
            return
        p = order[i]
        for q in range(m):
            if q in used or inv[q] != inv[p]:
                continue
            img[p] = q
            used.add(q)
            if consistent(p):
                rec(i + 1)
            del img[p]
            used.discard(q)

    rec(0)
    return cnt[0]


for m in range(4, int(sys.argv[1]) + 1):
    cat = load_catalog(m)
    tot = sum(factorial(m) // count_aut(m, list(big)) for big in cat)
    print("m =", m, "clases:", len(cat), "suma de m!/|Aut|:", tot, flush=True)
