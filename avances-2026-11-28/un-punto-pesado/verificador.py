"""Verificador propio de ideales de orden y del vector h por definicion.

Ideal: conjunto de ternas de enteros no negativos (monomios en 3 variables).
"""
import itertools
from math import comb


def es_cerrado(I):
    for v in I:
        for t in range(3):
            if v[t] > 0:
                w = list(v)
                w[t] -= 1
                if tuple(w) not in I:
                    return False
    return True


def maximales(I):
    out = []
    for v in I:
        if all(tuple(v[s] + (s == t) for s in range(3)) not in I for t in range(3)):
            out.append(v)
    return out


def es_puro(I):
    gs = {sum(v) for v in maximales(I)}
    return len(gs) == 1, gs


def hilbert(I):
    if not I:
        return []
    d = max(sum(v) for v in I)
    h = [0] * (d + 1)
    for v in I:
        h[sum(v)] += 1
    return h


def hvec_por_rectas(pts_peso, rectas):
    """Vector h del dual de N de rango 3 sin lazos, por conteo de generadores.

    pts_peso: lista de pesos por punto de la simplificacion.
    rectas: todas las rectas de la simplificacion (incluidas las de dos puntos).
    Cuenta subconjuntos generadores por tamanio: total menos los contenidos
    en una recta (soporte >= 2) menos los de soporte <= 1.
    """
    n = sum(pts_peso)
    nogen = [0] * (n + 1)
    # soporte <= 1
    nogen[0] += 1
    for w in pts_peso:
        for m in range(1, w + 1):
            nogen[m] += comb(w, m)
    for R in rectas:
        ws = [pts_peso[x] for x in R]
        tot = sum(ws)
        # polinomio de subconjuntos de la recta con soporte >= 2
        poly = [comb(tot, m) for m in range(tot + 1)]
        poly[0] -= 1
        for w in ws:
            for m in range(1, w + 1):
                poly[m] -= comb(w, m)
        for m in range(tot + 1):
            nogen[m] += poly[m]
    gen = [comb(n, m) - nogen[m] for m in range(n + 1)]
    # H(y) = sum_m gen_m y^(n-m) (1-y)^(m-3)
    H = [0] * (n + 1)
    for m in range(3, n + 1):
        if gen[m] == 0:
            continue
        for j in range(m - 3 + 1):
            H[n - m + j] += gen[m] * comb(m - 3, j) * (-1) ** j
    while H and H[-1] == 0:
        H.pop()
    return H


def hvec_fuerza_bruta(pts_peso, rectas):
    """Por enumeracion de todos los subconjuntos de elementos (casos chicos)."""
    elems = [x for x, w in enumerate(pts_peso) for _ in range(w)]
    n = len(elems)
    linea_de = {}
    for R in rectas:
        for a, b in itertools.combinations(sorted(R), 2):
            linea_de[(a, b)] = R
    gen = [0] * (n + 1)
    for mask in range(1 << n):
        sop = sorted({elems[i] for i in range(n) if mask >> i & 1})
        if len(sop) < 3:
            continue
        R = linea_de[(sop[0], sop[1])]
        if all(x in R for x in sop):
            continue
        gen[bin(mask).count("1")] += 1
    H = [0] * (n + 1)
    for m in range(3, n + 1):
        for j in range(m - 2):
            H[n - m + j] += gen[m] * comb(m - 3, j) * (-1) ** j
    while H and H[-1] == 0:
        H.pop()
    return H


def control_completo(I, H):
    ok_c = es_cerrado(I)
    ok_p, gs = es_puro(I)
    h = hilbert(I)
    return ok_c and ok_p and h == H, dict(cerrado=ok_c, puro=ok_p, grados=gs, h=h == H)
