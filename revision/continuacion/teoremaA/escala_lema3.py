#!/usr/bin/env python3
"""Busqueda local de una falla de la conclusion del Lema 3 en D'.

Objetivo: bajar a cero la menor diferencia nu_(i-1) - nu_i con nivel i >= 2 activo y nu_i > 0.
Solo pide (F3). No pide area, (1) ni (2). Una falla mostraria que (1) hace falta.
Uso: python3 escala_lema3.py SEMILLA ARRANQUES PASOS
"""
import random
import sys

import dprima as D


def objetivo(K, k, big):
    """Menor diferencia vista antes de que la corrida se corte. Con desempate por rondas contadas."""
    J = max(big) - 1
    nu = [0] + [sum(m - i for m in big if m > i) for i in range(1, J + 1)]
    beta = [0] + [sum(1 for m in big if m > i) for i in range(1, J + 1)]
    libres = [k] * K + list(range(k - 1, 0, -1))
    p = J
    mejor = 10 ** 6
    cc = [0] * (J + 2)
    extra = 0.0
    while any(nu):
        for i in range(2, p + 1):
            if nu[i] > 0:
                d = nu[i - 1] - nu[i]
                if d < mejor:
                    mejor = d
                if cc[i]:
                    extra = max(extra, cc[i] / beta[i - 1])
        if mejor <= 0 or len(libres) <= p:
            break
        fp = libres[p]
        u = [min(k, fp + p - i) for i in range(p + 1)]
        q = 0
        while q < p and nu[q + 1] >= u[q + 1]:
            q += 1
        for i in range(2, q + 1):
            if u[i] < k:
                cc[i] += 1
        if q:
            for i in range(1, q + 1):
                nu[i] -= u[i]
            del libres[:q + 1]
        corte = False
        for i in range(q + 1, p + 1):
            v = nu[i]
            if v:
                for _ in range(2 if i == 1 else 1):
                    j = D.cuantas_mayores(libres, v - 1) - 1
                    if j < 0:
                        corte = True
                        break
                    del libres[j]
                nu[i] = 0
            if corte:
                break
        if corte:
            break
        p = q
    return mejor - extra


def vecino(K, k, big, rng):
    big = list(big)
    t = rng.random()
    if t < 0.3 and len(big) > 1:
        del big[rng.randrange(len(big))]
    elif t < 0.6:
        big.append(rng.randint(2, max(big)))
    elif t < 0.8:
        a = rng.randrange(len(big))
        big[a] = max(2, big[a] + rng.choice([-1, 1]))
    elif t < 0.9:
        k = max(3, k + rng.choice([-1, 1]))
    else:
        K = K + rng.choice([-1, 1])
    J = max(big) - 1
    if J < 2:
        big.append(3)
        J = max(big) - 1
    k = max(k, J + 1)
    K = max(K, J + 2)
    big.sort(reverse=True)
    return K, k, big


if __name__ == "__main__":
    semilla, arranques, pasos = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
    rng = random.Random(semilla)
    global_mejor = (10 ** 6, None)
    for _ in range(arranques):
        k = rng.randint(6, 40)
        J = rng.randint(2, k - 1)
        K = J + 2 + rng.choice([0, 0, 1, 3])
        big = [J + 1] * rng.randint(1, 6) + [rng.randint(2, J + 1) for _ in range(rng.randint(0, 25))]
        big.sort(reverse=True)
        val = objetivo(K, k, big)
        for _ in range(pasos):
            K2, k2, big2 = vecino(K, k, big, rng)
            v2 = objetivo(K2, k2, big2)
            if v2 <= val:
                K, k, big, val = K2, k2, big2, v2
        if val < global_mejor[0]:
            global_mejor = (val, (K, k, big))
        if val <= 0:
            print("FALLA DEL LEMA 3 (conclusion):", K, k, big, D.hipotesis(K, k, big))
            break
    print("semilla %d | arranques: %d | pasos: %d | mejor objetivo: %.3f | dato: %s"
          % (semilla, arranques, pasos, global_mejor[0], global_mejor[1]))
    if global_mejor[1]:
        K, k, big = global_mejor[1]
        print("hipotesis del mejor dato:", D.hipotesis(K, k, big))
