"""Prueba ordenes canonicos de clases (sin busqueda) con una regla de borrado.

Orden de clases: funcion de los pesos de clase. La clase del proximo punto es C*.
"""
import itertools
import random
import sys
from activity import line_table
from forced import random_linear_space
from pgplanes import pg2, restrict
from nested import classes_through, collinear
from rules import RULES


def order_classes(ws, star, mode):
    """Devuelve la lista de indices de clases en el orden canonico."""
    idx = list(range(len(ws)))
    if mode == "inc":
        return sorted(idx, key=lambda i: ws[i])
    if mode == "dec":
        return sorted(idx, key=lambda i: -ws[i])
    rest = [i for i in idx if i != star]
    if mode == "star-inc":
        return ([star] if star is not None else []) + sorted(rest, key=lambda i: ws[i])
    if mode == "star-dec":
        return ([star] if star is not None else []) + sorted(rest, key=lambda i: -ws[i])
    if mode == "inc-star":
        return sorted(rest, key=lambda i: ws[i]) + ([star] if star is not None else [])
    if mode == "dec-star":
        return sorted(rest, key=lambda i: -ws[i]) + ([star] if star is not None else [])
    raise ValueError(mode)


def run(m, lines, a, rule, mode):
    """Devuelve True si alguna eleccion de la regla da una pila con el orden canonico."""
    tab = line_table(m, lines)
    cand = RULES[rule]

    def breaks(Q, j, nxt):
        cls = classes_through(Q, j, tab)
        ws = [sum(a[p] for p in c) for c in cls]
        star = None
        if nxt is not None:
            star = next(i for i, c in enumerate(cls) if nxt in c)
        od = order_classes(ws, star, mode)
        s, t = [], 0
        for i in od[:-1]:
            t += ws[i]
            s.append(t)
        return s

    def rec(Q, j):
        """j ya elegido para borrar de Q. Prueba cada proximo punto permitido."""
        Q2 = Q - {j}
        if collinear(Q2, tab):
            return True
        for jp in cand(Q2, a, tab):
            B = breaks(Q, j, jp)
            Q3 = Q2 - {jp}
            if collinear(Q3, tab):
                Bp_list = [breaks(Q2, jp, None)]
                nxts = [None]
            else:
                nxts = cand(Q3, a, tab)
                Bp_list = [breaks(Q2, jp, x) for x in nxts]
            for Bp in Bp_list:
                if all(any(bp <= b <= bp + a[jp] for b in B) for bp in Bp):
                    if rec(Q2, jp):
                        return True
        return False

    Q = frozenset(range(m))
    return any(rec(Q, j) for j in cand(Q, a, tab))


if __name__ == "__main__":
    rule, mode = sys.argv[1], sys.argv[2]
    mmax, amax, trials, seed = (int(v) for v in sys.argv[3:7])
    rng = random.Random(seed)
    bad = shown = 0
    for tr in range(trials):
        m = rng.randint(5, mmax)
        m, lines = random_linear_space(m, rng, tries=rng.randint(2, 40), maxsize=rng.randint(3, 6))
        a = [rng.randint(1, amax) for _ in range(m)]
        if not run(m, lines, a, rule, mode):
            bad += 1
            if shown < 2:
                shown += 1
                print("FALLA", m, [H for H in lines if len(H) > 2], a)
    print(rule, mode, "mmax", mmax, "amax", amax, "pruebas", trials, "fallas", bad)
