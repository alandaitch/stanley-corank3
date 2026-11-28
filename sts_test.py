"""Sistemas triples de Steiner con pesos: primer centro libre y despues borrado por peso.
Uso: python3 sts_test.py pesos_por_caso semilla
"""
import itertools
import random
import sys
import time
from heavyfirst import feasible_seq, heavy_sequence


def sts13():
    n = 13
    return n, sorted({tuple(sorted((x + g) % n for x in B)) for B in ([0, 1, 4], [0, 2, 7]) for g in range(n)})


def sts15():
    pts = list(range(1, 16))
    lines = set()
    for a, b in itertools.combinations(pts, 2):
        lines.add(tuple(sorted((a - 1, b - 1, (a ^ b) - 1))))
    return 15, sorted(lines)


if __name__ == "__main__":
    reps = int(sys.argv[1])
    rng = random.Random(int(sys.argv[2]))
    for name, (m, lines) in (("STS(13)", sts13()), ("STS(15)", sts15())):
        pairs = set()
        for H in lines:
            for p in itertools.combinations(H, 2):
                assert p not in pairs
                pairs.add(p)
        assert len(pairs) == m * (m - 1) // 2
        stats = {"pesado siempre": 0, "primero libre": 0, "falla": 0, "limite": 0}
        t0 = time.time()
        for _ in range(reps):
            kind = rng.choice(["perm", "ancho", "casi iguales"])
            if kind == "perm":
                a = rng.sample(range(1, 3 * m), m)
            elif kind == "ancho":
                a = rng.sample(range(1, 100000), m)
            else:
                a = rng.sample(range(1000, 1100), m)
            r = feasible_seq(m, lines, a, heavy_sequence(m, a, None), limit=3 * 10**6)
            if r:
                stats["pesado siempre"] += 1
                continue
            res = [feasible_seq(m, lines, a, heavy_sequence(m, a, f), limit=3 * 10**6) for f in range(m)]
            if any(res):
                stats["primero libre"] += 1
            elif r is None or any(x is None for x in res):
                stats["limite"] += 1
            else:
                stats["falla"] += 1
                print("   FALLA", name, a, flush=True)
        print(name, stats, "seg %.1f" % (time.time() - t0), flush=True)
