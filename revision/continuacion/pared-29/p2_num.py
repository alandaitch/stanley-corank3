"""Perfiles numéricos (revisor). h desde el perfil: rayos, tamaños de exteriores y peso a de p.
El conteo de generadores sólo usa los tamaños de rectas y los pesos. Usa índices ficticios:
el punto 0 es p (peso a); el punto 1 representa cualquier punto de peso 1.
"""
from p2_core import *


def hvec_profile(g, ext_sizes, a):
    W = sum(g)
    weights = [a] + [1] * W
    lines = [[0] + [1] * gi for gi in g] + [[1] * l for l in ext_sizes]
    return hvec_dual(W + 1, lines, weights)


def verify_rows_profile(g, ext_sizes, parts, alist=(1, 2)):
    W = sum(g)
    rows = staircase(g)
    U = marks_from_rows(rows, parts)
    out = []
    for a in alist:
        G, _ = ideal_from_marks(rows, U, W, a)
        out.append(check_ideal(G, hvec_profile(g, ext_sizes, a)))
    return out


def full_check(g, ext_sizes, parts, alist=(1, 2)):
    ok, why = support_ok(parts)
    b = bvec(ext_sizes)
    cnt = counts(parts)
    mx = max(list(b) + list(cnt) + [2])
    cok = all(cnt.get(w, 0) == b.get(w, 0) for w in range(2, mx + 1))
    r = verify_rows_profile(g, ext_sizes, parts, alist) if alist else []
    return ok, cok, r, why
