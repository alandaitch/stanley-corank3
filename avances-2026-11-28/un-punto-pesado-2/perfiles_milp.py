"""I1 numerico con programacion entera, perfiles libres grandes.

h de N(1) desde el perfil: coeficientes de grado <= n-3 de
(1 - sum_{|L|>=3} y^{n-|L|}) / (1-y)^3.
Uso: python3 perfiles_milp.py N semilla Wmin Wmax
"""
import json
import os
import random
import sys
import time
from math import comb

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, "..", "estrategia"))
import milp  # noqa: E402


def h_de_perfil(rayos, ext):
    W = sum(rayos)
    n = W + 1
    d = n - 3
    num = [0] * (n + 1)
    num[0] = 1
    for g in rayos:
        if g + 1 >= 3:
            num[n - g - 1] -= 1
    for l in ext:
        num[n - l] -= 1
    s = num[:]
    for _ in range(3):
        acc, out = 0, []
        for c in s:
            acc += c
            out.append(acc)
        s = out
    return s[:d + 1]


def i1_num(rayos, ext, tiempo=300, fines=(2,)):
    h = h_de_perfil(rayos, ext)
    W = sum(rayos)
    for Wk in fines:
        r, pts = milp.buscar_pve(h, [1] * (W + 1 - Wk), tiempo=tiempo, piso0=list(rayos))
        if r != "no":
            return r, Wk
    return "no", None


def gen(rng, Wmin, Wmax):
    while True:
        t = rng.randint(3, 8)
        rayos = sorted((rng.randint(1, 9) for _ in range(t)), reverse=True)
        if Wmin <= sum(rayos) <= Wmax:
            break
    pares = sum(rayos[i] * rayos[j] for i in range(t) for j in range(i + 1, t))
    ext, resto = [], pares
    corte = rng.random() * 0.3
    while True:
        ops = [l for l in range(3, t + 1) if comb(l, 2) <= resto]
        if not ops or rng.random() < corte * 0.1:
            break
        l = max(ops) if rng.random() < 0.7 else rng.choice(ops)
        ext.append(l)
        resto -= comb(l, 2)
    return tuple(rayos), tuple(sorted(ext, reverse=True))


def main():
    N, sem, Wmin, Wmax = map(int, sys.argv[1:5])
    rng = random.Random(sem)
    res = {"si": 0, "no": [], "?": []}
    for i in range(N):
        pf = gen(rng, Wmin, Wmax)
        t0 = time.time()
        r, Wk = i1_num(*pf)
        if r == "si":
            res["si"] += 1
        else:
            res[r].append(pf)
            print(r, pf, flush=True)
        if i % 20 == 0:
            print(i, res["si"], len(res["no"]), len(res["?"]), round(time.time() - t0, 1), flush=True)
    print("RESUMEN si", res["si"], "no", len(res["no"]), "indeciso", len(res["?"]))
    json.dump(res, open("registros/perfiles_milp_%d_%d_%d.json" % (sem, Wmin, Wmax), "w"))


if __name__ == "__main__":
    main()
