"""Busqueda de arreglos con K_A = K_N para Fano con pesos dados, 8 a 12 rectas, pesos libres.

Uso: python3 busca.py PESOS SEGUNDOS SEMILLA SALIDA.jsonl   (PESOS: 1,2,3,4,5,6,7)
Entorno: MMIN, MMAX, B, OBJ (FANO o NOFANO).
Copia de fano-generico/busca.py con movimientos nuevos: partir con parte = peso de otra recta,
partir en mitades, mover 1 a 3 unidades; semillas: arreglos hallados re-escalados.
Distancia: L1 entre numeradores. Evaluador: rapido.py (Hilbert por escalera).
"""
import json
import math
import os
import random
import sys
import time

import rapido

AQUI = os.path.dirname(os.path.abspath(__file__))
MMIN, MMAX = int(os.environ.get('MMIN', 8)), int(os.environ.get('MMAX', 12))
B = int(os.environ.get('B', 12))
OBJ = os.environ.get('OBJ', 'FANO')
HALL = [[[-2, -6, 1], [16, 9, 2], [1, -5, 3], [18, 4, 4], [8, 4, 7], [16, 4, 2], [9, 3, 5], [18, 9, 4]],
        [[49, 78, 7], [34, 55, 17], [2, 43, 3], [49, 71, 5], [5, 45, 2], [15, 56, 2], [15, 55, 11], [31, 72, 11]]]

# mejores arreglos de 7 rectas de la busqueda previa (distancia de Hilbert 1)
PREV = [[[9, 3, 5], [3, 5, 6], [1, 1, 2], [-4, -2, 1], [13, 5, 3], [-1, 4, 4], [7, 1, 7]],
        [[9, 6, 1], [8, 2, 2], [3, -3, 7], [2, -3, 5], [15, 7, 4], [-1, -4, 3], [7, 4, 6]],
        [[6, -2, 2], [4, 2, 1], [26, -2, 7], [32, 6, 3], [3, -3, 4], [34, 4, 5], [12, 6, 6]]]
FANO7 = [(6, -1), (3, 0), (5, -1), (6, 2), (0, -3), (0, 2), (6, 3)]


def normal(arr):
    dd = {}
    for x, y, w in arr:
        if w > 0:
            dd[(x, y)] = dd.get((x, y), 0) + w
    return [(x, y, w) for (x, y), w in dd.items()]


def sobre_rayo(p, rng):
    d = rng.randrange(3)
    t = rng.randint(1, B)
    q = [p[0], p[1], 0]
    q[d] -= t
    return q[0] - q[2], q[1] - q[2]


def partir(arr, rng):
    cand = [k for k in range(len(arr)) if arr[k][2] >= 2]
    if not cand:
        return
    i = rng.choice(cand)
    q = rng.random()
    otros = [arr[k][2] for k in range(len(arr)) if k != i and arr[k][2] < arr[i][2]]
    if q < 0.35 and otros:
        a = rng.choice(otros)  # una parte igual al peso de otra recta
    elif q < 0.55:
        a = arr[i][2] // 2  # mitades
    else:
        a = rng.randint(1, arr[i][2] - 1)
    arr[i][2] -= a
    r = rng.random()
    if r < 0.5:
        x, y = sobre_rayo(arr[i], rng)  # rayos superpuestos con la recta madre
    elif r < 0.75:
        j = rng.randrange(len(arr))
        x, y = sobre_rayo(arr[j], rng)
    else:
        x, y = arr[i][0] + rng.randint(-B, B), arr[i][1] + rng.randint(-B, B)
    arr.append([x, y, a])


def vecino(arr, rng):
    arr = [list(a) for a in arr]
    m = len(arr)
    r = rng.random()
    if r < 0.22:
        i = rng.randrange(m)
        arr[i][rng.randrange(2)] += rng.choice([-2, -1, 1, 2])
    elif r < 0.32:
        i = rng.randrange(m)
        d = rng.randrange(3)
        t = rng.choice([-2, -1, 1, 2])
        if d < 2:
            arr[i][d] += t
        else:
            arr[i][0] += t
            arr[i][1] += t
    elif r < 0.44:  # alinear apices: i sobre un rayo de j
        i, j = rng.sample(range(m), 2)
        arr[i][0], arr[i][1] = sobre_rayo(arr[j], rng)
    elif r < 0.56:  # forzar concurrencia
        i = rng.randrange(m)
        otros = [(a[0], a[1]) for k, a in enumerate(arr) if k != i]
        P = rapido.candidatos(otros)
        v = P[rng.randrange(len(P))]
        d = rng.randrange(3)
        q = [int(v[0]), int(v[1]), 0]
        q[d] += rng.randint(1, B)
        arr[i][0], arr[i][1] = q[0] - q[2], q[1] - q[2]
    elif r < 0.72:  # pasar peso
        i, j = rng.sample(range(m), 2)
        k = rng.randint(1, max(1, arr[i][2] - 1))
        if arr[i][2] > k:
            arr[i][2] -= k
            arr[j][2] += k
    elif r < 0.74:  # mover 1 a 3 unidades
        i, j = rng.sample(range(m), 2)
        k = rng.randint(1, 3)
        if arr[i][2] > k:
            arr[i][2] -= k
            arr[j][2] += k
    elif r < 0.80:
        i, j = rng.sample(range(m), 2)
        arr[i][2], arr[j][2] = arr[j][2], arr[i][2]
    elif r < 0.90:  # unir
        i, j = rng.sample(range(m), 2)
        arr[i][2] += arr[j][2]
        del arr[j]
        if rng.random() < 0.5:
            partir(arr, rng)
    else:
        partir(arr, rng)
    return normal([tuple(a) for a in arr])


