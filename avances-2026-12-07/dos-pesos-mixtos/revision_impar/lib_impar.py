"""Biblioteca propia de la revisión de TEOREMA_IMPAR.md.

Escrita desde TEOREMA_R (§1 a §3), TEOREMA_R_PRIMA (§1), TEOREMA_R_ES (§1)
y la tabla de candidatos de TEOREMA_IMPAR (§2). No usa impar.py.

Vector: (n, m, H, C, V, V3). F = (c, v, z). Z* = (s, h, nu).
"""
from functools import lru_cache

INF = float('inf')


# ---------------------------------------------------------------- O(K, m, tau)

@lru_cache(maxsize=None)
def O_dp(K, m, tau):
    """Menor cantidad de cajas con resto impar. Programación dinámica por cajas."""
    M = m // 3
    if tau < 0:
        return INF
    # best[s] = menor cantidad de restos impares con suma s, tras k cajas
    best = {0: 0}
    for _ in range(K):
        nuevo = {}
        for s, o in best.items():
            for t in range(M + 1):
                s2 = s + t
                if s2 > tau:
                    break
                o2 = o + ((m - 3 * t) % 2)
                if o2 < nuevo.get(s2, INF):
                    nuevo[s2] = o2
        best = nuevo
    return best.get(tau, INF)


def O_fuerza_bruta(K, m, tau):
    """Recorre todo multiconjunto de K valores t en [0, M] con suma tau."""
    M = m // 3
    mejor = INF

    def rec(k, minimo, resto, impares):
        nonlocal mejor
        if k == K:
            if resto == 0 and impares < mejor:
                mejor = impares
            return
        # cotas: quedan K - k cajas, cada una aporta entre minimo y M
        if resto < minimo * (K - k) or resto > M * (K - k):
            return
        for t in range(minimo, M + 1):
            if t > resto:
                break
            rec(k + 1, t, resto - t, impares + ((m - 3 * t) % 2))

    rec(0, 0, tau, 0)
    return mejor


def O_regla(K, m, tau):
    """La regla de TEOREMA_IMPAR, §1. Pide m impar y K par >= 2."""
    assert m % 2 == 1 and K % 2 == 0 and K >= 2
    M = m // 3
    if tau > K * M:
        return INF
    if M % 2 == 1:
        return max(K - tau, tau % 2)
    return max(K - tau, tau % 2, tau - K * (M - 1))


# ---------------------------------------------------------------- acceso

def acc(c, v, z):
    """TEOREMA_R, §1."""
    if v == 0 and z >= 1:
        return c
    if (v == 1 and z >= 2) or v >= 2:
        return c + 1
    return INF


def acc_es(c, v, z):
    """TEOREMA_R_ES, §1."""
    if v == 0 and z >= 1:
        return c
    if (v, z) in ((0, 0), (1, 1)):
        return INF
    return c + 1


def holgura(n, m, H, C, V, V3):
    return n * m - 4 * C - 2 * H - 2 * V - 3 * V3


# ---------------------------------------------------------------- hipótesis

