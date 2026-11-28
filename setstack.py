"""Pilas en tres direcciones con condicion conjuntista (sin pesos).

Estado: familia de 3-coloraciones (A_0, A_1, A_2) de los puntos actuales, como mascaras.
Agregar q en la direccion d, con orientacion (e, f) y un orden de las clases de q:
  para cada coloracion debe existir un corte (L, U) con A_f dentro de L y A_e dentro de U.
Equivale a: ninguna clase toca A_e y A_f a la vez, y las clases que tocan A_f van antes.
Nuevas coloraciones: las viejas con q en el color d, y ({q}, U, L) por cada corte.
Si existe, sirve para TODOS los pesos.
"""
import itertools
import random
import sys
from activity import line_table
from nested import classes_through, collinear


def mask(pts):
    r = 0
    for p in pts:
        r |= 1 << p
    return r


def orders_for(fam, cm, e, f, cap=50):
    """Genera ordenes de clases que cumplen las precedencias. Devuelve listas de indices."""
    k = len(cm)
    before = [0] * k  # before[i] = mascara de clases que deben ir antes que i
    for A in fam:
        tf = [i for i in range(k) if cm[i] & A[f]]
        te = [i for i in range(k) if cm[i] & A[e]]
        if set(tf) & set(te):
            return []
        for i in te:
            for j in tf:
                before[i] |= 1 << j
    out = []

    def rec(seq, used):
        if len(out) >= cap:
            return
        if len(seq) == k:
            out.append(list(seq))
            return
        for i in range(k):
            if not used >> i & 1 and (before[i] & ~used) == 0:
                seq.append(i)
                rec(seq, used | (1 << i))
                seq.pop()

    rec([], 0)
    return out


def search_set(m, lines, seq, limit=3 * 10**5, cap=50):
    tab = line_table(m, lines)
    Q = frozenset(range(m))
    dele = []
    for j in seq:
        if collinear(Q, tab):
            break
        dele.append(j)
        Q = Q - {j}
    R = Q
    nodes = [0]

    def rec(t, cur, fam):
        nodes[0] += 1
        if nodes[0] > limit:
            raise TimeoutError
        if t < 0:
            return [], fam
        q = dele[t]
        Qt = cur | {q}
        cls = classes_through(Qt, q, tab)
        cm = [mask(c) for c in cls]
        for d in (0, 1, 2):
            others = [x for x in (0, 1, 2) if x != d]
            for (e, f) in ((others[0], others[1]), (others[1], others[0])):
                for od in orders_for(fam, cm, e, f, cap):
                    new = []
                    for A in fam:
                        B = list(A)
                        B[d] |= 1 << q
                        new.append(tuple(B))
                    low = 0
                    full = mask(cur)
                    for i in od[:-1]:
                        low |= cm[i]
                        B = [0, 0, 0]
                        B[d] = 1 << q
                        B[f] = low
                        B[e] = full & ~low
                        new.append(tuple(B))
                    r = rec(t - 1, Qt, new)
                    if r is not None:
                        return [(q, d, e, f, [tuple(cls[i]) for i in od])] + r[0], r[1]
                if not fam:
                    break
            if not fam:
                break
        return None

    return rec(len(dele) - 1, R, [])


if __name__ == "__main__":
    from canon2 import instance
    mmax, trials, seed = (int(v) for v in sys.argv[1:4])
    kind = sys.argv[4] if len(sys.argv) > 4 else "rand"
    rng = random.Random(seed)
    bad = lim = 0
    ex = None
    for tr in range(trials):
        m, lines = instance(kind, mmax, rng)
        seq = list(range(m))
        rng.shuffle(seq)
        try:
            r = search_set(m, lines, seq)
        except TimeoutError:
            lim += 1
            continue
        if r is None:
            bad += 1
            if ex is None:
                ex = ([H for H in lines if len(H) > 2], seq)
    print(kind, "mmax", mmax, "pruebas", trials, "sin pila conjuntista:", bad, "limite:", lim, "ej:", ex)
