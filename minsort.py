"""Pilas canonicas con pesos unitarios.

Un orden total de los puntos fija todo:
- Borra los puntos en ese orden.
- Ordena las clases de cada etapa con una regla fija (modo).
Modos: "min" ordena las clases por su punto minimo. "max" por su punto maximo.
"""
import itertools
import sys
from catalog3 import load_catalog, all_lines
from nested_check import verify


def masks(m, big):
    return [sum(1 << p for p in H) for H in all_lines(m, big)]


def trace_from_order(m, lmasks, order, mode):
    """Devuelve la traza de etapas (centro, clases en orden) o None si el rango es menor que 3."""
    trace = []
    R = (1 << m) - 1
    rank = {p: i for i, p in enumerate(order)}
    for s, q in enumerate(order):
        R &= ~(1 << q)
        bricks = []
        for L in lmasks:
            if L >> q & 1:
                B = L & R
                if B:
                    pts = [p for p in order[s + 1:] if B >> p & 1]
                    key = rank[pts[0]] if mode == "min" else rank[pts[-1]]
                    bricks.append((key, tuple(pts)))
        if len(bricks) < 2:
            return None if not trace else trace  # resto colineal con q: no deberia pasar
        bricks.sort()
        trace.append((q, [b for _, b in bricks]))
        # resto colineal: fin
        if any(not (R & ~L) for L in lmasks):
            return trace
    return None


def cuts_of(classes):
    out, tot = set(), 0
    for c in classes[:-1]:
        tot += len(c)
        out.add(tot)
    return out


def nested_unit(trace):
    prev = None
    for _, cls in trace:
        cuts = cuts_of(cls)
        if prev is not None and not all((l in prev) or (l + 1 in prev) for l in cuts):
            return False
        prev = cuts
    return True


def good_orders(m, lmasks, mode):
    for order in itertools.permutations(range(m)):
        tr = trace_from_order(m, lmasks, order, mode)
        if tr is not None and nested_unit(tr):
            yield order, tr


if __name__ == "__main__":
    mode = sys.argv[1]
    for m in range(int(sys.argv[2]), int(sys.argv[3]) + 1):
        cat = load_catalog(m)
        worst = None
        for idx, big in enumerate(cat):
            lines = all_lines(m, big)
            if len(lines) <= 1:
                continue
            lm = masks(m, big)
            cnt = 0
            first = None
            for order, tr in good_orders(m, lm, mode):
                if first is None:
                    first = (order, tr)
                    verify(m, lines, [1] * m, tr)
                cnt += 1
            if worst is None or cnt < worst[0]:
                worst = (cnt, idx, big)
        print("modo", mode, "m", m, "matroides", len(cat), "minimo de ordenes buenos", worst, flush=True)
