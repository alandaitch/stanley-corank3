"""Prueba reglas deterministas de borrado con clases ordenadas por minimo o maximo.

Pesos unitarios. Cada regla elige el proximo centro dentro del conjunto actual Q.
Los empates y el orden de la recta final se sortean.
Uso: python3 ruletest.py m muestras [modo]
"""
import random
import sys
from catalog3 import load_catalog, all_lines
from minsort import masks, trace_from_order, nested_unit


def popc(x):
    return bin(x).count("1")


def profile(q, Q, lmasks):
    """Tamanos de las clases de q dentro de Q, de mayor a menor."""
    R = Q & ~(1 << q)
    return sorted((popc(L & R) for L in lmasks if (L >> q & 1) and (L & R)), reverse=True)


RULES = {
    "gradomax": lambda q, Q, lm: len(profile(q, Q, lm)),
    "gradomin": lambda q, Q, lm: -len(profile(q, Q, lm)),
    "perfilmin": lambda q, Q, lm: tuple(-x for x in profile(q, Q, lm)),
    "perfilmax": lambda q, Q, lm: tuple(profile(q, Q, lm)),
    "largasmin": lambda q, Q, lm: -sum(1 for x in profile(q, Q, lm) if x >= 3),
    "libre": lambda q, Q, lm: 0,
}


def random_order(m, lmasks, rule, rng):
    Q = (1 << m) - 1
    order = []
    while True:
        if any(not (Q & ~L) for L in lmasks):
            tail = [p for p in range(m) if Q >> p & 1]
            rng.shuffle(tail)
            return order + tail
        pts = [p for p in range(m) if Q >> p & 1]
        keys = {p: RULES[rule](p, Q, lmasks) for p in pts}
        best = max(keys.values())
        q = rng.choice([p for p in pts if keys[p] == best])
        order.append(q)
        Q &= ~(1 << q)


if __name__ == "__main__":
    m = int(sys.argv[1])
    samples = int(sys.argv[2])
    mode = sys.argv[3] if len(sys.argv) > 3 else "min"
    cat = load_catalog(m)
    rng = random.Random(1)
    for rule in RULES:
        zero, full, tot_good, tot = 0, 0, 0, 0
        worst = None
        for idx, big in enumerate(cat):
            if len(all_lines(m, big)) <= 1:
                continue
            lm = masks(m, big)
            good = 0
            for _ in range(samples):
                order = random_order(m, lm, rule, rng)
                tr = trace_from_order(m, lm, order, mode)
                if tr is not None and nested_unit(tr):
                    good += 1
            tot_good += good
            tot += samples
            if good == 0:
                zero += 1
                if worst is None:
                    worst = (idx, big)
            if good == samples:
                full += 1
        print("m", m, "modo", mode, "regla", rule, "| sin orden bueno:", zero, "| todos buenos:", full,
              "| fraccion buena: %.3f" % (tot_good / tot), "| ejemplo:", worst, flush=True)
