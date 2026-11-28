"""Planos proyectivos PG(2,q) y afines AG(2,q) para q primo, como (m, rectas)."""
import itertools


def pg2(q):
    pts = []
    for v in itertools.product(range(q), repeat=3):
        if any(v):
            k = next(i for i in range(3) if v[i])
            if v[k] == 1:
                pts.append(v)
    idx = {p: i for i, p in enumerate(pts)}
    lines = []
    for L in pts:
        H = tuple(i for p, i in idx.items() if sum(x * y for x, y in zip(L, p)) % q == 0)
        lines.append(H)
    return len(pts), lines


def ag2(q):
    m, lines = pg2(q)
    drop = set(lines[0])
    keep = [p for p in range(m) if p not in drop]
    ren = {p: i for i, p in enumerate(keep)}
    out = []
    for H in lines[1:]:
        out.append(tuple(ren[p] for p in H if p in ren))
    return len(keep), out


def restrict(m, lines, keep):
    """Restringe el espacio lineal a un subconjunto de puntos."""
    ren = {p: i for i, p in enumerate(sorted(keep))}
    out = set()
    for H in lines:
        R = tuple(ren[p] for p in H if p in ren)
        if len(R) >= 2:
            out.add(R)
    return len(ren), sorted(out)
