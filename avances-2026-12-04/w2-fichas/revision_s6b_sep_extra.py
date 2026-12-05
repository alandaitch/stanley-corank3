"""revision_s6b_sep_extra: dos preguntas laterales sobre SEP (§6.15).

Autor: Claude Opus 5.5 (IA). 5 de diciembre de 2026. Ningún humano lo revisó.
1. ¿Hace falta la excepción? Misma generación que revision_s6b_sep, regla sin
   excepción (siempre D_s última).
2. Con L ∪ R y orden "R primero, decreciente desde r_2": cuenta instancias con
   (SEP) y sin la condición (C) de RS1. Muestra que SEP no pide (C).
Uso: python3 revision_s6b_sep_extra.py [semilla] [instancias]
"""
import random
import sys
import revision_s6b_sep as S
from revision_s6b_lib import ag, config_LR

SEED = int(sys.argv[1]) if len(sys.argv) > 1 else 5
NINST = int(sys.argv[2]) if len(sys.argv) > 2 else 3000
rng = random.Random(SEED)
S.rng = rng


def pila_sin_excepcion(geo, order, m):
    Q = set(geo.points)
    out = []
    Yprev = None
    for s in range(1, m + 1):
        q = order[s - 1]
        cl = geo.classes(Q, q)
        rng.shuffle(cl)
        if s < m:
            D = [c for c in cl if order[s] in c][0]
            cl.remove(D)
            cl.append(D)
            Yprev = frozenset(D - {order[s]}) or None
        elif Yprev:
            cl.remove(Yprev)
            cl.append(Yprev)
        out.append((q, cl))
        Q.discard(q)
    return out


r1 = dict(inst=0, fallas=0)
ej = None
for i in range(NINST):
    geo, tipo = S.geometria()
    order = geo.points[:]
    rng.shuffle(order)
    m = S.indice_m(geo, order)
    if m < 2:
        continue
    A = S.pesos_sep(geo, order, m, holg=0.7)
    r1["inst"] += 1
    if not ag.check_1axis(geo, A, pila_sin_excepcion(geo, order, m))[0]:
        r1["fallas"] += 1
        if ej is None or sum(A.values()) < sum(ej[2].values()):
            ej = (tipo, order, A, [sorted(l) for l in geo.lines if len(l) > 2])
print("SIN EXCEPCION:", r1)
if ej:
    print("  ejemplo de menor masa:", ej)

# 2. SEP sin (C)
r2 = dict(inst=0, sep=0, sep_sin_C=0, pila_ok=0)
for i in range(NINST):
    k = rng.randint(4, 6)
    geo, L, R, virt = config_LR(k, rng)
    a = {r: rng.randint(3, 9) for r in R}
    a.update({u: rng.randint(1, 4) for u in L})
    rest = R[1:]
    rest.sort(key=lambda r: -a[r])
    order = [R[0]] + rest + L
    m = S.indice_m(geo, order)
    assert m == k
    r2["inst"] += 1
    if not S.sep_vale(geo, order, a, m):
        continue
    r2["sep"] += 1
    sig = order[:k]
    Ls = set(L)

    def u_de(s):  # u_s, 1-indexado: punto de L en la recta r_s r_{s+1}
        l = [x for x in geo.lines if sig[s - 1] in x and sig[s] in x][0]
        z = l & Ls
        return next(iter(z)) if z else None
    C = True
    for s in range(1, k - 1):
        u = u_de(s)
        if u is not None:
            u2 = u_de(s + 1)
            D1 = a[sig[s + 1]] + (a[u2] if u2 else 0)
            if a[u] > D1:
                C = False
    if not C:
        r2["sep_sin_C"] += 1
        S.A = a
        if ag.check_1axis(geo, a, S.pila_regla(geo, order, m))[0]:
            r2["pila_ok"] += 1
print("SEP sin (C) de RS1:", r2)
