"""Busqueda de arreglos tropicales con funcion de Hilbert dada.

Uso: python3 busqueda.py LOTE SEGUNDOS_POR_OBJETIVO SEMILLA SALIDA.jsonl [EXH_GRILLA]
LOTE: nombre de un lote de objetivos.py.
Para cada objetivo: (1) enumeracion exhaustiva en la grilla EXH_GRILLA x EXH_GRILLA si es chica;
(2) arranques al azar con ascenso de colinas y recocido leve.
"""
import itertools
import json
import math
import random
import sys
import time
import os
FIJO = os.environ.get('FIJO') == '1'  # solo rectas de peso 1, distintas

from nucleo import hilbert, dist, candidatos
from objetivos import LOTES


def particiones(n, maxk):
    def rec(rest, mx):
        if rest == 0:
            yield []
            return
        for k in range(min(rest, mx), 0, -1):
            for p in rec(rest - k, k):
                yield [k] + p
    for p in rec(n, n):
        if len(p) <= maxk and len(p) >= 3:
            yield p


def exhaustiva(h, n, G, limite, t_fin):
    grid = [(x, y) for x in range(G) for y in range(G)]
    ev = 0
    for part in particiones(n, n):
        m = len(part)
        perms = sorted(set(itertools.permutations(part)))
        for S in itertools.combinations(grid, m):
            if S[0] != (0, 0) and S[0][0] != 0:
                continue  # traslacion: el primer apice en la columna 0
            for ws in perms:
                arr = [(x, y, w) for (x, y), w in zip(S, ws)]
                ev += 1
                hil, puro, art = hilbert(arr)
                if hil == h:
                    return arr, ev, True
                if ev >= limite or time.time() > t_fin:
                    return None, ev, False
    return None, ev, True


def vecino(arr, rng, B):
    arr = [list(a) for a in arr]
    m = len(arr)
    if m < 2:
        return [tuple(a) for a in arr]
    r = rng.random()
    if r < 0.35:
        i = rng.randrange(m)
        k = rng.randrange(2)
        arr[i][k] += rng.choice([-2, -1, 1, 2])
    elif r < 0.55:
        # alinear apice i con j sobre un rayo de j
        i, j = rng.sample(range(m), 2)
        d = rng.randrange(3)
        t = rng.randint(1, B)
        q = [arr[j][0], arr[j][1], 0]
        q[d] -= t
        q = (q[0] - q[2], q[1] - q[2])
        arr[i][0], arr[i][1] = q
    elif r < 0.75:
        # forzar concurrencia: apice i = v + t e_d, v vertice de los otros
        i = rng.randrange(m)
        otros = [tuple(a) for k, a in enumerate(arr) if k != i]
        if len(otros) >= 2:
            v = rng.choice(sorted(candidatos(otros)))
            d = rng.randrange(3)
            t = rng.randint(1, B)
            q = list(v)
            q[d] += t
            arr[i][0], arr[i][1] = q[0] - q[2], q[1] - q[2]
    elif r < 0.87:
        # unir pesos
        if m > 3 and not FIJO:
            i, j = rng.sample(range(m), 2)
            arr[i][2] += arr[j][2]
            del arr[j]
    else:
        # partir peso
        cand = [k for k in range(m) if arr[k][2] >= 2 and not FIJO]
        if cand:
            i = rng.choice(cand)
            a = rng.randint(1, arr[i][2] - 1)
            arr[i][2] -= a
            arr.append([arr[i][0] + rng.randint(-B, B), arr[i][1] + rng.randint(-B, B), a])
    # sin apices repetidos: se unen
    dd = {}
    for x, y, w in arr:
        dd[(x, y)] = dd.get((x, y), 0) + w
    return [(x, y, w) for (x, y), w in dd.items()]


def inicial(n, rng, B):
    m = n if FIJO else rng.randint(3, n)
    ws = [1] * m
    for _ in range(n - m):
        ws[rng.randrange(m)] += 1
    dd = {}
    for w in ws:
        p = (rng.randint(0, B), rng.randint(0, B))
        dd[p] = dd.get(p, 0) + w
    return [(x, y, w) for (x, y), w in dd.items()]


def local(h, n, rng, t_fin, B=6, pasos=400):
    ev = 0
    arr = inicial(n, rng, B)
    while FIJO and len(arr) < n:
        arr = inicial(n, rng, B)
    hil, _, _ = hilbert(arr)
    d = dist(hil, h)
    ev += 1
    best = (d, arr)
    T = 1.0
    sin_mejora = 0
    while time.time() < t_fin:
        nu = vecino(arr, rng, B)
        if len(nu) < 3 or (FIJO and len(nu) < n):
            continue
        hil2, _, _ = hilbert(nu)
        ev += 1
        d2 = dist(hil2, h)
        if d2 == 0:
            return nu, ev, 0
        if d2 <= d or rng.random() < math.exp(-(d2 - d) / T):
            arr, d = nu, d2
        if d < best[0]:
            best = (d, arr)
            sin_mejora = 0
        else:
            sin_mejora += 1
        if sin_mejora > pasos:
            arr = inicial(n, rng, B)
            while FIJO and len(arr) < n:
                arr = inicial(n, rng, B)
            hil, _, _ = hilbert(arr)
            d = dist(hil, h)
            sin_mejora = 0
    return None, ev, best[0]


def main():
    lote, seg, sem, salida = sys.argv[1], float(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
    G = int(sys.argv[5]) if len(sys.argv) > 5 else 0
    rng = random.Random(sem)
    for nombre, h, n in LOTES[lote]():
        t0 = time.time()
        t_fin = t0 + seg
        res = {"nombre": nombre, "h": h, "n": n}
        arr = None
        if G:
            arr, ev, completa = exhaustiva(h, n, G, 10 ** 7, t0 + seg / 2)
            res["exh"] = {"grilla": G, "evaluados": ev, "completa": completa}
        ev2 = 0
        mejor = None
        if arr is None:
            arr, ev2, mejor = local(h, n, rng, t_fin)
        res["local_evaluados"] = ev2
        res["mejor_dist"] = 0 if arr else mejor
        res["arreglo"] = arr
        res["segundos"] = round(time.time() - t0, 1)
        with open(salida, "a") as f:
            f.write(json.dumps(res) + "\n")
        print(nombre, "HALLADO" if arr else "no", res.get("exh"), ev2, res["segundos"], flush=True)


if __name__ == "__main__":
    main()
