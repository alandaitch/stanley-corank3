"""Criterio (B'') del Lema 28 y comparación con (B') del Lema 25.

Sólo usa el perfil: tamaños de rayos sin p y tamaños de exteriores.
"""
from math import comb, isqrt
from algT import torre, demandas, algoritmo_T


def primera_ronda(k, g, Z, E):
    """Datos de la primera ronda: q1, W1, delta1 = u0-u1, pago u1."""
    log = []
    Zs = set(Z)
    filas = sorted([k] * g + [x for x in range(k - 1, 0, -1) if x not in Zs], reverse=True)
    J = len(E)
    if J == 0:
        return dict(q1=0, W1=0, d1=0, u1=k, filas=filas)
    fp = filas[J]
    u = [min(k, fp + J - i) for i in range(J + 1)]
    q = 0
    while q < J and E[q] >= u[q + 1]:
        q += 1
    W1 = sum(filas[i] - u[i] for i in range(q + 1)) if q > 0 else 0
    rest = filas[q + 1:] if q > 0 else list(filas)
    for i in range(q + 1, J + 1):
        rho = E[i - 1]
        if rho > 0:
            for _ in range(2 if i == 1 else 1):
                w = min(x for x in rest if x >= rho)
                rest.remove(w)
                W1 += w - rho
    return dict(q1=q, W1=W1, d1=(u[0] - u[1]) if q > 0 else 0, u1=u[1], filas=filas)


def hipotesis_N(k, g, Z, E, filas):
    """(N1), (N2), (N3) del Lema 23, con demandas E (estrictamente decrecientes)."""
    J = len(E)
    h = len(Z)
    if any(E[i] <= E[i + 1] for i in range(J - 1)) or (J and E[-1] <= 0):
        return "demandas no decrecientes"
    if k < h + J + 1:
        return "N1"
    if len(filas) <= J or any(filas[j] < k - j for j in range(J + 1)):
        return "N2"
    beta = [E[i] - (E[i + 1] if i + 1 < J else 0) for i in range(J)]  # beta[i-1] = beta_i
    for i in range(2, J + 1):
        if not any(E[i - 1] - k <= comb(v, 2) - i * v for v in range(1, beta[i - 2] + 1)):
            return "N3"
    return None


def criterios(rayos, ext, g):
    """Devuelve dict con e, (B'), (B''), hipótesis y si T termina."""
    W = sum(rayos)
    k, js, Z = torre(rayos, g)
    E = demandas(ext)
    J = len(E)
    e = len(ext)
    h = len(Z)
    H = [W - s - js[s - 1] for s in range(1, k + 1)]
    if any(H[s] > H[s - 1] for s in range(1, k)):
        return None
    r = primera_ronda(k, g, Z, E)
    assert sum(r['filas']) - (2 * E[0] + sum(E[1:]) if J else 0) == e, 'identidad de área'
    hip = hipotesis_N(k, g, Z, E, r['filas'])
    q1, W1 = r['q1'], r['W1']
    Bp = k // 2 + comb(q1, 2) + q1 * (h + J - q1 + 1) + W1
    resto = E[0] - 1 - (k if (q1 >= 1 and r['d1'] == 0) else 0) if J else 0
    kappa = min(k // 2, isqrt(max(resto, 0)))
    Bpp = kappa + comb(q1, 2) + q1 * (h + J - q1 + 1) + W1 - 1
    T = algoritmo_T(k, g, Z, E) is not None
    return dict(g=g, k=k, h=h, J=J, e=e, q1=q1, W1=W1, d1=r['d1'], E1=E[0] if J else 0,
                kappa=kappa, Bp=Bp, Bpp=Bpp, hip=hip,
                okBp=(hip is None and (q1 == 0 or e >= Bp)),
                okBpp=(hip is None and (q1 == 0 or e >= Bpp)), T=T)
