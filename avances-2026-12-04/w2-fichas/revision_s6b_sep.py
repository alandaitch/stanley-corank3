"""revision_s6b_sep: control del Teorema SEP (§6.15) y de sus Notas.

Autor: Claude Opus 5.5 (IA). 5 de diciembre de 2026. Ningún humano lo revisó.
Escrito desde el texto, sin leer pesos_separados.py.
Geometrías: subconjuntos de PG(2,2), PG(2,3) y PG(2,5) (rectas de 3, 4 y 6
puntos) y configuraciones L ∪ R propias (L puede tener 6 o más puntos).
Orden p_1..p_n al azar (no decreciente). Pesos: p_1 y los puntos después de
p_m al azar (hasta 40); las ventanas p_m, ..., p_2 se fijan de atrás hacia
adelante con (SEP) en igualdad (holgura 0) o con holgura 1..2.
Regla de §6.15 con el resto de las clases en orden al azar.
Control negativo: una ventana baja 1 por debajo de (SEP).
Uso: python3 revision_s6b_sep.py [semilla] [instancias]
"""
import random
import sys
import time
from itertools import permutations
from revision_s6b_lib import ag, sub_pg, config_LR, Geom, masa

SEED = int(sys.argv[1]) if len(sys.argv) > 1 else 1
NINST = int(sys.argv[2]) if len(sys.argv) > 2 else 3000
FULLMAX = 90
rng = random.Random(SEED)


def indice_m(geo, order):
    n = len(order)
    for s in range(n):
        if geo.collinear(order[s + 1:]):
            return s + 1  # 1-indexado
    raise AssertionError


def necesidad(geo, order, a, j):
    """max a(l ∩ N_{j+1}) sobre rectas l por p_{j-1} sin p_j (1-indexado)."""
    p_prev, p_j = order[j - 2], order[j - 1]
    Nj1 = set(order[j:])
    best = 0
    for l in geo.lines:
        if p_prev in l and p_j not in l:
            best = max(best, sum(a[x] for x in l & Nj1))
    return best


def sep_vale(geo, order, a, m):
    return all(necesidad(geo, order, a, j) <= a[order[j - 1]] + 1 for j in range(2, m + 1))


def pesos_sep(geo, order, m, holg):
    a = {}
    for x in order[m:]:
        a[x] = rng.randint(1, rng.choice([3, 10, 40]))
    a[order[0]] = rng.randint(1, 40)
    for j in range(m, 1, -1):
        need = necesidad(geo, order, a, j)
        h = 0 if rng.random() < holg else rng.randint(1, 2)
        a[order[j - 1]] = max(1, need - 1) + h
    return a


def pila_regla(geo, order, m):
    Q = set(geo.points)
    stages = []
    Yprev = None
    for s in range(1, m + 1):
        q = order[s - 1]
        cl = geo.classes(Q, q)
        rng.shuffle(cl)
        if Yprev:
            assert Yprev in cl, "Y_{s-1} no es clase"
        if s < m:
            nxt = order[s]
            D = [c for c in cl if nxt in c][0]
            last = D
            w = lambda c: sum(A[x] for x in c)
            if Yprev and Yprev != D and w(Yprev) > w(D):
                last = Yprev
            Y = frozenset(D - {nxt})
        else:
            last = Yprev if Yprev else None
            Y = None
        if last is not None:
            cl.remove(last)
            cl.append(last)
        stages.append((q, cl))
        Q.discard(q)
        Yprev = Y if Y else None
    return stages


def geometria():
    t = rng.random()
    if t < 0.25:
        return sub_pg(2, rng.randint(5, 7), rng), "PG2"
    if t < 0.6:
        return sub_pg(3, rng.randint(5, 9), rng), "PG3"
    if t < 0.8:
        return sub_pg(5, rng.randint(6, 10), rng), "PG5"
    geo, L, R, virt = config_LR(rng.randint(3, 5), rng, nfree=rng.choice([0, 2, 4]))
    return geo, "LR"


