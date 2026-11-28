"""Prueba el lema local de la regla lexicografica con pesos unitarios.

Perfil de un punto j en Q: tamanos de sus clases, de mayor a menor.
Regla: el centro es un punto de perfil lexicografico minimo.
Lema local: sea j minimo en Q y j' minimo en Q - j. Ordena las clases de mayor a menor.
Entonces cada corte l' de j' tiene un corte l de j con l' <= l <= l' + 1.
Uso: python3 lexlemma.py m_min m_max
"""
import sys
from catalog3 import load_catalog, all_lines


def popc(x):
    return bin(x).count("1")


def profile(q, Q, lmasks):
    R = Q & ~(1 << q)
    return tuple(sorted((popc(L & R) for L in lmasks if (L >> q & 1) and (L & R)), reverse=True))


def rank3(Q, lmasks):
    return popc(Q) >= 3 and not any(not (Q & ~L) for L in lmasks)


def lexmin_points(Q, lmasks, m):
    pts = [p for p in range(m) if Q >> p & 1]
    profs = {p: profile(p, Q, lmasks) for p in pts}
    best = min(profs.values())
    return [p for p in pts if profs[p] == best], best


def cuts(prof):
    out, tot = set(), 0
    for c in prof[:-1]:
        tot += c
        out.add(tot)
    return out


def local_ok(lam, mu):
    """Anidamiento con las clases ordenadas de mayor a menor en las dos etapas."""
    A = cuts(lam)
    return all((l in A) or (l + 1 in A) for l in cuts(mu))


def check_space(m, lmasks):
    """Devuelve la lista de violaciones (Q, j, j', lam, mu) sobre toda la cadena de la regla."""
    bad = []
    seen = set()
    stack = [(1 << m) - 1]
    while stack:
        Q = stack.pop()
        if Q in seen:
            continue
        seen.add(Q)
        if not rank3(Q, lmasks):
            continue
        js, lam = lexmin_points(Q, lmasks, m)
        for j in js:
            Q2 = Q & ~(1 << j)
            if not rank3(Q2, lmasks):
                continue
            js2, mu = lexmin_points(Q2, lmasks, m)
            if not local_ok(lam, mu):
                bad.append((Q, j, js2[0], lam, mu))
            stack.append(Q2)
    return bad, len(seen)


if __name__ == "__main__":
    from minsort import masks
    for m in range(int(sys.argv[1]), int(sys.argv[2]) + 1):
        cat = load_catalog(m)
        nbad, first, states = 0, None, 0
        for idx, big in enumerate(cat):
            if len(all_lines(m, big)) <= 1:
                continue
            bad, ns = check_space(m, masks(m, big))
            states += ns
            if bad:
                nbad += 1
                if first is None:
                    first = (idx, big, bad[0])
        print("m", m, "matroides", len(cat), "con violacion:", nbad, "estados:", states, "ejemplo:", first, flush=True)
