# Funciones comunes. Carga general_check y ayudas del programa de referencia.
import os, itertools
AQUI = os.path.dirname(os.path.abspath(__file__))
REF = os.path.join(os.path.dirname(AQUI), 'arreglos')
REAL = os.path.join(os.path.dirname(AQUI), 'realizar')
_c1 = open(os.path.join(REF, 'control_coordinador.py')).read().split("random.seed")[0]
exec(_c1)
_t = open(os.path.join(REF, 'control_coordinador2.py')).read()
exec(_t[_t.index("def general_check"):_t.index("random.seed(int")])
_t4 = open(os.path.join(REF, 'control_coordinador4.py')).read()
exec(_t4[_t4.index("def polymul"):_t4.rindex("random.seed(int")])


def lines_full(m, lines):
    """Completa con rectas de 2 puntos. Devuelve lista de frozensets."""
    L = [frozenset(l) for l in lines]
    cov = set()
    for l in L:
        for p in itertools.combinations(sorted(l), 2): cov.add(p)
    for p in itertools.combinations(range(m), 2):
        if p not in cov: L.append(frozenset(p))
    return L


def H_N(m, lines, w):
    return hvec_from_N(m, lines_full(m, lines), w)


def delete(m, lines, w, e):
    idx = [p for p in range(m) if p != e]
    re = {p: i for i, p in enumerate(idx)}
    nl = [frozenset(re[p] for p in l if p != e) for l in lines]
    nl = [l for l in nl if len(l) >= 3]
    return m - 1, nl, [w[p] for p in idx]


def classes(m, lines, w, e):
    """Masas de las clases de N/e (rectas por e, sin e)."""
    L = lines_full(m, lines)
    out = []
    for l in L:
        if e in l: out.append(sum(w[p] for p in l if p != e))
    return sorted(out)


def crossing_masses(apex, w, cL):
    g = {}
    for c, a in zip(apex, w):
        v = inter(cL, c)
        g[v] = g.get(v, 0) + a
    return sorted(g.values())


def H_A(apex, w):
    r = general_check(apex, w)
    return None if r is None else r[0]
