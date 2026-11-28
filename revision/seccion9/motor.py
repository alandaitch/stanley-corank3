"""Motor propio del revisor de la seccion 9.

- datos(K, k, big): J, b, beta, R a partir de los tamanos (sin usar el codigo del autor).
- hipotesis: (S2), (S1*), c_hat, e_j, phi.
- corrida(K, k, big, hip): Algoritmo D con filas identificadas. Verifica en cada ronda
  el Hecho 1, el Hecho 2, la disyuncion de S_j(t) y N_t, la cota con z_t, (O3),
  y, si hip es True, la afirmacion del Paso 1 y la asignacion del Paso 2.
  Devuelve (cadenas o None, cantidad de chequeos).
"""
import os
import sys
from math import comb

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.normpath(os.path.join(AQUI, "..", ".."))
if RAIZ not in sys.path:
    sys.path.insert(0, RAIZ)


def datos(K, k, big):
    ms = [s - 1 for s in big if s >= 3]
    J = max(ms) - 1
    area = k * K + comb(k, 2)
    usado = sum(comb(m + 1, 2) for m in ms)
    assert usado <= area
    b = len(ms) + (area - usado)
    beta = [b] + [sum(1 for m in ms if m >= j + 1) for j in range(1, J + 2)]
    R = [0] * (J + 3)
    for j in range(1, J + 2):
        R[j] = sum(max(0, m - j) for m in ms)
    return J, b, beta, R


def chat(k, j, Rn):
    c = 0
    while k + (c + 1) + (j + 2) * comb(c + 1, 2) <= Rn:
        c += 1
    return c


