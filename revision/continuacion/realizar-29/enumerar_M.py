"""Tarea 2: todos los h de (N, a), N simple de rango 3 con 3..n puntos, pesos de suma n."""
import itertools
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib import hvec, load_cat


def compositions(n, k):
    for c in itertools.combinations(range(1, n), k - 1):
        b = (0,) + c + (n,)
        yield [b[i + 1] - b[i] for i in range(k)]


def main():
    nmax = int(sys.argv[1]) if len(sys.argv) > 1 else 9
    out = {}
    for n in range(5, nmax + 1):
        S = set()
        for m in range(3, n + 1):
            for big in load_cat(m):
                for w in compositions(n, m):
                    S.add(tuple(hvec(m, big, w)))
        out[str(n)] = sorted(S)
        print(n, len(S), "con h1=3:", sum(1 for h in S if len(h) > 1 and h[1] == 3), flush=True)
    json.dump(out, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "M_n.json"), "w"))


if __name__ == "__main__":
    main()
