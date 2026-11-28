"""Pilas de transicion unitaria, con pesos unitarios.

Transicion unitaria de (Q, j) a (Q - j, j'): el perfil de j' en Q - j es el perfil de j en Q
con una sola clase reducida en una unidad.
Una cadena de transiciones unitarias da una pila anidada.
Uso: python3 unittrans.py m_min m_max
"""
import sys
from catalog3 import load_catalog, all_lines
from minsort import masks
from lexlemma import profile, rank3


def unit_less(lam, mu):
    """mu es lam con una parte reducida en uno (las partes nulas se borran)."""
    lam, mu = list(lam), list(mu)
    for i in range(len(lam)):
        t = lam[:i] + ([lam[i] - 1] if lam[i] > 1 else []) + lam[i + 1:]
        if sorted(t, reverse=True) == mu:
            return True
    return False


def has_unit_stack(m, lm):
    full = (1 << m) - 1
    dead = set()

    def rec(Q, j):
        if (Q, j) in dead:
            return False
        Q2 = Q & ~(1 << j)
        if not rank3(Q2, lm):
            return True
        lam = profile(j, Q, lm)
        for j2 in range(m):
            if Q2 >> j2 & 1 and unit_less(lam, profile(j2, Q2, lm)):
                if rec(Q2, j2):
                    return True
        dead.add((Q, j))
        return False

    return any(rec(full, j) for j in range(m))


if __name__ == "__main__":
    for m in range(int(sys.argv[1]), int(sys.argv[2]) + 1):
        cat = load_catalog(m)
        fails = []
        for idx, big in enumerate(cat):
            if len(all_lines(m, big)) <= 1:
                continue
            if not has_unit_stack(m, masks(m, big)):
                fails.append(idx)
        print("m", m, "matroides", len(cat), "sin pila unitaria:", len(fails), [cat[i] for i in fails[:3]], flush=True)
