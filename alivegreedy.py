"""Cadena voraz con un paso de anticipacion, pesos unitarios, clases ordenadas por tamano.
Vivo(Q, j): Q - j colineal o existe una transicion valida desde (Q, j).
Regla: desde un estado vivo, pasa a un estado vivo al azar entre los validos.
Uso: python3 alivegreedy.py semilla cadenas
"""
import random
import sys
from forced import random_linear_space
from pgplanes import pg2, ag2, restrict
from lexlemma import cuts


def chain(m, lines, rng):
    lm = [sum(1 << p for p in H) for H in lines]
    thru = [[L for L in lm if L >> p & 1] for p in range(m)]

    def prof(q, Q):
        R = Q & ~(1 << q)
        return tuple(sorted((bin(L & R).count("1") for L in thru[q] if L & R), reverse=True))

    def collinear(Q):
        return any(not (Q & ~L) for L in lm)

    def valid_next(Q, j, lam):
        Q2 = Q & ~(1 << j)
        A = cuts(lam)
        out = []
        for j2 in range(m):
            if Q2 >> j2 & 1:
                mu = prof(j2, Q2)
                if all((l in A) or (l + 1 in A) for l in cuts(mu)):
                    out.append((j2, mu))
        return out

    def alive(Q, j, lam):
        Q2 = Q & ~(1 << j)
        return collinear(Q2) or bool(valid_next(Q, j, lam))

    Q = (1 << m) - 1
    starts = [(p, prof(p, Q)) for p in range(m)]
    starts = [(p, pr) for p, pr in starts if alive(Q, p, pr)]
    if not starts:
        return ("sin inicio vivo", m, None)
    j, lam = rng.choice(starts)
    while True:
        Q2 = Q & ~(1 << j)
        if collinear(Q2):
            return None
        nxt = [(j2, mu) for j2, mu in valid_next(Q, j, lam) if alive(Q2, j2, mu)]
        if not nxt:
            return ("trabada", bin(Q).count("1"), lam)
        j, lam = rng.choice(nxt)
        Q = Q2


if __name__ == "__main__":
    rng = random.Random(int(sys.argv[1]))
    chains = int(sys.argv[2])
    cases = []
    for q in (2, 3, 5, 7):
        cases.append(("PG(2,%d)" % q, pg2(q)))
        cases.append(("AG(2,%d)" % q, ag2(q)))
    for q in (3, 5, 7):
        m, lines = pg2(q)
        for t in range(8):
            keep = rng.sample(range(m), rng.randint(m // 3, m - 1))
            cases.append(("PG(2,%d) restringido %d" % (q, len(keep)), restrict(m, lines, keep)))
    for t in range(120):
        m = rng.randint(11, 40)
        cases.append(("azar %d" % m, random_linear_space(m, rng, tries=rng.randint(5, 120), maxsize=rng.randint(3, 10))))
    bad = 0
    for name, (m, lines) in cases:
        for _ in range(chains):
            v = chain(m, lines, rng)
            if v:
                bad += 1
                print(v[0].upper(), name, "quedan", v[1], "perfil", (v[2] or ())[:14], flush=True)
                break
    print("casos:", len(cases), "con falla:", bad)
