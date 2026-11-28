"""Verificacion independiente de pilas en tres direcciones.

Reconstruye el multicomplejo completo desde la traza y revisa:
ideal de orden, pureza y funcion de Hilbert igual al h-vector.
"""
import random
import sys
from canon2 import instance
from nested_check import hvec_closed, hvec_brute
from threeway import search3


def build(trace, R, a):
    """trace: lista desde el ultimo punto agregado hasta el primero. Devuelve las celdas."""
    cells = None
    for (q, d, e, f, cls) in trace:  # orden de agregado
        ws = [sum(a[p] for p in c) for c in cls]
        W = sum(ws)
        stair = set()
        low = 0
        for w in ws[:-1]:
            low += w
            for xe in range(W - low):
                for xf in range(low):
                    stair.add((xe, xf))
        new = set()
        for (xe, xf) in stair:
            for z in range(a[q]):
                t = [0, 0, 0]
                t[d], t[e], t[f] = z, xe, xf
                new.add(tuple(t))
        if cells:
            for c in cells:
                t = list(c)
                t[d] += a[q]
                new.add(tuple(t))
        cells = new
    return cells


def verify3(m, lines, a, trace, brute=False):
    n = sum(a)
    cells = build(trace, None, a)
    for c in cells:
        for i in range(3):
            if c[i]:
                t = list(c)
                t[i] -= 1
                assert tuple(t) in cells, "no es ideal de orden"
    hil = [0] * (n - 2)
    for c in cells:
        hil[sum(c)] += 1
    for c in cells:
        if sum(c) < n - 3:
            up = False
            for i in range(3):
                t = list(c)
                t[i] += 1
                if tuple(t) in cells:
                    up = True
            assert up, "no es puro"
    h = hvec_closed(m, lines, a)
    assert hil == h, ("Hilbert distinto", hil, h)
    if brute:
        assert h == hvec_brute(m, lines, a)
    return True


if __name__ == "__main__":
    mmax, amax, trials, seed = (int(v) for v in sys.argv[1:5])
    kind = sys.argv[5] if len(sys.argv) > 5 else "rand"
    rng = random.Random(seed)
    bad = lim = ok = 0
    for tr in range(trials):
        m, lines = instance(kind, mmax, rng)
        a = [rng.randint(1, amax) for _ in range(m)]
        seq = list(range(m))
        rng.shuffle(seq)
        try:
            r = search3(m, lines, a, seq, limit=3 * 10**5)
        except TimeoutError:
            lim += 1
            continue
        if r is None:
            bad += 1
            print("SIN PILA", [H for H in lines if len(H) > 2], a, seq)
            continue
        verify3(m, lines, a, r, brute=(sum(a) <= 12))
        ok += 1
    print(kind, "mmax", mmax, "amax", amax, "pruebas", trials, "verificadas", ok, "sin pila", bad, "limite", lim)
