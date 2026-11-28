"""Reglas voraces para pilas ordenadas por tamano, con pesos unitarios.

Cada regla elige el primer centro y despues, entre las transiciones validas, la de mejor clave.
Uso: python3 sortedgreedy.py m
"""
import sys
from catalog3 import load_catalog, all_lines
from lexlemma import cuts


def run(m, lines, first_key, next_key, all_ties):
    """Devuelve True si toda cadena voraz (con todos los desempates) termina. False si alguna se traba."""
    lm = [sum(1 << p for p in H) for H in lines]
    thru = [[L for L in lm if L >> p & 1] for p in range(m)]

    def prof(q, Q):
        R = Q & ~(1 << q)
        return tuple(sorted((bin(L & R).count("1") for L in thru[q] if L & R), reverse=True))

    def r3(Q):
        return not any(not (Q & ~L) for L in lm)

    full = (1 << m) - 1
    pts = list(range(m))
    profs = {p: prof(p, full) for p in pts}
    best = min(first_key(profs[p]) for p in pts)
    starts = [p for p in pts if first_key(profs[p]) == best]
    seen = set()
    stack = [(full, j, profs[j]) for j in (starts if all_ties else starts[:1])]
    while stack:
        Q, j, lam = stack.pop()
        if (Q, j) in seen:
            continue
        seen.add((Q, j))
        Q2 = Q & ~(1 << j)
        if not r3(Q2):
            continue
        A = cuts(lam)
        valid = []
        for j2 in range(m):
            if Q2 >> j2 & 1:
                mu = prof(j2, Q2)
                if all((l in A) or (l + 1 in A) for l in cuts(mu)):
                    valid.append((next_key(mu, lam), j2, mu))
        if not valid:
            return False
        b = min(v[0] for v in valid)
        ch = [v for v in valid if v[0] == b]
        for _, j2, mu in (ch if all_ties else ch[:1]):
            stack.append((Q2, j2, mu))
    return True


FIRST = {
    "perfil min": lambda p: p,
    "perfil max": lambda p: tuple(-x for x in p),
    "grado max": lambda p: -len(p),
    "grado min": lambda p: len(p),
}
NEXT = {
    "perfil min": lambda mu, lam: mu,
    "perfil max": lambda mu, lam: tuple(-x for x in mu),
    "grado max": lambda mu, lam: -len(mu),
    "grado min": lambda mu, lam: len(mu),
}

if __name__ == "__main__":
    m = int(sys.argv[1])
    cat = [all_lines(m, big) for big in load_catalog(m)]
    cat = [l for l in cat if len(l) > 1]
    for fn, fk in FIRST.items():
        for nn, nk in NEXT.items():
            bad_all = sum(1 for lines in cat if not run(m, lines, fk, nk, True))
            bad_one = sum(1 for lines in cat if not run(m, lines, fk, nk, False))
            print("m", m, "| primero:", fn, "| siguiente:", nn, "| trabadas con todo desempate:", bad_all, "| con un desempate:", bad_one, flush=True)
