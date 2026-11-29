"""Control del Lema 25 (presupuesto con la primera ronda) y cobertura del Teorema 26.

Parte 1. Datos numericos al azar, como en control_forzada.py.
  Hipotesis: (N1), (N2), (N3) y (q1 = 0 o e >= floor(k/2) + C(q1,2) + q1 (h + J - q1 + 1) + W1).
  El algoritmo debe terminar.
Parte 2. Perfiles numericos de control_teorema10.py con las hipotesis geometricas y (B').
Parte 3. Cobertura de (B') en la familia construida.
Uso: python3 control_ronda1.py semilla cantidad Wmax
"""
import sys
from collections import Counter
from math import comb
from random import Random

import rayos as R
import hueco
from perfiles_libres import particiones, multis


def instancia(rng):
    k = rng.randint(3, 40)
    J = rng.randint(1, min(8, k - 1))
    hmax = max(0, k - J - 1)
    h = rng.randint(0, min(hmax, 10))
    r = rng.randint(1, 12)
    Z = set(rng.sample(range(1, k), h)) if h else set()
    filas = [k] * r + [s for s in range(1, k) if s not in Z]
    betas = [rng.randint(1, 30) for _ in range(J)]
    if rng.random() < 0.5:
        betas.sort(reverse=True)
    if rng.random() < 0.4:
        # niveles altos con demanda chica, como una exterior aislada
        corte = rng.randint(1, J)
        betas = betas[:corte] + [1] * (J - corte)
    nu = [0] * (J + 2)
    for i in range(J, 0, -1):
        nu[i] = nu[i + 1] + betas[i - 1]
    dem = nu[1:J + 1]
    e = sum(filas) - (2 * dem[0] + sum(dem[1:]))
    orden = sorted(filas, reverse=True)
    N1 = k >= h + J + 1
    N2 = len(orden) >= J + 1 and all(orden[j] >= k - j for j in range(J + 1))
    N3 = True
    for i in range(2, J + 1):
        bprev = dem[i - 2] - dem[i - 1]
        if not any(dem[i - 1] - k <= comb(v, 2) - i * v for v in range(1, bprev + 1)):
            N3 = False
    est = {}
    res = R.cadenas(filas, k, dem, "comprimido", est)
    q1 = est.get("q1", None)
    W1 = est.get("desp_ronda1", None)
    N4p = False
    if N1 and N2 and N3 and q1 is not None:
        N4p = (q1 == 0) or e >= k // 2 + comb(q1, 2) + q1 * (h + J - q1 + 1) + W1
    N4 = e >= k // 2 + comb(J, 2) + J * (h + 1)
    return (N1 and N2 and N3 and N4p), (N1 and N2 and N3 and N4), res is not None


if __name__ == "__main__":
    semilla, cantidad, Wmax = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
    rng = Random(semilla)
    c = Counter()
    for _ in range(cantidad):
        hp, h0, ok = instancia(rng)
        if hp:
            assert ok, "CONTRAEJEMPLO al Lema 25"
        c[("ronda1" if hp else "-", "clasico" if h0 else "-", ok)] += 1
    print("Lema 25, instancias al azar: %d | con (N4'): %d, termina en todas | con (N4') y sin (N4): %d | sin (N4') y termina: %d | falla: %d" % (
        cantidad, sum(v for k_, v in c.items() if k_[0] == "ronda1"), c[("ronda1", "-", True)],
        sum(v for k_, v in c.items() if k_[0] == "-" and k_[2]), sum(v for k_, v in c.items() if not k_[2])), flush=True)

    tot = con = nuevos = 0
    for W in range(4, Wmax + 1):
        for rayos in particiones(W, W):
            t = len(rayos)
            if t < 3:
                continue
            pares = sum(a * b for i, a in enumerate(rayos) for b in rayos[i + 1:])
            for largas in multis(t, pares, 12):
                if not largas:
                    continue
                tot += 1
                ext = largas + tuple([2] * (pares - sum(comb(l, 2) for l in largas)))
                k = sum(rayos[1:])
                J = max(largas) - 2
                c5 = True
                for i in range(1, J + 1):
                    B = sum(1 for l in largas if l >= i + 2)
                    E = sum(max(0, l - 1 - i) for l in largas)
                    if E - k > comb(B, 2) - i * B:
                        c5 = False
                if not c5:
                    continue
                if R.presupuesto_ronda1(rayos[0], rayos[1:], ext):
                    con += 1
                    res = R.tablero_rayos(rayos[0], rayos[1:], ext)
                    assert res is not None, ("CONTRAEJEMPLO al Teorema 26", rayos, largas)
                    if not (len(ext) >= k // 2 + comb(J, 2) + J * rayos[1]):
                        nuevos += 1
    print("Teorema 26, perfiles numericos con W <= %d: %d | con la cota (c) y (B'): %d, termina en todos | de esos, sin (B): %d" % (Wmax, tot, con, nuevos), flush=True)

    c = Counter()
    menor = None
    for g in (7, 11, 13, 17, 19, 23, 29, 31):
        for c2 in [None] + list(range(2, (g - 2) // 2 + 1)):
            rango = range(2, g - 1) if c2 is None else range(c2, g - 1 - c2)
            for c1 in rango:
                m, rectas = hueco.construir(g, c1) if c2 is None else hueco.construir_doble(g, c1, c2=c2)
                rayos = tuple(sorted((len(L) - 1 for L in rectas if 0 in L), reverse=True))
                exts = tuple(sorted((len(L) for L in rectas if 0 not in L), reverse=True))
                b1 = R.presupuesto_ronda1(rayos[0], rayos[1:], exts)
                c["(B') vale" if b1 else "(B') no vale"] += 1
                if not b1 and (menor is None or m < menor[0]):
                    menor = (m, g, c1, c2)
    print("Teorema 26, familia construida con g <= 31: %s | menor sin (B'): %s" % (dict(c), menor), flush=True)
