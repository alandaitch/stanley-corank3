"""Busqueda hostil: arreglos tropicales para Fano, no-Fano y AG(2,3) con pesos genericos.

Uso: python3 estres.py IDS SEG_POR_OBJETIVO SEMILLA SALIDA.jsonl
IDS: lista separada por comas de nombres de OBJETIVOS (o 'todos').
Semillas: el arreglo de Fano de 7 rectas (realizar/fijo.jsonl) con pesos permutados,
arreglos hallados antes (hallados.jsonl en esta carpeta) y arranques al azar.
"""
import json
import math
import os
import random
import sys
import time

import rapido

DNUM = os.environ.get('DIST') == 'num'
FIJOPESOS = os.environ.get('FIJOPESOS') == '1'  # pesos del arreglo = pesos del objetivo, sin unir ni partir

AQUI = os.path.dirname(os.path.abspath(__file__))
PESOS = [(2, 2, 2, 1, 1, 1, 1), (3, 2, 1, 1, 1, 1, 1), (2, 2, 2, 2, 2, 2, 2), (3, 2, 2, 1, 1, 1, 1),
         (1, 2, 3, 1, 2, 3, 1), (1, 2, 3, 4, 1, 2, 3), (1, 2, 3, 4, 5, 6, 7), (2, 3, 5, 7, 11, 13, 17)]
OBJETIVOS = {}
for w in PESOS:
    OBJETIVOS['F' + ''.join(map(str, w)) if max(w) < 10 else 'F_primos'] = (7, rapido.FANO, list(w))
    OBJETIVOS['NF' + ''.join(map(str, w)) if max(w) < 10 else 'NF_primos'] = (7, rapido.NOFANO, list(w))
OBJETIVOS['F_pot2'] = (7, rapido.FANO, [1, 2, 4, 8, 16, 32, 64])  # sumas de subconjuntos distintas
OBJETIVOS['NF_pot2'] = (7, rapido.NOFANO, [1, 2, 4, 8, 16, 32, 64])
OBJETIVOS['AG_21'] = (9, rapido.AG23, [2] + [1] * 8)
OBJETIVOS['AG_123'] = (9, rapido.AG23, [1, 2, 3] * 3)

FANO7 = [(6, -1), (3, 0), (5, -1), (6, 2), (0, -3), (0, 2), (6, 3)]


def normal(arr):
    dd = {}
    for x, y, w in arr:
        if w > 0:
            dd[(x, y)] = dd.get((x, y), 0) + w
    return [(x, y, w) for (x, y), w in dd.items()]


def vecino(arr, rng, B):
    arr0 = arr
    arr = [list(a) for a in arr]
    m = len(arr)
    r = rng.random()
    if r < 0.25:
        i = rng.randrange(m)
        arr[i][rng.randrange(2)] += rng.choice([-2, -1, 1, 2])
    elif r < 0.35:
        # deslizar un apice por una direccion de rayo (conserva superposiciones)
        i = rng.randrange(m)
        d = rng.randrange(3)
        t = rng.choice([-2, -1, 1, 2])
        if d == 0:
            arr[i][0] += t
        elif d == 1:
            arr[i][1] += t
        else:
            arr[i][0] += t
            arr[i][1] += t
    elif r < 0.47:
        i, j = rng.sample(range(m), 2)
        d = rng.randrange(3)
        t = rng.randint(1, B)
        q = [arr[j][0], arr[j][1], 0]
        q[d] -= t
        arr[i][0], arr[i][1] = q[0] - q[2], q[1] - q[2]
    elif r < 0.60:
        i = rng.randrange(m)
        otros = [(a[0], a[1]) for k, a in enumerate(arr) if k != i]
        if len(otros) >= 2:
            P = rapido.candidatos(otros)
            v = P[rng.randrange(len(P))]
            d = rng.randrange(3)
            t = rng.randint(1, B)
            q = [int(v[0]), int(v[1]), 0]
            q[d] += t
            arr[i][0], arr[i][1] = q[0] - q[2], q[1] - q[2]
    elif FIJOPESOS and r >= 0.60:
        i, j = rng.sample(range(m), 2)
        arr[i][2], arr[j][2] = arr[j][2], arr[i][2]
    elif r < 0.72:
        # transferir peso
        i, j = rng.sample(range(m), 2)
        k = rng.randint(1, max(1, arr[i][2] - 1))
        if arr[i][2] > k:
            arr[i][2] -= k
            arr[j][2] += k
    elif r < 0.80:
        # intercambiar pesos
        i, j = rng.sample(range(m), 2)
        arr[i][2], arr[j][2] = arr[j][2], arr[i][2]
    elif r < 0.88:
        if m > 3:
            i, j = rng.sample(range(m), 2)
            arr[i][2] += arr[j][2]
            del arr[j]
    else:
        cand = [k for k in range(m) if arr[k][2] >= 2]
        if cand:
            i = rng.choice(cand)
            a = rng.randint(1, arr[i][2] - 1)
            arr[i][2] -= a
            if rng.random() < 0.5:
                d = rng.randrange(3)
                t = rng.randint(1, B)
                q = [arr[i][0], arr[i][1], 0]
                q[d] -= t
                arr.append([q[0] - q[2], q[1] - q[2], a])
            else:
                arr.append([arr[i][0] + rng.randint(-B, B), arr[i][1] + rng.randint(-B, B), a])
    out = normal([tuple(a) for a in arr])
    if FIJOPESOS and len(out) < m:
        return [tuple(a) for a in arr0]
    return out


