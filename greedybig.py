"""Cadenas voraces en espacios grandes, pesos unitarios, clases ordenadas por tamano.
Regla: primer centro de clave minima; despues, entre las transiciones validas, la de clave minima.
Uso: python3 greedybig.py semilla cadenas clave   (clave: perfil | grado)
"""
import random
import sys
from forced import random_linear_space
from pgplanes import pg2, ag2, restrict
from lexlemma import cuts


def chain(m, lines, rng, key):
    lm = [sum(1 << p for p in H) for H in lines]
    thru = [[L for L in lm if L >> p & 1] for p in range(m)]

    def prof(q, Q):
        R = Q & ~(1 << q)
        return tuple(sorted((bin(L & R).count("1") for L in thru[q] if L & R), reverse=True))

    K = (lambda p: p) if key == "perfil" else (lambda p: -len(p))
    Q = (1 << m) - 1
    cand = [(K(prof(p, Q)), p) for p in range(m)]
    b = min(c[0] for c in cand)
    j = rng.choice([p for k, p in cand if k == b])
    lam = prof(j, Q)
    while True:
        Q2 = Q & ~(1 << j)
        if any(not (Q2 & ~L) for L in lm):
            return None
        A = cuts(lam)
        valid = []
        for j2 in range(m):
            if Q2 >> j2 & 1:
                mu = prof(j2, Q2)
                if all((l in A) or (l + 1 in A) for l in cuts(mu)):
                    valid.append((K(mu), j2, mu))
        if not valid:
            return (bin(Q).count("1"), lam)
        b = min(v[0] for v in valid)
        _, j, lam = rng.choice([v for v in valid if v[0] == b])
        Q = Q2


if __name__ == "__main__":
    rng = random.Random(int(sys.argv[1]))
    chains = int(sys.argv[2])
    key = sys.argv[3]
    cases = []
    for q in (2, 3, 5, 7, 11):
        cases.append(("PG(2,%d)" % q, pg2(q)))
        cases.append(("AG(2,%d)" % q, ag2(q)))
    for q in (3, 5, 7, 11):
        m, lines = pg2(q)
        for t in range(8):
            keep = rng.sample(range(m), rng.randint(m // 3, m - 1))
            cases.append(("PG(2,%d) restringido %d" % (q, len(keep)), restrict(m, lines, keep)))
    for t in range(150):
        m = rng.randint(11, 45)
        cases.append(("azar %d" % m, random_linear_space(m, rng, tries=rng.randint(5, 120), maxsize=rng.randint(3, 10))))
    bad = 0
    for name, (m, lines) in cases:
        for _ in range(chains):
            v = chain(m, lines, rng, key)
            if v:
                bad += 1
                print("TRABADA", name, "quedan", v[0], "perfil", v[1][:14], flush=True)
                break
    print("clave", key, "casos:", len(cases), "trabadas:", bad)