def hip_R(vec, F):
    """TEOREMA_R, §1: (F) y (E)."""
    n, m, H, C, V, V3 = vec
    c, v, z = F
    if min(c, v, z) < 0 or 3 * c + 2 * v + z != m:
        return False
    if c > V3 or v > V:
        return False
    N = n - 1
    tau = V3 - c
    D = holgura(*vec)
    if acc(c, v, z) < min(m // 3, tau):
        return False
    O = O_dp(N, m, tau)
    if O == INF:
        return False
    return D - z >= max(0, O - 2 * H)


def hip_Rp(vec, F):
    """TEOREMA_R_PRIMA, §1: empaque justo y (F1)."""
    n, m, H, C, V, V3 = vec
    c, v, z = F
    if min(c, v, z) < 0 or 3 * c + 2 * v + z != m:
        return False
    if c > V3 or v > V:
        return False
    N = n - 1
    tau = V3 - c
    D = holgura(*vec)
    if tau > N:
        return False
    if D - z != max(0, N - tau - 2 * H):
        return False
    return acc(c, v, z) >= min(1, tau)


def _ultimo_par(m, Z):
    s, h, nu = Z
    if nu not in (0, 2) or s < 0 or h < 0:
        return None
    x = m - 2 * s - h - nu
    if x < 0 or x % 3 != 0:
        return None
    return x


def _p_estrella(n, m, Cs, Hs, Vs, ts):
    if Hs == 0 and Vs == 0 and ts >= 1:
        if Cs < 1:
            return False
        if n == 5 and (m - 2 * Cs) % 3 == 2:
            return False
    return True


def hip_Res(vec, F, Z):
    """TEOREMA_R_ES, §1, hipótesis R-es."""
    n, m, H, C, V, V3 = vec
    c, v, z = F
    s, h, nu = Z
    if min(c, v, z) < 0 or 3 * c + 2 * v + z != m - 2:
        return False
    x = _ultimo_par(m, Z)
    if x is None or s < 1:
        return False
    Cs, Hs, Vs, ts = C - 1 - s, H - h, V + 1 - v - nu, V3 - c - 2 * x // 3
    if min(Cs, Hs, Vs, ts) < 0:
        return False
    D = holgura(*vec)
    O = O_dp(n - 3, m, ts)
    if O == INF:
        return False
    if D - z < max(0, O - 2 * Hs):
        return False
    if x // 3 > acc_es(c, v, z):
        return False
    return _p_estrella(n, m, Cs, Hs, Vs, ts)


def hip_Rew(vec, F, Z):
    """TEOREMA_R_ES, §1, hipótesis R-ew."""
    n, m, H, C, V, V3 = vec
    c, v, z = F
    s, h, nu = Z
    if min(c, v, z) < 0 or 3 * c + 2 * v + z != m:
        return False
    x = _ultimo_par(m, Z)
    if x is None or h < 1:
        return False
    Cs, Hs, Vs, ts = C - s, H - 1 - h, V - v - nu, V3 - c - 2 * x // 3
    if min(Cs, Hs, Vs, ts) < 0:
        return False
    D = holgura(*vec)
    O = O_dp(n - 3, m, ts)
    if O == INF:
        return False
    if D + 2 - z < max(0, O - 2 * Hs):
        return False
    if x // 3 > acc(c, v, z):
        return False
    return _p_estrella(n, m, Cs, Hs, Vs, ts)


HIP = {'R': lambda vec, F, Z: hip_R(vec, F),
       "R'": lambda vec, F, Z: hip_Rp(vec, F),
       'R-es': hip_Res,
       'R-ew': hip_Rew}


# ---------------------------------------------------------------- candidatos

def candidatos(vec):
    """La tabla de TEOREMA_IMPAR, §2, en su orden. Devuelve (fila, tipo, F, Z)."""
    n, m, H, C, V, V3 = vec
    N = n - 1
    M, r = m // 3, m % 3
    mu = (m - 1) // 2
    D = holgura(*vec)
    dR = 2 * (n * mu - 2 * C - V - V3)
    c0 = min(V3, M)
    out = []
    out.append((1, 'R', (c0, 0, m - 3 * c0), None))
    out.append((2, 'R', (c0, 1, m - 3 * c0 - 2), None))
    v3 = min(V, (m - 3 * c0 + 3) // 2)
    out.append((3, 'R', (c0 - 1, v3, m - 3 * (c0 - 1) - 2 * v3), None))
    c4 = dR + 1
    v4 = min(V, (m - 3 * dR - 3) // 2)
    out.append((4, "R'", (c4, v4, m - 3 * c4 - 2 * v4), None))
    v5 = min(V, (m - 3 * c0) // 2)
    out.append((5, "R'", (c0, v5, m - 3 * c0 - 2 * v5), None))
    out.append((6, "R'", (c0, v5 - 1, m - 3 * c0 - 2 * (v5 - 1)), None))
    if r in (1, 2):
        if r == 1:
            Fes, Few = (M - 1, 1, 0), (M, 0, 1)
        else:
            Fes, Few = (M, 0, 0), (M, 0, 2)
        c = Fes[0]
        y0 = min(M, (V3 - c) // 2)
        y1 = min(M, (V3 - c - N + 2 + D + 2 * H) // 2)
        for fila, y in ((7, y0), (8, y1), (9, y1 - 1)):
            Ry = m - 3 * y
            sy = min(C - 1, Ry // 2)
            out.append((fila, 'R-es', Fes, (sy, Ry - 2 * sy, 0)))
        y = min(M, (V3 - M) // 2)
        out.append((10, 'R-ew', Few, (0, m - 3 * y, 0)))
    return out


def primer_candidato(vec, filas=None):
    for fila, tipo, F, Z in candidatos(vec):
        if filas is not None and fila not in filas:
            continue
        if HIP[tipo](vec, F, Z):
            return fila, tipo, F, Z
    return None


# ---------------------------------------------------------------- búsqueda completa

def todas_F(m, alto):
    for c in range(alto // 3 + 1):
        for v in range((alto - 3 * c) // 2 + 1):
            yield (c, v, alto - 3 * c - 2 * v)


def todos_Z(m):
    for nu in (0, 2):
        for s in range((m - nu) // 2 + 1):
            for h in range(m - nu - 2 * s + 1):
                if (m - 2 * s - h - nu) % 3 == 0:
                    yield (s, h, nu)


def alguna_R(vec):
    return any(hip_R(vec, F) for F in todas_F(vec[1], vec[1]))


def alguna_Rp(vec):
    return any(hip_Rp(vec, F) for F in todas_F(vec[1], vec[1]))


def alguna_Res(vec):
    m = vec[1]
    return any(hip_Res(vec, F, Z) for F in todas_F(m, m - 2) for Z in todos_Z(m))


def alguna_Rew(vec):
    m = vec[1]
    return any(hip_Rew(vec, F, Z) for F in todas_F(m, m) for Z in todos_Z(m))


# ---------------------------------------------------------------- conjunto relajado

def delta_franja(n, m, C):
    p, mu = (n - 1) // 2, (m - 1) // 2
    return p * mu + 1 - C


def relajados(n, m):
    """m impar >= 5, C >= 1, V3 >= 1, delta > p y las cotas (N1), (N2), (N3), V3 <= nM.

    (N1) Delta >= 0. (N2) V + V3 <= n mu - 2C. (N3) 2C + H <= p m.
    """
    p, mu, M = (n - 1) // 2, (m - 1) // 2, m // 3
    for C in range(1, p * mu - p + 1):          # delta > p  <=>  C <= p mu - p
        for V3 in range(1, n * M + 1):
            for V in range(0, n * mu - 2 * C - V3 + 1):
                for H in range(0, p * m - 2 * C + 1):
                    if holgura(n, m, H, C, V, V3) < 0:
                        break
                    yield (n, m, H, C, V, V3)


def parte(vec):
    V = vec[4]
    D = holgura(*vec)
    return 'B' if (V <= 1 and D <= 1) else 'A'
