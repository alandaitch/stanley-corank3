"""Construccion por C5 general. Uso: python3 c5gen.py CASO SEG
CASO nofano4: no-Fano w=(1^6,4), e = 6.  CASO colazo: recta de 8 puntos (un peso 2) mas un coloop."""
import itertools, json, os, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib import hvec, FANO, check_cert
from buscar import climb
from c5 import masses_on_L, transversal
caso, seg = sys.argv[1], float(sys.argv[2])
t0 = time.time()
if caso == "colazo":
    big = [tuple(range(1, 9))]
    w = [1, 1, 1, 1, 2, 1, 1, 1, 1]
    h = hvec(9, big, w)
    # A: 8 rectas concurrentes en v = (0,0); L de peso 1 (el coloop)
    ws = [1, 1, 1, 2, 1, 1, 1, 1]
    cands = [(t, 0) for t in range(1, 9)] + [(0, t) for t in range(1, 9)] + [(-t, -t) for t in range(1, 9)]
    res = None
    import random
    random.seed(5)
    tries = 0
    while res is None and time.time() - t0 < seg:
        aps = random.sample(cands, 8)
        A = [(x, y, ws[i]) for i, (x, y) in enumerate(aps)]
        for X in range(-12, 13):
            for Y in range(-12, 13):
                L = (X, Y, 1)
                if (X, Y) in aps or not transversal(L, A):
                    continue
                tries += 1
                ok, info = check_cert(A + [L], h)
                if ok:
                    res = (A, L)
                    break
            if res:
                break
    print(json.dumps({"caso": caso, "h": h, "resultado": res, "L_probadas": tries, "segundos": round(time.time() - t0)}))
else:
    L7 = FANO[:-1]  # quita (2,4,5)
    w = [1, 1, 1, 1, 1, 1, 4]
    h = hvec(7, L7, w)
    keep = [0, 1, 2, 3, 4, 5]
    big = [L for L in L7 if 6 not in L]
    hd = hvec(6, big, [1] * 6)
    s, tried, res = 200, 0, None
    while time.time() - t0 < seg and res is None:
        s += 1
        A, ev = climb(hd, 6, 4, seed=s, G=8)
        if not A:
            continue
        tried += 1
        xs = [x for x, _, _ in A]; ys = [y for _, y, _ in A]
        for X in range(min(xs) - 6, max(xs) + 7):
            for Y in range(min(ys) - 6, max(ys) + 7):
                L = (X, Y, 4)
                if transversal(L, A) and sorted(masses_on_L(A, L)) == [2, 2, 2]:
                    res = (A, L, check_cert(A + [L], h)[0]); break
            if res:
                break
    print(json.dumps({"caso": caso, "h": h, "h_borrado": hd, "A_probados": tried, "resultado": res, "segundos": round(time.time() - t0)}))
