#!/usr/bin/env python3
"""Pasos intermedios de la seccion 4, uno por uno. Revisor adversario.

1. Polinomio de una escalera: (1-y)^2 P_E = 1 - suma y^(W-w_i) + (d-1) y^W, en composiciones al azar.
2. Vertices maximales de una escalera: (W-l-1, l-1), de grado W-2.
3. Transicion del Lema 11 con conjuntos afectados al azar: cada corte nuevo es un corte anterior o su valor menos uno.
4. Cantidad de partes t_c = #{L != L_0 : |L| >= c+1} en las pilas de D', sobre datos numericos.
5. Coeficientes de (1-y)^3 P_Gamma: grados 1..n-2 iguales a -lambda_m.
Uso: python3 seccion4_pasos.py AMAX
"""
import random
import sys
from math import comb

import dprima as D
import gamma as G
from numerico import multiconjuntos


def polimul(a, b):
    out = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                out[i + j] += x * y
    return out


rng = random.Random(11)
# 1 y 2
n1 = 0
for _ in range(3000):
    d = rng.randint(2, 8)
    w = [rng.randint(1, 6) for _ in range(d)]
    W = sum(w)
    cs, t = [], 0
    for x in w[:-1]:
        t += x
        cs.append(t)
    celdas = {(x, y) for l in cs for x in range(W - l) for y in range(l)}
    P = [0] * (W + 1)
    for (x, y) in celdas:
        P[x + y] += 1
    izq = polimul(polimul([1, -1], [1, -1]), P)
    der = [0] * (W + 3)
    der[0] += 1
    for x in w:
        der[W - x] -= 1
    der[W] += d - 1
    izq += [0] * (len(der) - len(izq))
    assert izq[:len(der)] == der and not any(izq[len(der):]), (w, izq, der)
    maxi = {c for c in celdas if (c[0] + 1, c[1]) not in celdas and (c[0], c[1] + 1) not in celdas}
    assert maxi == {(W - l - 1, l - 1) for l in cs}
    assert all(x + y == W - 2 for (x, y) in maxi)
    n1 += 1
print("1 y 2. escaleras al azar con polinomio y maximales correctos:", n1)
# 3
n3 = 0
for _ in range(20000):
    d = rng.randint(2, 9)
    w = [rng.randint(1, 5) for _ in range(d)]
    grandes = [a for a in range(d) if w[a] >= 2]
    unos = [a for a in range(d) if w[a] == 1]
    if grandes and rng.random() < 0.8:
        Eset = set(rng.sample(grandes, rng.randint(1, len(grandes))))
    elif unos:
        Eset = {rng.choice(unos)}
    else:
        continue
    e = max(Eset)
    nuevo = []
    for a, x in enumerate(w):
        if a in Eset:
            if x - 1 > 0:
                nuevo.append(x - 1)
            if a != e:
                nuevo.append(1)
        else:
            nuevo.append(x)
    assert sum(nuevo) == sum(w) - 1

    def cortes(c):
        out, t = set(), 0
        for x in c[:-1]:
            t += x
            out.add(t)
        return out
    viejos = cortes(w)
    assert all(l in viejos or l + 1 in viejos for l in cortes(nuevo)), (w, Eset, nuevo)
    n3 += 1
print("3. transiciones al azar con la regla de cortes:", n3)
# 4 y 5
amax = int(sys.argv[1])
n4 = 0
for k in range(2, amax):
    for K in range(3, amax):
        A = K * k + comb(k, 2)
        if A > amax:
            continue
        n = K + k
        for big in multiconjuntos(min(K - 1, k), A):
            h = D.hipotesis(K, k, big)
            if not (h['c1'] and h['c2']):
                continue
            est, cad = D.dprima_simple(K, k, big)
            cads = D.etiquetas(cad)
            pisos = G.arma_pisos(n, k, cads, rng=rng, quita=2)
            unos = A - sum(comb(m + 1, 2) for m in big)
            tams_sec = [m + 1 for m in big] + [2] * unos
            tc = {}
            for comp in pisos:
                for wv, _ in comp:
                    tc[wv] = tc.get(wv, 0) + 1
            for c in range(1, K + 1):
                assert tc.get(c, 0) == sum(1 for t in tams_sec if t >= c + 1), ("t_c", K, k, big, c)
            # coeficientes de (1-y)^3 P_Gamma
            P = G.hilbert_por_perfiles(n, k, pisos)
            num = polimul(polimul(polimul([1, -1], [1, -1]), [1, -1]), P)
            num += [0] * (n + 1 - len(num))
            lam = {}
            for t in tams_sec + [K]:
                lam[t] = lam.get(t, 0) + 1
            assert num[0] == 1
            for m in range(2, n):
                assert num[n - m] == -lam.get(m, 0), ("coeficiente", K, k, big, m)
            assert not any(num[n + 1:])
            n4 += 1
print("4 y 5. pilas con t_c y coeficientes correctos (area <= %d): %d" % (amax, n4))
