"""Busqueda exacta de cadenas (C1)+(C2) en un tablero perforado, por programacion lineal entera (scipy.milp / HiGHS).

Variables: n[i][v] = cantidad de etiquetas de nivel i iguales a v (1 <= i <= J, 1 <= v <= k).
Restricciones:
  - (C1) suma_v v * n[i][v] = nu_i.
  - (C2) T(s) = #{nivel 1 >= s} + suma_i #{nivel i >= s} <= H_s, con H_s = filas de largo >= s.
  - Encadenado (Hall con vecindades anidadas): #{nivel i+1 >= t} <= #{nivel i >= t+1} para t < k,
    y #{nivel i+1 = k} <= #{nivel i = k}.
  - Opcional sin_empates: n[2][k] = 0 (ninguna cadena tiene dos etiquetas iguales a k; T <= 1).
Las cadenas se arman emparejando niveles ordenados de mayor a menor. El resultado se controla con
verify_chains_C1_C2 de control_teorema_od.py, que no depende de esta busqueda."""
import numpy as np
from scipy.optimize import milp, LinearConstraint, Bounds


def filas_H(k, r, agujeros):
    ag = set(agujeros)
    return [None] + [r + sum(1 for l in range(s, k) if l not in ag) for s in range(1, k + 1)]


def cadenas_exactas(k, r, agujeros, nu, sin_empates=False, limite_s=60, H=None):
    """Si H (lista indexada 1..k) no es None, usa ese perfil de capacidad en lugar del tablero (k, r, agujeros)."""
    J = len(nu) - 1
    if J == 0 or max(nu) == 0:
        return []
    if H is None:
        H = filas_H(k, r, agujeros)
    if min(H[1:]) < 0:
        return None
    nv = J * k
    idx = lambda i, v: (i - 1) * k + (v - 1)
    A, lo, hi = [], [], []

    def fila(coefs, a, b):
        row = np.zeros(nv)
        for j, c in coefs:
            row[j] += c
        A.append(row)
        lo.append(a)
        hi.append(b)

    for i in range(1, J + 1):
        fila([(idx(i, v), v) for v in range(1, k + 1)], nu[i], nu[i])
    for s in range(1, k + 1):
        coefs = [(idx(1, v), 1) for v in range(s, k + 1)]
        coefs += [(idx(i, v), 1) for i in range(1, J + 1) for v in range(s, k + 1)]
        fila(coefs, -np.inf, H[s])
    for i in range(1, J):
        for t in range(1, k):
            coefs = [(idx(i + 1, v), 1) for v in range(t, k + 1)] + [(idx(i, v), -1) for v in range(t + 1, k + 1)]
            fila(coefs, -np.inf, 0)
        fila([(idx(i + 1, k), 1), (idx(i, k), -1)], -np.inf, 0)
    ub = np.full(nv, np.inf)
    if sin_empates and J >= 2:
        ub[idx(2, k)] = 0
    # objetivo: minimizar la cantidad de etiquetas iguales a k en niveles >= 2 (desempate hacia T chico)
    c = np.zeros(nv)
    for i in range(2, J + 1):
        c[idx(i, k)] = 1
    res = milp(c, constraints=LinearConstraint(np.array(A), lo, hi), integrality=np.ones(nv),
               bounds=Bounds(np.zeros(nv), ub), options={'time_limit': limite_s})
    if res.status != 0 or res.x is None:
        return None
    n = np.rint(res.x).astype(int)
    niveles = []
    for i in range(1, J + 1):
        et = []
        for v in range(k, 0, -1):
            et += [v] * int(n[idx(i, v)])
        niveles.append(et)
    cad = [[v] for v in niveles[0]]
    for i in range(1, J):
        for j, v in enumerate(niveles[i]):
            cad[j].append(v)
    return [tuple(c) for c in cad]


def verifica_M1_M2(k, H, nu, ch):
    """Control independiente de (M1) y (M2) de MT con un perfil H (lista indexada 1..k):
    etiquetas en [1, k], estrictamente decrecientes salvo empates en k, sumas por nivel = nu, T(s) <= H_s."""
    J = len(nu) - 1
    sumas = [0] * (J + 1)
    for c in ch:
        if not c or len(c) > J:
            return False
        for i, v in enumerate(c, 1):
            if not (1 <= v <= k):
                return False
            sumas[i] += v
            if i >= 2 and not (c[i - 2] > v or c[i - 2] == v == k):
                return False
    if sumas[1:] != list(nu[1:]):
        return False
    for s in range(1, k + 1):
        T = sum(1 + sum(1 for v in c if v >= s) for c in ch if c[0] >= s)
        if T > H[s]:
            return False
    return True
