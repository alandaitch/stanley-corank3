"""Pilas con clases ordenadas de mayor a menor en todas las etapas, con pesos unitarios.

El estado es (Q, j). La transicion a (Q - j, j') depende solo de los dos perfiles.
Uso: python3 sortedstack.py catalogo m   |   python3 sortedstack.py grandes semilla limite
"""
import random
import sys
from lexlemma import cuts


def search(m, lines, limit):
    lm = [sum(1 << p for p in H) for H in lines]
    thru = [[L for L in lm if L >> p & 1] for p in range(m)]

    def prof(q, Q):
        R = Q & ~(1 << q)
        return tuple(sorted((bin(L & R).count("1") for L in thru[q] if L & R), reverse=True))

    def r3(Q):
        return not any(not (Q & ~L) for L in lm)

    dead = set()
    nodes = [0]

    def rec(Q, j, lam):
        nodes[0] += 1
        if nodes[0] > limit:
            raise TimeoutError
        if (Q, j) in dead:
            return False
        Q2 = Q & ~(1 << j)
        if not r3(Q2):
            return True
        A = cuts(lam)
        for j2 in range(m):
            if Q2 >> j2 & 1:
                mu = prof(j2, Q2)
                if all((l in A) or (l + 1 in A) for l in cuts(mu)) and rec(Q2, j2, mu):
                    return True
        dead.add((Q, j))
        return False

    full = (1 << m) - 1
    try:
        for j in range(m):
            if rec(full, j, prof(j, full)):
                return "si", nodes[0]
    except TimeoutError:
        return "limite", nodes[0]
    return "NO", nodes[0]


if __name__ == "__main__":
    sys.setrecursionlimit(10000)
    if sys.argv[1] == "catalogo":
        from catalog3 import load_catalog, all_lines
        m = int(sys.argv[2])
        res, ex = {}, None
        for big in load_catalog(m):
            lines = all_lines(m, big)
            if len(lines) <= 1:
                continue
            r, _ = search(m, lines, 10**6)
            res[r] = res.get(r, 0) + 1
            if r != "si" and ex is None:
                ex = big
        print("m", m, res, "ejemplo:", ex)
    else:
        from forced import random_linear_space
        from pgplanes import pg2, ag2, restrict
        rng = random.Random(int(sys.argv[2]))
        limit = int(sys.argv[3])
        cases = []
        for q in (2, 3, 5, 7):
            cases.append(("PG(2,%d)" % q, pg2(q)))
            cases.append(("AG(2,%d)" % q, ag2(q)))
        for q in (3, 5, 7):
            m, lines = pg2(q)
            for t in range(5):
                keep = rng.sample(range(m), rng.randint(m // 2, m - 1))
                cases.append(("PG(2,%d) restringido %d" % (q, len(keep)), restrict(m, lines, keep)))
        for t in range(40):
            m = rng.randint(11, 30)
            cases.append(("azar %d" % m, random_linear_space(m, rng, tries=rng.randint(5, 80), maxsize=rng.randint(3, 9))))
        res = {}
        for name, (m, lines) in cases:
            r, nodes = search(m, lines, limit)
            res[r] = res.get(r, 0) + 1
            if r != "si":
                print(r, name, "nodos", nodes, flush=True)
        print("resumen:", res)