t0 = time.time()
st = dict(inst=0, fallas=0, full=0, full_fallas=0, igualdad=0, recta4=0, Y1=0, excep=0)
porgeo = {}
neg = dict(inst=0, fallas=0)
for i in range(NINST):
    geo, tipo = geometria()
    order = geo.points[:]
    rng.shuffle(order)
    m = indice_m(geo, order)
    if m < 2:
        continue
    A = pesos_sep(geo, order, m, holg=0.7)
    assert sep_vale(geo, order, A, m)
    st["inst"] += 1
    porgeo[tipo] = porgeo.get(tipo, 0) + 1
    st["igualdad"] += any(necesidad(geo, order, A, j) == A[order[j - 1]] + 1 for j in range(2, m + 1))
    st["recta4"] += any(len(l) >= 4 for l in geo.lines)
    stg = pila_regla(geo, order, m)
    # estadística: excepciones y a(Y_s) = 1
    for s in range(1, m):
        D = [c for c in stg[s - 1][1] if order[s] in c][0]
        Y = D - {order[s]}
        if Y and sum(A[x] for x in Y) == 1:
            st["Y1"] += 1
        if stg[s - 1][1][-1] != D:
            st["excep"] += 1
    ok, msg = ag.check_1axis(geo, A, stg)
    if not ok:
        st["fallas"] += 1
        print("FALLA", tipo, order, A, msg, [sorted(l) for l in geo.lines if len(l) > 2])
        continue
    if masa(A, geo) <= FULLMAX:
        st["full"] += 1
        okf, msgf = ag.full_check_1axis(geo, A, stg)
        if not okf:
            st["full_fallas"] += 1
            print("FALLA FULL", tipo, order, A, msgf)
    # negativo: bajar una ventana con need-1 >= 2 a need-2
    js = [j for j in range(2, m + 1) if necesidad(geo, order, A, j) - 2 >= 1
          and A[order[j - 1]] == necesidad(geo, order, A, j) - 1]
    if js:
        j = rng.choice(js)
        B = dict(A)
        B[order[j - 1]] -= 1
        A, A_ok = B, A
        neg["inst"] += 1
        stg2 = pila_regla(geo, order, m)
        if not ag.check_1axis(geo, B, stg2)[0]:
            neg["fallas"] += 1
        A = A_ok
print("SEP:", st, porgeo, "tiempo %.1fs" % (time.time() - t0))
print("NEGATIVO (SEP violada por 1 en una ventana):", neg)

# Notas: caso unitario con rectas de <= 3 puntos, todos los órdenes
t1 = time.time()
un = dict(geos=0, ordenes=0, sep_falla=0, pila_falla=0)
for i in range(40):
    if i % 2 == 0:
        geo = sub_pg(2, rng.randint(5, 7), rng)
    else:
        geo, L, R, virt = config_LR(rng.randint(3, 4), rng, nfree=0)
        if any(len(l) > 3 for l in geo.lines) or len(geo.points) > 7:
            continue
    un["geos"] += 1
    A = {p: 1 for p in geo.points}
    for order in permutations(geo.points):
        order = list(order)
        m = indice_m(geo, order)
        un["ordenes"] += 1
        if not sep_vale(geo, order, A, m):
            un["sep_falla"] += 1
        elif m >= 2 and not ag.check_1axis(geo, A, pila_regla(geo, order, m))[0]:
            un["pila_falla"] += 1
print("UNITARIO rectas<=3:", un, "tiempo %.1fs" % (time.time() - t1))
# unitario con una recta de 4 puntos: (SEP) puede fallar
geo4 = Geom(["a", "b", "c", "d", "e"], [["a", "b", "c", "d"]])
A = {p: 1 for p in geo4.points}
print("UNITARIO recta de 4: orden e,a,b,c,d -> SEP vale:",
      sep_vale(geo4, ["e", "a", "b", "c", "d"], A, indice_m(geo4, ["e", "a", "b", "c", "d"])),
      "; orden a,e,b,c,d -> SEP vale:",
      sep_vale(geo4, ["a", "e", "b", "c", "d"], A, indice_m(geo4, ["a", "e", "b", "c", "d"])))

# Notas: caso superincreciente
t2 = time.time()
sup = dict(inst=0, sep_falla=0, pila_falla=0, full=0, full_fallas=0)
for i in range(NINST // 3):
    geo, tipo = geometria()
    order = geo.points[:]
    rng.shuffle(order)
    m = indice_m(geo, order)
    if m < 2:
        continue
    A = {x: rng.randint(1, 3) for x in order}
    for j in range(len(order) - 1, 0, -1):   # a(p_j) >= a(N_{j+1}) - 1
        cola = sum(A[x] for x in order[j:])
        A[order[j - 1]] = max(1, cola - 1 + rng.choice([0, 0, 1]))
    if masa(A, geo) > 10 ** 6:
        continue
    sup["inst"] += 1
    if not sep_vale(geo, order, A, m):
        sup["sep_falla"] += 1
        continue
    stg = pila_regla(geo, order, m)
    if not ag.check_1axis(geo, A, stg)[0]:
        sup["pila_falla"] += 1
    elif masa(A, geo) <= FULLMAX:
        sup["full"] += 1
        sup["full_fallas"] += not ag.full_check_1axis(geo, A, stg)[0]
print("SUPERINCRECIENTE:", sup, "tiempo %.1fs" % (time.time() - t2))
