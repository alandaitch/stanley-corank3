"""Barrido: para una matroide simple S de rango 3 y tamanos de clase a,
calcula h(M) con M = (S engrosada)* y busca un ideal de orden puro."""
import subprocess, sys, itertools, time
from hvec import hvec_formula, FANO

SOLVER = "./pure3"


def solve(h, limit=20000000):
    r = len(h) - 1
    out = subprocess.run([SOLVER, str(r)] + [str(x) for x in h] + [str(limit)], capture_output=True, text=True).stdout.strip()
    return out


def compositions_sorted_classes(n, m, amax):
    """Todas las tuplas a en [1..amax]^m con suma n."""
    def rec(k, rem):
        if k == m - 1:
            if 1 <= rem <= amax:
                yield (rem,)
            return
        for v in range(1, min(amax, rem - (m - k - 1)) + 1):
            for rest in rec(k + 1, rem - v):
                yield (v,) + rest
    return rec(0, n)


def canon(a, autos):
    return min(tuple(a[p[i]] for i in range(len(a))) for p in autos)


def automorphisms(m, lines):
    ls = {frozenset(L) for L in lines}
    res = []
    for p in itertools.permutations(range(m)):
        if all(frozenset(p[x] for x in L) in ls for L in lines):
            res.append(p)
    return res


if __name__ == "__main__":
    name = sys.argv[1]
    nmin = int(sys.argv[2]); nmax = int(sys.argv[3])
    limit = int(sys.argv[4]) if len(sys.argv) > 4 else 20000000
    import catalog
    m, lines = catalog.MATROIDS[name]
    autos = automorphisms(m, lines)
    print("matroide", name, "puntos", m, "lineas", len(lines), "automorfismos", len(autos), flush=True)
    for n in range(nmin, nmax + 1):
        seen = set()
        stats = {"SAT": 0, "UNSAT": 0, "LIMITE": 0}
        t0 = time.time()
        for a in compositions_sorted_classes(n, m, n):
            ca = canon(a, autos)
            if ca in seen:
                continue
            seen.add(ca)
            h = hvec_formula(m, lines, list(ca))
            out = solve(h, limit)
            key = out.split()[0]
            stats[key] = stats.get(key, 0) + 1
            if key != "SAT":
                print("  n=%d a=%s h=%s -> %s" % (n, ca, h, out), flush=True)
        print("n=%d clases=%d %s tiempo=%.1fs" % (n, len(seen), stats, time.time() - t0), flush=True)