def ajustar(arr, rng):
    arr = [list(a) for a in arr]
    while len(arr) < MMIN and any(a[2] >= 2 for a in arr):
        partir(arr, rng)
    return normal([tuple(a) for a in arr])


def semilla(w, rng):
    r = rng.random()
    if r < 0.45:  # hallado re-escalado: coordenadas por s, pesos por rango
        H = rng.choice(HALL)
        s = rng.randint(1, max(1, B // 10))
        orden = sorted(range(len(H)), key=lambda k: H[k][2])
        ws = sorted(w)
        n = sum(w)
        pes = [0] * len(H)
        # 8 rectas: repartir los 7 pesos y partir el mayor sobrante
        for r_, k in enumerate(orden[:7]):
            pes[k] = ws[r_]
        k8 = orden[7]
        j = rng.randrange(7)
        pes[k8] = max(1, ws[j] // 2)
        pes[orden[j]] = max(1, ws[j] - pes[k8])
        d = n - sum(pes)
        pes[k8] += d
        if pes[k8] < 1:
            pes[k8] = 1
        base = [[H[k][0] * s, H[k][1] * s, pes[k]] for k in range(len(H))]
        tot = sum(a[2] for a in base)
        base[0][2] += n - tot
        if base[0][2] < 1:
            base = [[x, y, 1] for x, y, _ in base]
            base[0][2] += n - len(base)
    elif r < 0.5 and sum(w) == 28:
        base = [list(a) for a in rng.choice(PREV)]
    elif r < 0.75:
        ws = list(w)
        rng.shuffle(ws)
        s = rng.randint(1, 4)
        base = [[x * s, y * s, a] for (x, y), a in zip(FANO7, ws)]
    else:
        n = sum(w)
        m = rng.randint(MMIN, MMAX)
        ws = [1] * m
        for _ in range(n - m):
            ws[rng.randrange(m)] += 1
        base = [[rng.randint(0, 3 * B), rng.randint(0, 3 * B), a] for a in ws]
    return ajustar(base, rng)


def main():
    w = [int(x) for x in sys.argv[1].split(',')]
    seg, sem, salida = float(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
    rng = random.Random(sem)
    n = sum(w)
    h = rapido.hvec_num(7, rapido.FANO if OBJ == 'FANO' else rapido.NOFANO, w)
    D = lambda hh: rapido.dist_num(hh, h, n) - (0 if hh is None else 1) * (tuple(hh) != tuple(h))
    t0 = time.time()
    ev = 0
    arr = semilla(w, rng)
    d = D(rapido.hilbert(arr))
    best = (d, arr)
    T, sin, rein = float(os.environ.get('T', 1.5)), 0, 0
    SIN = int(os.environ.get('SIN', 800))
    hallado = None
    hist = {}
    while time.time() - t0 < seg:
        nu = vecino(arr, rng)
        if not (MMIN <= len(nu) <= MMAX):
            continue
        hh = rapido.hilbert(nu)
        ev += 1
        d2 = D(hh)
        if hh is not None and tuple(hh) == tuple(h):
            hallado = nu
            break
        if d2 <= d or rng.random() < math.exp(-(d2 - d) / T):
            arr, d = nu, d2
        if d < best[0]:
            best = (d, arr)
            sin = 0
        else:
            sin += 1
        if sin > SIN:
            rein += 1
            hist[d] = hist.get(d, 0) + 1
            arr = best[1] if rng.random() < 0.3 else semilla(w, rng)
            d = D(rapido.hilbert(arr))
            sin = 0
    res = {"obj": OBJ, "B": B, "MMIN": MMIN, "MMAX": MMAX, "T": T, "SIN": SIN, "pesos": w, "n": n, "semilla": sem, "evaluados": ev, "reinicios": rein,
           "segundos": round(time.time() - t0, 1), "hallado": hallado,
           "mejor_dist": 0 if hallado else best[0], "mejor_arreglo": hallado or best[1],
           "dist_al_reiniciar": {str(k): v for k, v in sorted(hist.items())}}
    with open(os.path.join(AQUI, salida), "a") as f:
        f.write(json.dumps(res) + "\n")
    print(w, "HALLADO" if hallado else "no d=%d" % best[0], ev, rein, res["segundos"], flush=True)


if __name__ == "__main__":
    main()
