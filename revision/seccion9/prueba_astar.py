"""Pruebas del Teorema A* sobre datos (F1), (F3).

Uso:
  python3 prueba_astar.py exhaustivo amin amax   : todos los datos con area en (amin, amax].
  python3 prueba_astar.py borde semilla pasos    : caminata al azar pegada a los bordes de (S2) y (S1*).
En cada dato: corre el motor instrumentado (Hecho 1, Hecho 2, S y N, z_t, O3, O4, Lema 7)
y, si valen (S2) y (S1*), exige que D termine bien y verifica Paso 1 y Paso 2.
Compara con virtual_d.algo_d.
"""
import random
import sys
import time
from math import comb
from motor import datos, S2, S1star, corrida, holgura_S2, ej, Falla
from virtual_d import algo_d


def probar(K, k, big, cont):
    J, b, beta, R = datos(K, k, big)
    h = S2(k, J, b) and S1star(K, k, J, beta, R)
    try:
        ch, nchk = corrida(K, k, big, hip=h)
    except Falla as e:
        print("FALLA DE LEMA", K, k, sorted(big, reverse=True), e, flush=True)
        cont["lema"] += 1
        return
    cont["chk"] += nchk
    ad = algo_d(K, k, list(big))
    if ad != ch:
        print("DIFIEREN motor y algo_d", K, k, big, flush=True)
        cont["dif"] += 1
    cont["tot"] += 1
    if h:
        cont["hip"] += 1
        if ch is None:
            print("CONTRAEJEMPLO A*", K, k, sorted(big, reverse=True), flush=True)
            cont["contra"] += 1
        if holgura_S2(k, J, b) == 0:
            cont["bordeS2"] += 1
        for j in range(1, J):
            if R[j + 1] == k:
                cont["R=k"] += 1
            elif R[j + 1] == k + 1:
                cont["R=k+1"] += 1
            if R[j + 1] > k and ej(K + k, k, j, R[j + 1]) + (J - j) == beta[j]:
                cont["bordeS1"] += 1
    elif ch is None:
        cont["fallaSinHip"] += 1


def exhaustivo(amin, amax):
    cont = dict.fromkeys(["tot", "hip", "contra", "lema", "dif", "chk", "bordeS2", "bordeS1", "R=k", "R=k+1", "fallaSinHip"], 0)
    t0 = time.time()
    for K in range(3, amax + 1):
        for k in range(1, amax + 1):
            area = k * K + comb(k, 2)
            if area > amax:
                break
            if area <= amin:
                continue

            def rec(pref, mx, left):
                if pref:
                    yield pref
                for s in range(mx, 2, -1):
                    if comb(s, 2) <= left and s - 2 <= k - 1:
                        pref.append(s)
                        yield from rec(pref, s, left - comb(s, 2))
                        pref.pop()
            for big in rec([], K, area):
                probar(K, k, list(big), cont)
    print("exhaustivo area en (%d, %d]: %s | %.0f s" % (amin, amax, cont, time.time() - t0), flush=True)


def borde(semilla, pasos):
    rng = random.Random(semilla)
    cont = dict.fromkeys(["tot", "hip", "contra", "lema", "dif", "chk", "bordeS2", "bordeS1", "R=k", "R=k+1", "fallaSinHip"], 0)
    t0 = time.time()
    while cont["tot"] < pasos and time.time() - t0 < 100:
        K = rng.randint(4, 16)
        J = rng.randint(1, K - 2)
        k = rng.randint(J + 1, rng.choice([J + 2, 2 * J + 3, J * J + 4, 2 * J * J + 8]))
        area = k * K + comb(k, 2)
        big = [J + 2]
        if comb(J + 2, 2) > area:
            continue
        # pocas rectas largas, muchas de tamano medio o de 3: b chico
        while True:
            left = area - sum(comb(s, 2) for s in big)
            r = rng.random()
            s = J + 2 if r < 0.15 else (3 if r < 0.6 else rng.randint(3, J + 2))
            if comb(s, 2) > left or rng.random() < 0.02:
                break
            big.append(s)
        # caminata: mutaciones que buscan holgura 0 en (S2) o en (S1*), o R_(j+1) in {k, k+1}
        for _ in range(40):
            probar(K, k, big, cont)
            nb = list(big)
            op = rng.random()
            if op < 0.35 and len(nb) > 1:
                nb.pop(rng.randrange(1, len(nb)))
            elif op < 0.7:
                nb.append(rng.randint(3, J + 2))
            else:
                i = rng.randrange(1, len(nb)) if len(nb) > 1 else 0
                nb[i] = max(3, min(J + 2, nb[i] + rng.choice([-1, 1])))
            if max(nb) != J + 2 or sum(comb(s, 2) for s in nb) > area:
                continue
            Jn, b, beta, R = datos(K, k, nb)
            # preferir datos cerca de los bordes
            score = abs(holgura_S2(k, Jn, b)) + min([abs(R[j + 1] - k) for j in range(1, Jn)] + [5])
            Jo, bo, betao, Ro = datos(K, k, big)
            score_o = abs(holgura_S2(k, Jo, bo)) + min([abs(Ro[j + 1] - k) for j in range(1, Jo)] + [5])
            if score <= score_o or rng.random() < 0.3:
                big = nb
    print("borde semilla %d: %s | %.0f s" % (semilla, cont, time.time() - t0), flush=True)


if __name__ == "__main__":
    if sys.argv[1] == "exhaustivo":
        exhaustivo(int(sys.argv[2]), int(sys.argv[3]))
    else:
        borde(int(sys.argv[2]), int(sys.argv[3]))
