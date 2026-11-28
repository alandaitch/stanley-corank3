"""Busca una pila de escaleras anidadas para una matroide de rango 3 con pesos.

Etapa: conjunto Q de rango 3. Se elige un punto j de Q.
Clases: rectas por j dentro de Q, sin j. Peso: masa de la clase.
Escalera: sumas parciales propias del orden de las clases.
Anidamiento: cada suma parcial l' de la etapa nueva necesita una suma l
de la etapa anterior con l' <= l <= l' + a_j.
"""
import itertools
import random
import sys
from activity import CATALOG, line_table


def classes_through(Q, j, tab):
    groups = {}
    for p in Q:
        if p != j:
            groups.setdefault(tab[j][p], []).append(p)
    return list(groups.values())


def collinear(Q, tab):
    Q = list(Q)
    if len(Q) <= 2:
        return True
    l0 = tab[Q[0]][Q[1]]
    return all(tab[Q[0]][p] == l0 for p in Q[2:])


def orders_ok(ws, allowed):
    """Genera los ordenes de pesos con todas las sumas parciales propias en allowed.

    allowed = None significa sin restriccion. Devuelve tuplas de indices.
    """
    d = len(ws)
    res = []

    def rec(seq, used, tot):
        if len(seq) == d:
            res.append(tuple(seq))
            return
        for i in range(d):
            if not used & (1 << i):
                nt = tot + ws[i]
                if len(seq) + 1 < d and allowed is not None and nt not in allowed:
                    continue
                seq.append(i)
                rec(seq, used | (1 << i), nt)
                seq.pop()

    rec([], 0, 0)
    return res


def search(m, lines, a, limit=10**7, first_choices=None):
    tab = line_table(m, lines)
    nodes = [0]

    def rec(Q, prev, trace):
        nodes[0] += 1
        if nodes[0] > limit:
            raise TimeoutError
        cands = sorted(Q) if (first_choices is None or prev is not None) else first_choices
        for j in cands:
            cls = classes_through(Q, j, tab)
            if len(cls) < 2:
                continue  # Q no tiene rango 3 desde j
            ws = [sum(a[p] for p in c) for c in cls]
            if prev is None:
                allowed = None
            else:
                allowed = set()
                for l in prev:
                    for v in range(l - a[j], l + 1):
                        allowed.add(v)
            seen = set()
            for od in orders_ok(ws, allowed):
                sums = []
                tot = 0
                for i in od[:-1]:
                    tot += ws[i]
                    sums.append(tot)
                key = tuple(sums)
                if key in seen:
                    continue
                seen.add(key)
                Q2 = Q - {j}
                step = (j, [tuple(cls[i]) for i in od])
                if collinear(Q2, tab):
                    return trace + [step]
                r = rec(Q2, set(sums), trace + [step])
                if r is not None:
                    return r
        return None

    return rec(frozenset(range(m)), None, [])


if __name__ == "__main__":
    name = sys.argv[1]
    amax = int(sys.argv[2])
    trials = int(sys.argv[3])
    seed = int(sys.argv[4]) if len(sys.argv) > 4 else 1
    m, lines = CATALOG[name]
    rng = random.Random(seed)
    bad = 0
    for tr in range(trials):
        a = [rng.randint(1, amax) for _ in range(m)]
        try:
            r = search(m, lines, a)
        except TimeoutError:
            print("LIMITE", a)
            continue
        if r is None:
            bad += 1
            print("SIN PILA", name, a)
    print(name, "amax", amax, "pruebas", trials, "sin pila:", bad)
