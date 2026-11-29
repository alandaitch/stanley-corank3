"""Fuerza bruta independiente de vivo.py para FC.

Recorre todos los ordenes de borrado que empiezan con p. Propaga hacia adelante
el conjunto de ordenes alcanzables de cada piso. Anidamiento por zonas (Lema Z).
Geometria recalculada desde las rectas, sin rgeo.
"""
import itertools
import sys


def ag23_lines():
    pts = [(x, y) for x in range(3) for y in range(3)]
    idx = {p: i for i, p in enumerate(pts)}
    L = set()
    for p, q in itertools.combinations(pts, 2):
        r = ((-p[0] - q[0]) % 3, (-p[1] - q[1]) % 3)
        L.add(frozenset((idx[p], idx[q], idx[r])))
    return L


def colineal(Q, lines):
    Q = frozenset(Q)
    if len(Q) <= 2:
        return True
    return any(Q <= L for L in lines)


def clases(c, Q, lines):
    """Clases de Q - c respecto de c: puntos sobre una misma recta por c."""
    R = set(Q) - {c}
    out = []
    while R:
        y = min(R)
        cl = {y}
        for L in lines:
            if c in L and y in L:
                cl |= (L & R)
        out.append(frozenset(cl))
        R -= cl
    return out


def zonas_ok(inf_masas, sup_masas, tau):
    W = sum(inf_masas)
    u = [0]
    for w in inf_masas:
        u.append(u[-1] + w)
    lp = 0
    for w in sup_masas[:-1]:
        lp += w
        for j in range(1, len(u)):
            if u[j - 1] < lp < u[j] - tau:
                return False
    return True


def existe(lines, a, p, m):
    Q1 = frozenset(range(m))
    cnt = [0]

    def rec(Q, alcanzables):
        # Q: puntos restantes tras borrar el centro actual. alcanzables: tuplas de masas del piso actual
        if colineal(Q, lines):
            return True
        for q in sorted(Q):
            cl = clases(q, Q, lines)
            nuevos = set()
            for o in itertools.permutations(cl):
                ms = tuple(sum(a[x] for x in B) for B in o)
                if ms in nuevos:
                    continue
                if any(zonas_ok(inf, ms, a[q]) for inf in alcanzables):
                    nuevos.add(ms)
            cnt[0] += 1
            if nuevos and rec(Q - {q}, nuevos):
                return True
        return False

    cl1 = clases(p, Q1, lines)
    S = {tuple(sum(a[x] for x in B) for B in o) for o in itertools.permutations(cl1)}
    r = rec(Q1 - {p}, S)
    return r, cnt[0]


if __name__ == "__main__":
    a = [int(x) for x in sys.argv[1].split(",")]
    lines = ag23_lines()
    for p in [int(x) for x in sys.argv[2].split(",")]:
        print("p", p, existe(lines, a, p, 9))
