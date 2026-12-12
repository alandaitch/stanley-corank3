"""Revisión de TEOREMA_PAR.md: biblioteca propia.

Sale del texto de TEOREMA_R.md (§1 y §3) y de TEOREMA_R_ES.md (§1).
No usa código del autor. La única excepción es barrido.factible, el modelo por punto.
Un vector es (n, m, H, C, V, V3). Una columna libre es F = (c, v, z).
Un último par designado es Z = (s, h, nu).
"""
import os
import sys
from functools import lru_cache
from itertools import combinations_with_replacement

INF = 10 ** 9

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, '..', 'busquedas_cuadrados'))


def factible(n, m, H, C, V, V3):
    import barrido
    return barrido.factible(n, m, H, C, V, V3)


def holgura(n, m, H, C, V, V3):
    return n * m - 4 * C - 2 * H - 2 * V - 3 * V3


# ---------------------------------------------------------------- O(K, m, tau)

def O_fuerza(K, m):
    """Enumera los repartos de treses en K cajas (multiconjuntos de t).
    Devuelve dict tau -> menor cantidad de cajas con resto m - 3t impar."""
    M = m // 3
    mejor = {}
    for ts in combinations_with_replacement(range(M + 1), K):
        tau = sum(ts)
        impares = sum((m - 3 * t) % 2 for t in ts)
        if impares < mejor.get(tau, INF):
            mejor[tau] = impares
    return mejor


@lru_cache(maxsize=None)
def O_tabla(K, m):
    """Programación dinámica caja por caja. Lista indexada por tau."""
    M = m // 3
    tope = K * M
    mejor = [0] + [INF] * tope
    for _ in range(K):
        nuevo = [INF] * (tope + 1)
        for s, o in enumerate(mejor):
            if o >= INF:
                continue
            for t in range(M + 1):
                if s + t > tope:
                    break
                o2 = o + (m - 3 * t) % 2
                if o2 < nuevo[s + t]:
                    nuevo[s + t] = o2
        mejor = nuevo
    return tuple(mejor)


def O(K, m, tau):
    if tau < 0:
        return INF
    tab = O_tabla(K, m)
    return tab[tau] if tau < len(tab) else INF


def O_regla_par(K, m, tau):
    """La regla de TEOREMA_PAR, §1 (m par, K par)."""
    M = m // 3
    if M % 2 == 1:
        if tau > K * M:
            return INF
        return max(tau % 2, tau - K * (M - 1))
    if tau + tau % 2 > K * M:
        return INF
    return tau % 2


# ---------------------------------------------------------------- columnas y acceso

def columna(c, v, z, cola=()):
    col = []
    for _ in range(c):
        col += ['2a', 'a', '0']
    for _ in range(v):
        col += ['a', '0']
    col += ['0'] * z
    col += list(cola)
    return col


def acceso_de(col):
    """Menor b con la fila 3b nula. Una fila que no existe no es nula."""
    b = 0
    while 3 * b < len(col):
        if col[3 * b] == '0':
            return b
        b += 1
    return INF


def acc(c, v, z):
    return acceso_de(columna(c, v, z))


def acc_es(c, v, z):
    return acceso_de(columna(c, v, z, cola=('a', '0')))


# ---------------------------------------------------------------- hipótesis R

def cumple_R(n, m, H, C, V, V3, F):
    c, v, z = F
    if min(c, v, z) < 0 or 3 * c + 2 * v + z != m or c > V3 or v > V:
        return False
    M = m // 3
    tau = V3 - c
    if acc(c, v, z) < min(M, tau):
        return False
    o = O(n - 1, m, tau)
    if o >= INF:
        return False
    D = holgura(n, m, H, C, V, V3)
    return D - z >= max(0, o - 2 * H)


