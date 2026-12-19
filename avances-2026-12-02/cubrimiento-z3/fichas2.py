# Modelo de fichas para estructuras de R con ternas colineales.
import itertools, random, sys
from fichas import *

def rlines_from_triples(k, big):
    """big: lista de rectas de R con >= 3 puntos. Completa con los pares no cubiertos."""
    lines = [frozenset(b) for b in big]
    for p, q in itertools.combinations(range(k), 2):
        if not any(p in l and q in l for l in lines):
            lines.append(frozenset((p, q)))
    return lines

def merge_patterns(rl):
    n = len(rl)
    pe = [(i, j) for i in range(n) for j in range(i + 1, n) if not (rl[i] & rl[j])]
    # grupos de rectas disjuntas dos a dos (tamano >= 2); aqui solo pares y, si caben, ternas
    groups = [frozenset(e) for e in pe]
    for i, j, l in itertools.combinations(range(n), 3):
        if not (rl[i] & rl[j]) and not (rl[i] & rl[l]) and not (rl[j] & rl[l]):
            groups.append(frozenset((i, j, l)))
    res = []
    def rec(start, used, cur):
        res.append(tuple(cur))
        for idx in range(start, len(groups)):
            g = groups[idx]
            if g & used:
                continue
            rec(idx + 1, used | g, cur + [tuple(sorted(g))])
    rec(0, frozenset(), [])
    return res

def run(name, k, big, nsamp, seed=1):
    rng = random.Random(seed)
    rl = rlines_from_triples(k, big)
    pats = merge_patterns(rl)
    print("==", name, "k", k, "rectas de R", len(rl), "patrones", len(pats))
    tot = 0
    for pat in pats:
        host, nh = hosts_from_groups(len(rl), pat)
        fails = []
        for it in range(nsamp):
            w = rand_weights(k, rng)
            if solve_tokens(k, rl, host, nh, w) is None:
                fails.append(w)
        tot += len(fails)
        desc = [tuple(tuple(sorted(rl[i])) for i in g) for g in pat]
        if fails or len(pats) <= 40:
            print(len(pat), "fusiones", desc, "fallas", len(fails), "/", nsamp, fails[:2])
        sys.stdout.flush()
    print("total fallas", tot)

if __name__ == "__main__":
    ns = int(sys.argv[1]) if len(sys.argv) > 1 else 100
    run("K1 (|R|=4, terna + punto)", 4, [(0, 1, 2)], ns)
    run("C4 (4 colineales + 1)", 5, [(0, 1, 2, 3)], ns)
    run("C3b (dos ternas con vertice comun)", 5, [(0, 1, 2), (0, 3, 4)], ns)
    run("C3a (terna + 2 puntos)", 5, [(0, 1, 2)], ns)
