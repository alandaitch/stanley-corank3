"""Cadena forzada desde un nivel (Teorema 24 de RESULTADO.md).

Caso: el rayo mayor R_1 es recta maxima de Q = N - p. L0 = R_1, K = g_1, k = W - g_1.
T son los demas rayos. z_u = sum_T (g - u)^+. R_i = z_{i+1} + E_i.
Para un nivel q >= 1 con R_i >= k para i <= q, la cadena forzada es
    C0 = (k, ..., k [niveles 1..q], z_{q+2}, z_{q+3}, ...).
El resto de las demandas, R_i - k (i <= q) y E_i (i > q), se paga con D' sobre el tablero restante.
La pila de Q con C0 al final se pega a la torre mixta de umbral q + 1.
"""
from collections import Counter
from math import comb

import rayos as R
import pegado as P
import mixto as M


def datos(rayos, exts):
    g = sorted(rayos, reverse=True)
    W = sum(g)
    T = g[1:]
    K = g[0]
    k = W - K
    H = max(exts)
    J = H - 2
    h = max(T) - 1
    z = lambda u: sum(max(0, x - u) for x in T)
    E = lambda i: sum(max(0, l - 1 - i) for l in exts)
    return g, W, T, K, k, H, J, h, z, E


def union(rayos, exts, q):
    """Condicion (R2) del Teorema 24: hay v con 1 <= v <= beta_q - y y E_{q+1} - k <= C(v,2) - (q+1) v.

    beta_q cuenta las exteriores con al menos q + 2 puntos; y = sum_T min(g, q + 1).
    """
    g, W, T, K, k, H, J, h, z, E = datos(rayos, exts)
    beta_q = sum(1 for l in exts if l >= q + 2)
    y = sum(min(x, q + 1) for x in T)
    tope = beta_q - y
    if tope < 1:
        return False
    falta = E(q + 1) - k
    for v in range(1, min(tope, k + q + 5) + 1):
        if falta <= comb(v, 2) - (q + 1) * v:
            return True
    return False


def hipotesis(rayos, exts, q):
    """Hipotesis numericas (R2) y (R3) del Teorema 24."""
    g, W, T, K, k, H, J, h, z, E = datos(rayos, exts)
    if not (K >= H and 1 <= q <= J - 1):
        return False
    if not union(rayos, exts, q):
        return False                                           # (R2)
    b = len(exts) + sum(1 for x in T if x >= 2)
    return b >= k // 2 + comb(J, 2) + J * max(h - q, 1)        # (R3)


def construir(rayos, exts, q):
    """Devuelve (cadenas, K, k, T) con C0 primero, o None si D' falla en el resto."""
    g, W, T, K, k, H, J, h, z, E = datos(rayos, exts)
    if not (K >= H and q >= 1):
        return None
    if any(z(i + 1) + E(i) < k for i in range(1, q + 1)):
        return None
    if K < q + 1:
        return None
    C0 = [k] * q + [z(i + 1) for i in range(q + 1, h) if z(i + 1) > 0]
    huecos = set(C0[q:])
    filas = [k] * (K - q - 1) + [s for s in range(1, k) if s not in huecos]
    dem = [z(i + 1) + E(i) - k for i in range(1, q + 1)] + [E(i) for i in range(q + 1, J + 1)]
    while dem and dem[-1] == 0:
        dem.pop()
    if any(x <= y for x, y in zip(dem, dem[1:])):
        return None                                            # las demandas deben decrecer
    resto = R.cadenas(filas, k, dem) if dem else []
    if resto is None:
        return None
    chs = [C0] + resto
    # control de las propiedades de cadenas para Q: sumas R_i y capacidad W - s
    niveles = max(len(c) for c in chs)
    for i in range(1, niveles + 1):
        suma = sum(c[i - 1] for c in chs if len(c) >= i)
        assert suma == z(i + 1) + E(i), ("suma de nivel", i, suma, z(i + 1) + E(i))
    hist = [0] * (k + 2)
    for c in chs:
        for i, lab in enumerate(c, 1):
            assert 1 <= lab <= k
            hist[lab] += 2 if i == 1 else 1
        for x, y in zip(c, c[1:]):
            assert x > y or x == y == k
    Tm = 0
    for s in range(k, 0, -1):
        Tm += hist[s]
        assert Tm <= W - s, ("capacidad", s)
    return chs, K, k, T


def probar(rectas, m, p, q, pesos=(1, 2), verifica=True):
    """Arma el ideal pegado con la cadena forzada y lo verifica contra h. Devuelve True, False o None."""
    W = m - 1
    rayos = [len(L) - 1 for L in rectas if p in L]
    exts = [len(L) for L in rectas if p not in L]
    res = construir(rayos, exts, q)
    if res is None:
        return None
    chs, K, k, T = res
    pisos = P.pisos_simple(chs, K, k, 0)
    if any(len(c) < 2 for c in pisos):
        return None
    assert R.ventanas_ok(pisos)
    js = M.torre_mixta(T, (), q + 1)
    lam = [c[-1] for c in pisos]
    if not M.condiciones(js, lam, k):
        return False
    if verifica:
        for a in pesos:
            I = M.ideal_mixto(pisos, js, W, a)
            pes = [1] * m
            pes[p] = a
            ok, motivo = R.verificar_ideal(I, R.hvec(pes, rectas))
            assert ok, (motivo, p, q, a)
    return True


def hipotesis_ronda1(rayos, exts, q):
    """Hipotesis del Corolario 27: (R2) y el presupuesto del Lema 25 para el resto.

    q1 y W1 son el prefijo y el desperdicio de la primera ronda de D' sobre el resto.
    """
    g, W, T, K, k, H, J, h, z, E = datos(rayos, exts)
    if not (K >= H and 1 <= q <= J - 1):
        return False
    if not union(rayos, exts, q):
        return False                                           # (R2)
    C0 = [k] * q + [z(i + 1) for i in range(q + 1, h) if z(i + 1) > 0]
    huecos = set(C0[q:])
    filas = [k] * (K - q - 1) + [s for s in range(1, k) if s not in huecos]
    dem = [z(i + 1) + E(i) - k for i in range(1, q + 1)] + [E(i) for i in range(q + 1, J + 1)]
    est = {}
    res = R.cadenas(filas, k, dem, "comprimido", est)
    if "q1" not in est:
        return False
    q1, W1 = est["q1"], est["desp_ronda1"]
    if q1 == 0:
        return True
    b = len(exts) + sum(1 for x in T if x >= 2)
    return b >= k // 2 + comb(q1, 2) + q1 * (len(huecos) + len(dem) - q1 + 1) + W1