def semillas(w, n, rng, previos):
    out = []
    ws = list(w)
    rng.shuffle(ws)
    s = 4 * rng.randint(1, 3)  # escala de la grilla
    out.append([(x * s // 4 * 1, y * s // 4 * 1, a) for (x, y), a in zip(FANO7, ws)])
    for p in previos:
        tot = sum(a[2] for a in p)
        if tot == n and (not FIJOPESOS or sorted(a[2] for a in p) == sorted(w)):
            out.append([tuple(a) for a in p])
    return out


def azar(n, rng, B, w=None):
    if FIJOPESOS:
        return [(rng.randint(0, B), rng.randint(0, B), a) for a in w]
    m = rng.randint(4, min(n, 12))
    ws = [1] * m
    for _ in range(n - m):
        ws[rng.randrange(m)] += 1
    return normal([(rng.randint(0, B), rng.randint(0, B), a) for a in ws])


def buscar(h, n, w, rng, t_fin, previos, B=int(os.environ.get('B', 10)), pasos=600):
    D = (lambda hh, h: rapido.dist_num(hh, h, n)) if DNUM else rapido.dist
    ev = 0
    pool = semillas(w, n, rng, previos)
    arr = pool[1] if len(pool) > 1 and previos and os.environ.get('SEMILLAS') else pool[0]
    hil = rapido.hilbert(arr)
    d = D(hil, h)
    ev += 1
    best = (d, arr)
    T = 2.0
    sin = 0
    reinicios = 0
    while time.time() < t_fin:
        nu = vecino(arr, rng, B)
        if len(nu) < 3:
            continue
        hil2 = rapido.hilbert(nu)
        ev += 1
        d2 = D(hil2, h)
        if d2 == 0:
            return nu, ev, 0, reinicios
        if d2 <= d or rng.random() < math.exp(-(d2 - d) / T):
            arr, d = nu, d2
        if d < best[0]:
            best = (d, arr)
            sin = 0
        else:
            sin += 1
        if sin > pasos:
            reinicios += 1
            r = rng.random()
            if r < 0.3:
                arr = best[1]
            elif r < 0.6:
                arr = rng.choice(semillas(w, n, rng, previos))
            else:
                arr = azar(n, rng, B, w)
            d = D(rapido.hilbert(arr), h)
            sin = 0
    return None, ev, best[0], reinicios, best[1]


def main():
    ids, seg, sem, salida = sys.argv[1], float(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
    rng = random.Random(sem)
    nombres = list(OBJETIVOS) if ids == 'todos' else ids.split(',')
    prev_file = os.path.join(AQUI, 'hallados.jsonl')
    previos = []
    if os.path.exists(prev_file):
        for line in open(prev_file):
            previos.append(json.loads(line)['arreglo'])
    for nom in nombres:
        mejores = []
        for fn in os.environ.get('SEMILLAS', '').split(','):
            if fn and os.path.exists(os.path.join(AQUI, fn)):
                for line in open(os.path.join(AQUI, fn)):
                    rr = json.loads(line)
                    if rr['nombre'] == nom and rr.get('mejor_arreglo'):
                        mejores.append(rr['mejor_arreglo'])
        m, big, w = OBJETIVOS[nom]
        n = sum(w)
        h = rapido.hvec_num(m, big, w)
        t0 = time.time()
        r = buscar(h, n, w, rng, t0 + seg, mejores + previos)
        res = {"nombre": nom, "pesos": w, "n": n, "h": h, "evaluados": r[1], "reinicios": r[3],
               "mejor_dist": r[2], "arreglo": r[0], "segundos": round(time.time() - t0, 1), "semilla": sem}
        if r[0] is None:
            res["mejor_arreglo"] = r[4]
        with open(os.path.join(AQUI, salida), "a") as f:
            f.write(json.dumps(res) + "\n")
        if r[0] is not None:
            with open(prev_file, "a") as f:
                f.write(json.dumps({"nombre": nom, "arreglo": r[0]}) + "\n")
            previos.append(r[0])
        print(nom, n, "HALLADO" if r[0] else "no (d=%d)" % r[2], r[1], res["segundos"], flush=True)


if __name__ == "__main__":
    main()
