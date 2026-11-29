"""Tarea 5: ataque a la Conjetura R con objetivos duros de masa 10 y 11.
Uso: python3 ataque.py GRUPO SEG_POR_OBJETIVO"""
import itertools
import json
import os
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib import hvec, FANO, AG23, load_cat
from buscar import climb

HERE = os.path.dirname(os.path.abspath(__file__))


def pg23():
    pts = []
    for v in itertools.product(range(3), repeat=3):
        if any(v):
            f = next(x for x in v if x)
            inv = 1 if f == 1 else 2
            w = tuple((x * inv) % 3 for x in v)
            if w not in pts:
                pts.append(w)
    lines = []
    for L in pts:
        S = tuple(i for i, p in enumerate(pts) if sum(a * b for a, b in zip(L, p)) % 3 == 0)
        lines.append(S)
    return pts, lines


def restrict(m, lines, keep):
    idx = {p: i for i, p in enumerate(keep)}
    big = []
    for L in lines:
        S = tuple(idx[p] for p in L if p in idx)
        if len(S) >= 3:
            big.append(S)
    return len(keep), big


def objetivos(grupo):
    out = []
    if grupo == "A":
        _, L = pg23()
        # PG(2,3) menos 3 puntos: colineales / triangulo; menos 2 puntos
        l0 = L[0]
        rest = [p for p in range(13) if p not in l0[:3]]
        out.append(("PG(2,3) - 3 colineales, w=1", restrict(13, L, rest), None))
        tri = [l0[0], l0[1]] + [p for p in L[1] if p not in l0][:1]
        rest = [p for p in range(13) if p not in tri]
        out.append(("PG(2,3) - triangulo, w=1", restrict(13, L, rest), None))
        rest = [p for p in range(13) if p not in l0[:2]]
        out.append(("PG(2,3) - 2 puntos, w=1 (n=11)", restrict(13, L, rest), None))
        out.append(("AG(2,3) w=(2,1^8)", (9, AG23), [2] + [1] * 8))
        out.append(("AG(2,3) w=(2,2,1^7)", (9, AG23), [2, 2] + [1] * 7))
        out.append(("AG(2,3) w=(3,1^8)", (9, AG23), [3] + [1] * 8))
    else:
        out.append(("Fano w=(4,1^6)", (7, FANO), [4] + [1] * 6))
        out.append(("Fano w=(3,2,1^5)", (7, FANO), [3, 2] + [1] * 5))
        out.append(("Fano w=(2,2,2,1^4) recta", (7, FANO), [2, 2, 2, 1, 1, 1, 1]))
        out.append(("Fano w=(2,2,1,2,1,1,1) triangulo", (7, FANO), [2, 2, 1, 2, 1, 1, 1]))
        out.append(("Fano w=(3,3,1^5)", (7, FANO), [3, 3] + [1] * 5))
        cat10 = load_cat(10)
        dense = sorted(cat10, key=lambda b: -sum(len(x) * (len(x) - 1) for x in b))[:2]
        for b in dense:
            out.append(("cat10 densa %s" % (b,), (10, b), None))
        cat9 = load_cat(9)
        d9 = sorted(cat9, key=lambda b: -sum(len(x) * (len(x) - 1) for x in b))[1]
        out.append(("cat9 densa %s w=(2,1^8)" % (d9,), (9, d9), [2] + [1] * 8))
    res = []
    for name, (m, big), w in out:
        w = w or [1] * m
        res.append((name, m, big, w, hvec(m, big, w)))
    return res


def main():
    grupo, seg = sys.argv[1], float(sys.argv[2])
    f = open(os.path.join(HERE, "ataque_%s.jsonl" % grupo), "w")
    for name, m, big, w, h in objetivos(grupo):
        t0 = time.time()
        arr, ev = climb(h, sum(w), seg, seed=1, G=8)
        r = {"nombre": name, "n": sum(w), "h": h, "arreglo": arr, "evaluados": ev,
             "segundos": round(time.time() - t0, 1)}
        print(json.dumps(r), flush=True)
        f.write(json.dumps(r) + "\n")
        f.flush()


if __name__ == "__main__":
    main()
