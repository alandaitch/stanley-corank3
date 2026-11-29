"""Espacios lineales de prueba (revisor, parte II). q primo."""
import itertools
import random


def pg2(q):
    pts = []
    for v in itertools.product(range(q), repeat=3):
        if any(v):
            f = next(x for x in v if x)
            inv = pow(f, q - 2, q)
            w = tuple(x * inv % q for x in v)
            if w not in pts:
                pts.append(w)
    idx = {p: i for i, p in enumerate(pts)}
    lines = []
    for l in pts:
        L = tuple(sorted(idx[p] for p in pts if sum(a * b for a, b in zip(l, p)) % q == 0))
        lines.append(L)
    return len(pts), lines


def ag2(q, inf_dirs=()):
    """plano afín; inf_dirs: direcciones (0..q) cuyo punto del infinito se agrega."""
    pts = {(x, y): x * q + y for x in range(q) for y in range(q)}
    m = q * q
    lines = []
    dirs = [(1, s) for s in range(q)] + [(0, 1)]
    infpt = {}
    for d in inf_dirs:
        infpt[d] = m
        m += 1
    for di, (dx, dy) in enumerate(dirs):
        seen = set()
        for (x, y) in pts:
            L = frozenset(pts[((x + k * dx) % q, (y + k * dy) % q)] for k in range(q))
            if L in seen:
                continue
            seen.add(L)
            L = set(L)
            if di in infpt:
                L.add(infpt[di])
            lines.append(tuple(sorted(L)))
    if len(inf_dirs) >= 2:
        lines.append(tuple(sorted(infpt.values())))
    return m, lines


def td(k, n):
    """TD(k,n), n primo, k<=n+1: grupos G_i={(i,x)}, bloques {(i, a+b*i)} con fila i=0..k-2 y la última de pendiente."""
    pts = {}
    for i in range(k):
        for x in range(n):
            pts[(i, x)] = len(pts)
    blocks = []
    for a in range(n):
        for b in range(n):
            B = []
            for i in range(k):
                if i < k - 1:
                    B.append(pts[(i, (a + b * i) % n)])
                else:
                    B.append(pts[(i, b)])
            blocks.append(tuple(sorted(B)))
    groups = [tuple(pts[(i, x)] for x in range(n)) for i in range(k)]
    return len(pts), blocks, groups


def restrict(m, lines, keep):
    keep = sorted(keep)
    idx = {p: i for i, p in enumerate(keep)}
    ks = set(keep)
    out = []
    for L in lines:
        M = [idx[p] for p in L if p in ks]
        if len(M) >= 3:
            out.append(tuple(sorted(M)))
    return len(keep), out


def td_plus_center(k, n, delete=()):
    """p = nuevo punto sobre los grupos. Devuelve (m, rectas grandes, p)."""
    m, blocks, groups = td(k, n)
    big = list(blocks) + [tuple(sorted(G + (m,))) for G in groups]
    keep = [x for x in range(m + 1) if x not in set(delete)]
    m2, big2 = restrict(m + 1, big, keep)
    return m2, big2, keep.index(m)
