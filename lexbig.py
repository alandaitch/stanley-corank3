"""Prueba la regla lexicografica en espacios lineales grandes, con pesos unitarios.

Cadena: borra un punto de perfil minimo, con desempate al azar. Ordena las clases de mayor a menor.
Chequea el anidamiento de cada par de etapas consecutivas.
Uso: python3 lexbig.py cadenas semilla
"""
import random
import sys
from activity import with_two_point_lines
from forced import random_linear_space
from pgplanes import pg2, ag2, restrict
from lexlemma import cuts


def run_chain(m, lines, rng):
    """Devuelve None si la cadena queda anidada. Si no, devuelve la violacion."""
    lm = [sum(1 << p for p in H) for H in lines]
    thru = [[L for L in lm if L >> p & 1] for p in range(m)]
    Q = (1 << m) - 1
    prev = None
    while True:
        if any(not (Q & ~L) for L in lm):
            return None
        best, js = None, []
        for p in range(m):
            if Q >> p & 1:
                R = Q & ~(1 << p)
                pr = tuple(sorted((bin(L & R).count("1") for L in thru[p] if L & R), reverse=True))
                if best is None or pr < best:
                    best, js = pr, [p]
                elif pr == best:
                    js.append(p)
        if prev is not None:
            A = cuts(prev)
            if not all((l in A) or (l + 1 in A) for l in cuts(best)):
                return (bin(Q).count("1"), prev, best)
        j = rng.choice(js)
        Q &= ~(1 << j)
        prev = best


if __name__ == "__main__":
    chains = int(sys.argv[1])
    rng = random.Random(int(sys.argv[2]))
    cases = []
    for q in (2, 3, 5, 7):
        cases.append(("PG(2,%d)" % q, pg2(q)))
        cases.append(("AG(2,%d)" % q, ag2(q)))
    for q in (3, 5, 7):
        m, lines = pg2(q)
        for t in range(6):
            keep = rng.sample(range(m), rng.randint(m // 2, m - 1))
            cases.append(("PG(2,%d) restringido %d" % (q, len(keep)), restrict(m, lines, keep)))
    for t in range(40):
        m = rng.randint(11, 40)
        cases.append(("azar %d" % m, random_linear_space(m, rng, tries=rng.randint(5, 80), maxsize=rng.randint(3, 9))))
    bad = 0
    for name, (m, lines) in cases:
        v = None
        for _ in range(chains):
            v = run_chain(m, lines, rng)
            if v:
                break
        if v:
            bad += 1
            print("VIOLACION", name, "quedan", v[0], "perfil previo", v[1][:12], "perfil nuevo", v[2][:12], flush=True)
    print("casos:", len(cases), "con violacion:", bad)