def todas_F(m):
    for c in range(m // 3 + 1):
        for v in range((m - 3 * c) // 2 + 1):
            yield (c, v, m - 3 * c - 2 * v)


def hipotesis_R(n, m, H, C, V, V3):
    for F in todas_F(m):
        if cumple_R(n, m, H, C, V, V3, F):
            return F
    return None


def F_lema(n, m, H, C, V, V3):
    """La F de la prueba del Lema R par, escrita desde el texto. None en a1 y a2."""
    M = m // 3
    r = m - 3 * M
    D = holgura(n, m, H, C, V, V3)
    if V3 < M:
        v = min(V, (m - 3 * V3) // 2)
        return (V3, v, m - 3 * V3 - 2 * v)
    if r == 0:
        return (M, 0, 0)
    if r == 2:
        if V >= 1:
            return (M, 1, 0)
        if D <= 1:
            return None
        return (M, 0, 2)
    if V >= 2:
        return (M - 1, 2, 0)
    if D == 0:
        return None
    return (M, 0, 1)


def caso(n, m, H, C, V, V3):
    """'a1', 'a2' u '' según las definiciones del Lema R par."""
    M = m // 3
    r = m - 3 * M
    D = holgura(n, m, H, C, V, V3)
    if r == 2 and V == 0 and V3 >= M and D <= 1:
        return 'a1'
    if r == 1 and V <= 1 and V3 >= M and D == 0:
        return 'a2'
    return ''


# ---------------------------------------------------------------- hipótesis R-es y R-ew

def _cola_comun(n, m, Cs, Hs, Vs, ts, holg, x):
    """(E*) y (P*). holg es Delta - z (es) o Delta + 2 - z (ew)."""
    if min(Cs, Hs, Vs, ts) < 0:
        return False
    o = O(n - 3, m, ts)
    if o >= INF:
        return False
    if holg < max(0, o - 2 * Hs):
        return False
    if Hs == 0 and Vs == 0 and ts >= 1:
        if Cs < 1:
            return False
        if n == 5 and (m - 2 * Cs) % 3 == 2:
            return False
    return True


def cumple_es(n, m, H, C, V, V3, F, Z):
    c, v, z = F
    s, h, nu = Z
    if min(c, v, z) < 0 or 3 * c + 2 * v + z != m - 2:
        return False
    if nu not in (0, 2) or s < 1 or h < 0:
        return False
    x = m - 2 * s - h - nu
    if x < 0 or x % 3:
        return False
    if x // 3 > acc_es(c, v, z):
        return False
    D = holgura(n, m, H, C, V, V3)
    return _cola_comun(n, m, C - 1 - s, H - h, V + 1 - v - nu, V3 - c - 2 * x // 3, D - z, x)


def cumple_ew(n, m, H, C, V, V3, F, Z):
    c, v, z = F
    s, h, nu = Z
    if min(c, v, z) < 0 or 3 * c + 2 * v + z != m:
        return False
    if nu not in (0, 2) or s < 0 or h < 1:
        return False
    x = m - 2 * s - h - nu
    if x < 0 or x % 3:
        return False
    if x // 3 > acc(c, v, z):
        return False
    D = holgura(n, m, H, C, V, V3)
    return _cola_comun(n, m, C - s, H - 1 - h, V - v - nu, V3 - c - 2 * x // 3, D + 2 - z, x)


def todas_Z(m, modo):
    for nu in (0, 2):
        for s in range(0 if modo == 'ew' else 1, m // 2 + 1):
            for h in range(1 if modo == 'ew' else 0, m - 2 * s - nu + 1):
                x = m - 2 * s - h - nu
                if x >= 0 and x % 3 == 0:
                    yield (s, h, nu)


def admitida_es(n, m, H, C, V, V3):
    for F in todas_F(m - 2):
        for Z in todas_Z(m, 'es'):
            if cumple_es(n, m, H, C, V, V3, F, Z):
                return (F, Z)
    return None


def admitida_ew(n, m, H, C, V, V3):
    for F in todas_F(m):
        for Z in todas_Z(m, 'ew'):
            if cumple_ew(n, m, H, C, V, V3, F, Z):
                return (F, Z)
    return None


# ---------------------------------------------------------------- candidatos de la tabla de la §2

def candidatos(n, m, H, C, V, V3):
    """Lista (modo, F, Z) en el orden de la tabla. Escrita desde el texto."""
    M = m // 3
    filas = []
    k = caso(n, m, H, C, V, V3)
    if k == 'a1':
        filas = [('es', (M, 0, 0), M), ('ew', (M, 0, 2), M)]
    elif k == 'a2':
        filas = [('es', (M - 1, 1, 0), M - 1), ('ew', (M, 0, 1), M), ('ew', (M - 1, 1, 2), M)]
    out = []
    for modo, F, ymax in filas:
        c = F[0]
        yF = min(ymax, (V3 - c) // 2)
        for y in (yF, yF - 1, yF - 2):
            R = m - 3 * y
            if modo == 'es':
                s0 = min(C - 1, R // 2)
                ss = (s0, s0 - 1, s0 - 2, 1, 2, 3)
            else:
                s1 = min(C, (R - 1) // 2)
                ss = (0, 1, 2, s1)
            for s in ss:
                out.append((modo, F, (s, R - 2 * s, 0), y))
    return out


def primer_candidato(n, m, H, C, V, V3):
    for modo, F, Z, y in candidatos(n, m, H, C, V, V3):
        if y < 0:
            continue
        f = cumple_es if modo == 'es' else cumple_ew
        if f(n, m, H, C, V, V3, F, Z):
            return (modo, F, Z)
    return None


# ---------------------------------------------------------------- recorrido relajado

def vectores_relajados(n, m):
    """m par, C >= 1, V3 >= 1, Delta >= 0, (H1) y (H2). Es el conjunto de la §4."""
    p = (n - 1) // 2
    M = m // 3
    for C in range(1, p * m // 2 + 1):
        for H in range(0, p * m - 2 * C + 1):
            for V3 in range(1, n * M + 1):
                resto = n * m - 4 * C - 2 * H - 3 * V3
                if resto < 0:
                    break
                for V in range(0, resto // 2 + 1):
                    yield (n, m, H, C, V, V3)
