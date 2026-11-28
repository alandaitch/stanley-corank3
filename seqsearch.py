"""Factibilidad de una secuencia de borrado fija, con pesos unitarios y orden de clases libre.

Estado entre etapas: conjunto F de posiciones prohibidas para los cortes de la etapa siguiente.
Una clase de tamano c en [x, x+c] prohibe los cortes x+1, ..., x+c-2.
Las clases de tamano 1 y 2 no prohiben nada.
Uso: python3 seqsearch.py regla maxrecta pruebas semilla
"""
import random
import sys
from collections import Counter
from forced import random_linear_space


def profiles_seq(m, lines, rule, rng):
    """Devuelve la lista de perfiles (tamanos de clases) de la secuencia que da la regla."""
    lm = [sum(1 << p for p in H) for H in lines]
    thru = [[L for L in lm if L >> p & 1] for p in range(m)]
    Q = (1 << m) - 1
    out = []
    while True:
        best, cands = None, []
        for p in range(m):
            if Q >> p & 1:
                R = Q & ~(1 << p)
                pr = sorted((bin(L & R).count("1") for L in thru[p] if L & R), reverse=True)
                k = rule(pr)
                if best is None or k < best:
                    best, cands = k, [(p, pr)]
                elif k == best:
                    cands.append((p, pr))
        p, pr = rng.choice(cands)
        out.append(pr)
        Q &= ~(1 << p)
        if any(not (Q & ~L) for L in lm):
            return out


def feasible(profs, limit=2 * 10**6):
    """True si existen ordenes de clases que anidan todas las etapas. None si agota el limite."""
    memo = {}
    nodes = [0]

    def stage(s, F):
        key = (s, F)
        if key in memo:
            return memo[key]
        if s == len(profs):
            return True
        W = sum(profs[s])
        cnt = Counter(profs[s])
        sizes = sorted(cnt, reverse=True)
        seen = set()

        def rec(x, newF):
            nodes[0] += 1
            if nodes[0] > limit:
                raise TimeoutError
            if x == W:
                return stage(s + 1, frozenset(newF))
            k = (x, tuple(cnt[c] for c in sizes), frozenset(newF))
            if k in seen:
                return False
            seen.add(k)
            for c in sizes:
                if cnt[c] == 0:
                    continue
                y = x + c
                if y > W or (y < W and y in F):
                    continue
                cnt[c] -= 1
                add = list(range(x + 1, y - 1)) if c >= 3 else []
                r = rec(y, newF + add)
                cnt[c] += 1
                if r:
                    return True
            return False

        res = rec(0, [])
        memo[key] = res
        return res

    try:
        return stage(0, frozenset())
    except TimeoutError:
        return None


RULES = {
    "minN3": lambda pr: sum(1 for c in pr if c >= 3),
    "minN3max": lambda pr: (sum(1 for c in pr if c >= 3), pr[0]),
    "minmax": lambda pr: (pr[0], sum(1 for c in pr if c >= 3)),
    "lexmin": lambda pr: tuple(pr),
    "libre": lambda pr: 0,
}

if __name__ == "__main__":
    rule = RULES[sys.argv[1]]
    maxsize = int(sys.argv[2])
    trials = int(sys.argv[3])
    rng = random.Random(int(sys.argv[4]))
    res = Counter()
    ex = None
    done = 0
    while done < trials:
        m = rng.randint(8, 40)
        m, lines = random_linear_space(m, rng, tries=rng.randint(5, 150), maxsize=maxsize)
        if len(lines) <= 1:
            continue
        done += 1
        r = feasible(profiles_seq(m, lines, rule, rng))
        res[r] += 1
        if r is False and ex is None:
            ex = (m, [H for H in lines if len(H) > 2])
    print("regla", sys.argv[1], "| recta maxima", maxsize, "| resultados:", dict(res), "| ejemplo de falla:", ex)
