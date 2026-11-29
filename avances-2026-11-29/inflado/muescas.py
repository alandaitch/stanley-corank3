"""Regla de muescas: camino en el plano xy por una muesca de cada piso de una pila fina.

Pila fina: pisos z = 0..k-1, fila z = composicion de W - z (W = n - 1).
Muesca del ladrillo j del piso z: (L_{j-1}, W - z - L_j), con L las sumas parciales.
Lema N (RESULTADO.md): si las muescas elegidas forman una cadena y sus valores c cumplen
  #{z : c_z = v} + [2 <= v <= W - k] = #{rayos de p con tamano >= v}   para todo v >= 2,
entonces el camino por las muescas da una particion con (C1) y seccion H_{S/p}.

Funciones:
  buscar(rows, rayos): devuelve la lista de (z, j) o None.
  hilb_rapido(T): funcion de Hilbert de la clausura de T por alturas.
  h_formula(m, rectas, pesos): vector h del dual por la formula de rectas (otra via).
"""
import sys
from collections import Counter


def notch(row, j, W):
    L0 = sum(row[:j - 1])
    L1 = L0 + row[j - 1]
    return (L0, W - L1)


def necesidad(rayos, W, k):
    """need[v] = #{rayos >= v} - [v <= W - k], para v >= 2. None si alguna queda negativa."""
    need = {}
    vmax = max(max(rayos), W - k)
    for v in range(2, vmax + 1):
        x = sum(1 for g in rayos if g >= v) - (1 if v <= W - k else 0)
        if x < 0:
            return None
        if x:
            need[v] = x
    return need


def buscar(rows, rayos, limite=200000):
    k = len(rows)
    W = sum(rows[0]) if rows else None
    if k == 0:
        return None
    need = necesidad(rayos, W, k)
    if need is None:
        return None
    total_need = sum(need.values())
    if total_need > k:
        return None
    nodos = [0]
    eleccion = [None] * k
    cadena = []  # lista de muescas (orden por grado), con multiplicidad

    def compatible(q):
        for r in cadena:
            if not ((q[0] <= r[0] and q[1] <= r[1]) or (q[0] >= r[0] and q[1] >= r[1])):
                return False
        return True

    def rec(z, falta):
        nodos[0] += 1
        if nodos[0] > limite:
            return False
        if z == k:
            return falta == 0
        if falta > k - z:
            return False
        row = rows[z]
        Wz = W - z
        cand = []
        for j in range(1, len(row) + 1):
            c = row[j - 1]
            if c >= 2:
                if need.get(c, 0) <= 0:
                    continue
            q = notch(row, j, Wz)
            cand.append((0 if c >= 2 else 1, j, c, q))
        cand.sort()
        vistos = set()
        for _, j, c, q in cand:
            if (c, q) in vistos:
                continue
            vistos.add((c, q))
            if c < 2 and falta >= k - z:
                continue
            if not compatible(q):
                continue
            cadena.append(q)
            eleccion[z] = (j, c)
            if c >= 2:
                need[c] -= 1
            ok = rec(z + 1, falta - (1 if c >= 2 else 0))
            if c >= 2:
                need[c] += 1
            cadena.pop()
            if ok:
                return True
            if nodos[0] > limite:
                return False
        return False

    if rec(0, total_need):
        return list(eleccion)
    return "limite" if nodos[0] > limite else None


def palabra(rows, eleccion):
    """Camino (lista de letras 0 = x, 1 = y) que pasa por las muescas elegidas."""
    W = sum(rows[0])
    qs = sorted(set(notch(rows[z], j, W - z) for z, (j, c) in enumerate(eleccion)), key=lambda q: q[0] + q[1])
    w = []
    cur = (0, 0)
    for q in qs:
        assert q[0] >= cur[0] and q[1] >= cur[1]
        w += [0] * (q[0] - cur[0]) + [1] * (q[1] - cur[1])
        cur = q
    return w


def hilb_rapido(T):
    if not T:
        return [0]
    X = max(t[0] for t in T) + 1
    Y = max(t[1] for t in T) + 1
    h = [[0] * (Y + 1) for _ in range(X + 1)]
    for t in T:
        h[t[0]][t[1]] = max(h[t[0]][t[1]], t[2] + 1)
    for x in range(X - 1, -1, -1):
        for y in range(Y - 1, -1, -1):
            h[x][y] = max(h[x][y], h[x + 1][y], h[x][y + 1])
    d = max(sum(t) for t in T)
    out = [0] * (d + 1)
    for x in range(X):
        for y in range(Y):
            for z in range(h[x][y]):
                out[x + y + z] += 1
    return out


def h_formula(m, rectas, pesos):
    """Coeficientes de (1 - sum_L y^(n-w(L)) + sum_p (d_p-1) y^(n-a_p) + D y^n)/(1-y)^3 hasta n-3.
    rectas: todas las rectas (incluidas las de dos puntos)."""
    n = sum(pesos)
    num = Counter()
    num[0] += 1
    D = len(rectas) - 1
    deg = [0] * m
    for L in rectas:
        num[n - sum(pesos[x] for x in L)] -= 1
        for x in L:
            deg[x] += 1
    for p in range(m):
        num[n - pesos[p]] += deg[p] - 1
        D -= deg[p] - 1
    num[n] += D
    d = n - 3
    poly = [num.get(i, 0) for i in range(d + 1)]
    for _ in range(3):
        acc = 0
        for i in range(d + 1):
            acc += poly[i]
            poly[i] = acc
    return poly