def ej(n, k, j, Rn):
    return min((n - 1) // (j + 2) - 1, chat(k, j, Rn))


def S2(k, J, b):
    return 2 * (k // 2) + (J - 1) * (J + 2) <= 2 * b


def holgura_S2(k, J, b):
    return b - (k // 2 + (J - 1) * (J + 2) // 2)


def S1star_j(K, k, J, beta, R, j):
    if R[j + 1] <= k:
        return True
    return ej(K + k, k, j, R[j + 1]) + (J - j) <= beta[j]


def S1star(K, k, J, beta, R):
    return all(S1star_j(K, k, J, beta, R, j) for j in range(1, J))


def phi_ok(k, J):
    return 24 * k > 24 * (J - 1) * (J - 2) + (2 * J - 1) ** 2


class Falla(Exception):
    pass


def corrida(K, k, big, hip=False):
    J, b, beta, R = datos(K, k, big)
    n = K + k
    largo = {}
    for i in range(K):
        largo[("B", i)] = k
    for l in range(1, k):
        largo[("E", l)] = l
    libres = set(largo)
    reservadas = set()
    nu = [0] + [R[j] for j in range(1, J + 1)] + [0]
    p = J
    S = [set() for _ in range(J + 1)]
    c = [0] * (J + 1)
    cadenas = []
    chk = 0
    t = 0
    while p >= 1:
        t += 1
        f = sorted(libres, key=lambda r: (-largo[r], r))
        z = len(reservadas)
        maxlib = largo[f[0]] if f else 0
        N = {r for r in reservadas if largo[r] < maxlib}
        if not z <= J - p:
            raise Falla(("z_t > J - p_t", t))
        # Hecho 1
        if t == 2:
            for i in range(2, J + 1):
                if R[i] == k:
                    if not (p == i and nu[i] == 0):
                        raise Falla(("Hecho 1", i, p, nu[i]))
                    chk += 1
        for j in range(1, p):
            D = nu[j] - nu[j + 1]
            if D != beta[j] - c[j] - len(S[j]):
                raise Falla(("Hecho 2", t, j, D, beta[j], c[j], len(S[j])))
            if S[j] & N:
                raise Falla(("S y N no disjuntos", t, j))
            if any(largo[r] <= maxlib for r in S[j]):
                raise Falla(("fila de S no mayor que las libres", t, j))
            if not S[j] <= reservadas:
                raise Falla(("S no reservada", t, j))
            if len(S[j]) + len(N) > z:
                raise Falla(("|S|+|N| > z", t, j))
            if t >= 2 and R[j + 1] >= k and c[j] > ej(n, k, j, R[j + 1]):
                raise Falla(("Lema 7 e", t, j))
            chk += 1
        # paso 2
        q = 0
        while q < p and q + 1 < len(f) and nu[q + 1] >= largo[f[q + 1]]:
            q += 1
        # contabilidad de r_j(t), c_j(t) para niveles j+1 regulares (j+1 <= q)
        for j in range(0, q):
            a, bb = largo[f[j]], largo[f[j + 1]]
            rr = {r for r in reservadas if bb < largo[r] < a}
            g = a - bb
            if bb == k:
                if g != 0:
                    raise Falla(("O3 bloque", t, j))
            else:
                if g != 1 + len(rr):
                    raise Falla(("O3 escalera", t, j, g, len(rr)))
                if j >= 1:
                    c[j] += 1
                    if S[j] & rr:
                        raise Falla(("O4", t, j))
                    S[j] |= rr
        cad = []
        if q >= 1:
            for i in range(1, q + 1):
                cad.append(largo[f[i]])
                nu[i] -= largo[f[i]]
            for r in f[:q + 1]:
                libres.discard(r)
        # Paso 1 y Paso 2 de la prueba (solo con hipotesis)
        if hip and q < p:
            for i in range(q + 1, p):
                if nu[i + 1] >= 1:
                    if not nu[i] - nu[i + 1] >= len(N) + 1:
                        raise Falla(("Paso 1", t, i, nu[i] - nu[i + 1], len(N)))
                    chk += 1
            if nu[q + 1] >= 1:
                if len(f) <= q + 1 or not nu[q + 1] < largo[f[q + 1]]:
                    raise Falla(("Lema 6 i", t))
                for e in range(q + 2, p + 1):
                    if nu[e] >= 1:
                        lo, hi = nu[e], nu[e - 1]
                        if hi >= largo[f[q + 1]]:
                            raise Falla(("intervalo no menor que f_(q+1)", t, e))
                        enint = [r for r in largo if lo <= largo[r] < hi]
                        if not all(r in libres or r in N for r in enint):
                            raise Falla(("Paso 2: fila del intervalo fuera de N_t", t, e))
                        if not any(r in libres for r in enint):
                            raise Falla(("Paso 2: intervalo sin fila libre", t, e))
                        chk += 1
        # paso 4
        ult = None
        for i in range(q + 1, p + 1):
            rho = nu[i]
            if ult is not None and not (rho < ult or rho == ult == 0):
                return None, chk
            ult = rho
            if rho == 0:
                continue
            for _ in range(2 if i == 1 else 1):
                cand = [r for r in libres if largo[r] >= rho]
                if not cand:
                    return None, chk
                r = min(cand, key=lambda r: (largo[r], r))
                libres.discard(r)
                reservadas.add(r)
            cad.append(rho)
            nu[i] = 0
        if cad:
            cadenas.append(cad)
        p = q
    return cadenas, chk


# ---------- espacios lineales ----------

def tamanos_desde_bloques(n, bloques):
    """bloques: lista de conjuntos (rectas de 3 o mas puntos) que se cortan en <= 1 punto.
    Devuelve (K, k, big, b_real) con L0 una recta mayor."""
    s = sorted((len(B) for B in bloques), reverse=True)
    K = s[0]
    big = s[1:]
    pares = comb(n, 2) - sum(comb(x, 2) for x in s)
    b_real = len(s) - 1 + pares
    return K, n - K, big, b_real


def pg_lineas(q):
    pts = []
    for a in range(q):
        for b_ in range(q):
            pts.append((1, a, b_))
    for b_ in range(q):
        pts.append((0, 1, b_))
    pts.append((0, 0, 1))
    idx = {pt: i for i, pt in enumerate(pts)}
    lineas = []
    for L in pts:
        lineas.append(frozenset(i for i, P in enumerate(pts) if sum(x * y for x, y in zip(L, P)) % q == 0))
    return len(pts), lineas


def restringir(lineas, sub):
    sub = set(sub)
    out = []
    for L in lineas:
        I = L & sub
        if len(I) >= 3:
            out.append(frozenset(I))
    return out
