"""Para un orden de pesos, lista las secuencias de borrado con un tipo valido en todo el cono.

Imprime las secuencias en rangos: 0 = punto mas pesado.
"""
import itertools
import random
import sys
from activity import CATALOG
from cegar import invalid_formula
from ordercone import z3_unsat, all_types


def cone_types(m, lines, sigma, cap=4000):
    a = [0] * m
    for k, p in enumerate(sigma):
        a[p] = 2 ** (m - 1 - k)
    cands = all_types(m, lines, a, cap=cap)
    good = [T for T in cands if z3_unsat(m, sigma, invalid_formula(T))]
    return cands, good


if __name__ == "__main__":
    name = sys.argv[1]
    nsig = int(sys.argv[2])
    seed = int(sys.argv[3]) if len(sys.argv) > 3 else 1
    m, lines = CATALOG[name]
    rng = random.Random(seed)
    for _ in range(nsig):
        sigma = list(range(m))
        rng.shuffle(sigma)
        rank = {p: k for k, p in enumerate(sigma)}
        cands, good = cone_types(m, lines, sigma)
        seqs = sorted({tuple(rank[j] for j, _ in T) for T in good})
        big = [tuple(sorted(rank[p] for p in H)) for H in lines if len(H) > 2]
        print("rectas (en rangos):", sorted(big))
        print("  candidatos:", len(cands), "validos en el cono:", len(good), "secuencias distintas:", len(seqs))
        for s in seqs[:14]:
            print("    ", s)
