"""Version fuerte: para el punto elegido por la regla y TODO orden pi,
existe un proximo punto elegido por la regla y un orden pi' anidado. Recursivo."""
import itertools
import random
import sys
from functools import lru_cache
from activity import line_table
from canon2 import instance
from nested import classes_through, collinear
from rules import RULES


def strong_ok(m, lines, a, rule, local_only=False):
    tab = line_table(m, lines)
    cand = RULES[rule]

    @lru_cache(maxsize=None)
    def layouts(Q, j):
        cls = classes_through(Q, j, tab)
        ws = [sum(a[p] for p in c) for c in cls]
        out = set()
        for od in set(itertools.permutations(ws)):
            s, t = [], 0
            for w in od[:-1]:
                t += w
                s.append(t)
            out.add(tuple(s))
        return frozenset(out)

    def nested(B, Bp, alpha):
        return all(any(bp <= b <= bp + alpha for b in B) for bp in Bp)

    @lru_cache(maxsize=None)
    def good(Q, j):
        """True si todo orden en j se extiende con puntos de la regla."""
        Q2 = Q - {j}
        if collinear(Q2, tab):
            return True
        nxt = [jp for jp in cand(Q2, a, tab) if local_only or good(Q2, jp)]
        for B in layouts(Q, j):
            if not any(nested(B, Bp, a[jp]) for jp in nxt for Bp in layouts(Q2, jp)):
                return False
        return True

    Q = frozenset(range(m))
    if local_only:
        # solo el primer paso: todo candidato y todo orden tienen continuacion local
        return all(good(Q, j) for j in cand(Q, a, tab))
    return any(good(Q, j) for j in cand(Q, a, tab)), all(good(Q, j) for j in cand(Q, a, tab))


if __name__ == "__main__":
    rule = sys.argv[1]
    mmax, amax, trials, seed = (int(v) for v in sys.argv[2:6])
    kind = sys.argv[6] if len(sys.argv) > 6 else "rand"
    rng = random.Random(seed)
    bad_any = bad_all = 0
    for tr in range(trials):
        m, lines = instance(kind, mmax, rng)
        a = [rng.randint(1, amax) for _ in range(m)]
        e, al = strong_ok(m, lines, a, rule)
        bad_any += not e
        bad_all += not al
    print(rule, kind, "mmax", mmax, "amax", amax, "pruebas", trials, "sin punto fuerte:", bad_any, "algun candidato falla:", bad_all)
