"""Familias infinitas: control por computo de los arreglos explicitos de la seccion 6.

red(X, Y, G, R): red de tres direcciones en posicion general (Teorema C).
  A_i = (R - i, y_i), B_j = (x_j, R - j), C_k = (g_k - R + k, -R + k), indices desde 1, valores crecientes.
  Rectas de 3 puntos esperadas: {A_i, B_j, C_k} con x_j - y_i = g_k.
uniforme(m): apices (p, -p). Sin puntos triples.
red_haces(X, Y, G, R): la misma red con los tres haces superpuestos (sin PG).
  A_i = (R, y_i), B_j = (x_j, R), C_k = (g_k - R, -R).
  Rectas esperadas: las de la red y ademas las tres clases A, B, C (si tienen 3 o mas puntos).
"""
import random
import sys
from arreglo import celdas, suma_formal, matroide_de, generico, analizar


def red(X, Y, G, R):
    X, Y, G = sorted(X), sorted(Y), sorted(G)
    ap = [(R - i, y) for i, y in enumerate(Y, 1)]
    ap += [(x, R - j) for j, x in enumerate(X, 1)]
    ap += [(g - R + k, -R + k) for k, g in enumerate(G, 1)]
    s, r = len(Y), len(X)
    big = []
    for i, y in enumerate(Y):
        for j, x in enumerate(X):
            for k, g in enumerate(G):
                if x - y == g:
                    big.append((i, s + j, s + r + k))
    return ap, sorted(big)


def red_haces(X, Y, G, R):
    X, Y, G = sorted(X), sorted(Y), sorted(G)
    ap = [(R, y) for y in Y] + [(x, R) for x in X] + [(g - R, -R) for g in G]
    s, r, t = len(Y), len(X), len(G)
    big = []
    for i, y in enumerate(Y):
        for j, x in enumerate(X):
            for k, g in enumerate(G):
                if x - y == g:
                    big.append((i, s + j, s + r + k))
    if s >= 3:
        big.append(tuple(range(s)))
    if r >= 3:
        big.append(tuple(range(s, s + r)))
    if t >= 3:
        big.append(tuple(range(s + r, s + r + t)))
    return ap, sorted(big)


def uniforme(m):
    return [(p, -p) for p in range(1, m + 1)], []


if __name__ == "__main__":
    rng = random.Random(int(sys.argv[1]) if len(sys.argv) > 1 else 1)
    reps = int(sys.argv[2]) if len(sys.argv) > 2 else 200
    cuenta = {"red": 0, "red_ok": 0, "red_pesos_ok": 0, "haces": 0, "haces_ok": 0, "haces_pesos_ok": 0,
              "uniforme_ok": 0}
    for m in range(4, 10):
        ap, big = uniforme(m)
        phi, _ = suma_formal(celdas(ap))
        if generico(ap) and matroide_de(phi, m) == []:
            cuenta["uniforme_ok"] += 1
    for _ in range(reps):
        r, s, t = rng.randint(1, 4), rng.randint(1, 4), rng.randint(1, 4)
        if r + s + t < 4:
            continue
        X = rng.sample(range(-4, 5), r)
        Y = rng.sample(range(-4, 5), s)
        G = rng.sample(range(-5, 6), t)
        R = 2 * 9 + r + s + t + 2 + rng.randint(0, 3)
        ap, big = red(X, Y, G, R)
        m = len(ap)
        phi, _ = suma_formal(celdas(ap))
        cuenta["red"] += 1
        if generico(ap) and matroide_de(phi, m) == big:
            cuenta["red_ok"] += 1
        else:
            print("FALLA red", X, Y, G, R, matroide_de(phi, m), big, flush=True)
        if rng.random() < 0.15 and m <= 8:
            a = [rng.randint(1, 3) for _ in range(m)]
            res = analizar(ap, a)
            if res["big"] == big and res["ok_h"] and res["puro"] and res["artiniano"]:
                cuenta["red_pesos_ok"] += 1
            else:
                print("FALLA red pesos", X, Y, G, a, flush=True)
        ap, big = red_haces(X, Y, G, R)
        phi, _ = suma_formal(celdas(ap))
        cuenta["haces"] += 1
        if matroide_de(phi, m) == big:
            cuenta["haces_ok"] += 1
        else:
            print("FALLA haces", X, Y, G, R, matroide_de(phi, m), big, flush=True)
        if rng.random() < 0.15 and m <= 8:
            a = [rng.randint(1, 3) for _ in range(m)]
            res = analizar(ap, a)
            if res["big"] == big and res["ok_h"] and res["puro"] and res["artiniano"]:
                cuenta["haces_pesos_ok"] += 1
            else:
                print("FALLA haces pesos", X, Y, G, a, flush=True)
    print(cuenta, flush=True)
