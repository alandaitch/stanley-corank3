"""Núcleo propio de la revisión: geometrías ponderadas, vector h por definición,
verificador de ideales y una implementación propia de D' firmado (con recorte).

No importa nada del material revisado.
"""
from itertools import combinations, product
from math import comb
import random


# ---------- geometrías ----------

def pg2(q):
    """Puntos y rectas de PG(2,q), q primo."""
    pts = []
    for x in range(q):
        for y in range(q):
            pts.append((x, y, 1))
    for x in range(q):
        pts.append((x, 1, 0))
    pts.append((1, 0, 0))
    idx = {p: i for i, p in enumerate(pts)}
    lines = set()
    for a, b, c in pts:  # rectas = mismos vectores normalizados (dualidad)
        L = frozenset(i for i, (x, y, z) in enumerate(pts) if (a * x + b * y + c * z) % q == 0)
        lines.add(L)
    return len(pts), [set(L) for L in lines]


def restringir(lines, S):
    """Restricción a S: rectas con al menos dos puntos de S. Devuelve lista de frozensets."""
    S = set(S)
    out = []
    for L in lines:
        M = L & S
        if len(M) >= 2:
            out.append(frozenset(M))
    return out


def completar(m, bloques):
    """Espacio lineal sobre range(m): bloques dados (sin pares repetidos) + rectas de dos puntos."""
    usados = set()
    out = []
    for B in bloques:
        out.append(frozenset(B))
        for p in combinations(sorted(B), 2):
            usados.add(p)
    for p in combinations(range(m), 2):
        if p not in usados:
            out.append(frozenset(p))
    return out


def espacio_aleatorio(m, rng, nb, tmin=3, tmax=8):
    usados = set()
    bloques = []
    for _ in range(nb):
        t = rng.randint(tmin, min(tmax, m - 1))
        B = tuple(sorted(rng.sample(range(m), t)))
        ps = set(combinations(B, 2))
        if not ps & usados:
            bloques.append(B)
            usados |= ps
    return completar(m, bloques)


def es_espacio_lineal(pts, lines):
    pts = set(pts)
    vistos = set()
    for L in lines:
        assert L <= pts and len(L) >= 2
        for p in combinations(sorted(L), 2):
            if p in vistos:
                return False
            vistos.add(p)
    return len(vistos) == comb(len(pts), 2)


def rango3(pts, lines):
    return not any(L >= set(pts) for L in lines)


# ---------- vector h por definición ----------

def h_por_conteo(pts, lines, w):
    """h del dual M=N*. f_i(M) = #generadores de N de tamaño n-i.
    No generadores: vacío, subconjuntos dentro de una clase, y de rango 2 dentro de una recta."""
    n = sum(w[p] for p in pts)
    d = n - 3
    noGen = [0] * (n + 1)
    noGen[0] = 1
    for p in pts:
        for s in range(1, w[p] + 1):
            noGen[s] += comb(w[p], s)
    for L in lines:
        wl = sum(w[p] for p in L)
        for s in range(2, wl + 1):
            r2 = comb(wl, s) - sum(comb(w[p], s) for p in L)
            noGen[s] += r2
    f = [comb(n, n - i) - noGen[n - i] for i in range(d + 1)]
    # h(y) = sum f_i y^i (1-y)^{d-i}
    h = [0] * (d + 1)
    for i, fi in enumerate(f):
        for j in range(d - i + 1):
            h[i + j] += fi * comb(d - i, j) * (-1) ** j
    return h


def h_fuerza_bruta(pts, lines, w):
    """Por definición literal: subconjuntos de elementos, rango por soporte."""
    elems = [(p, c) for p in pts for c in range(w[p])]
    n = len(elems)
    d = n - 3
    f = [0] * (d + 1)
    lines = [frozenset(L) for L in lines]
    for mask in range(1 << n):
        sup = frozenset(elems[i][0] for i in range(n) if mask >> i & 1)
        if len(sup) < 2:
            continue
        if any(sup <= L for L in lines):
            continue
        sz = bin(mask).count('1')
        i = n - sz
        if 0 <= i <= d:
            f[i] += 1
    h = [0] * (d + 1)
    for i, fi in enumerate(f):
        for j in range(d - i + 1):
            h[i + j] += fi * comb(d - i, j) * (-1) ** j
    return h


# ---------- verificador de ideales ----------

def verificar_ideal(monos, h):
    """monos: conjunto de ternas. Comprueba cierre por divisores, pureza y función de Hilbert."""
    S = set(monos)
    for (a, b, c) in S:
        if min(a, b, c) < 0:
            return 'negativo'
        for v in ((a - 1, b, c), (a, b - 1, c), (a, b, c - 1)):
            if min(v) >= 0 and v not in S:
                return 'no cerrado'
    maxdeg = None
    for (a, b, c) in S:
        if (a + 1, b, c) in S or (a, b + 1, c) in S or (a, b, c + 1) in S:
            continue
        g = a + b + c
        if maxdeg is None:
            maxdeg = g
        elif g != maxdeg:
            return 'no puro'
    cnt = [0] * (len(h) + 5)
    for m in S:
        g = sum(m)
        if g >= len(cnt):
            return 'grado excesivo'
        cnt[g] += 1
    hh = list(h)
    while hh and hh[-1] == 0:
        hh.pop()
    cc = cnt[:]
    while cc and cc[-1] == 0:
        cc.pop()
    if cc != hh:
        return 'hilbert distinta'
    return 'ok'


# ---------- parámetros ----------

def parametros(pts, lines, w):
    mass = lambda L: sum(w[p] for p in L)
    n = sum(w[p] for p in pts)
    orden = sorted(lines, key=mass, reverse=True)
    A = orden[0]
    K = mass(A)
    k = n - K
    J = mass(orden[1]) - 2
    sec = orden[1:]
    R = [sum(max(0, mass(L) - i - 1) for L in sec) for i in range(1, J + 1)]
    return dict(n=n, K=K, k=k, J=J, R=R, A=A)


# ---------- D' firmado propio ----------

def dprima(K, k, R):
    """Devuelve (ok, cadenas, motivo). Filas: K de longitud k, una de cada 1..k-1.
    Recorte de niveles finales con necesidad cero en cada ronda."""
    J = len(R)
    filas = [k] * K + list(range(k - 1, 0, -1))  # multiconjunto de longitudes libres
    filas.sort(reverse=True)
    nu = list(R)
    p = J
    cadenas = []
    while True:
        while p > 0 and nu[p - 1] == 0:
            p -= 1
        if p == 0:
            return True, cadenas, 'ok'
        if len(filas) < p + 1:
            return False, cadenas, 'sin f_p'
        fp = filas[p]
        u = [min(k, fp + p - i) for i in range(p + 1)]
        q = 0
        while q < p and nu[q] >= u[q + 1]:
            q += 1
        cadena = []
        if q > 0:
            for i in range(1, q + 1):
                nu[i - 1] -= u[i]
                cadena.append(u[i])
            filas = filas[q + 1:]
        for i in range(q + 1, p + 1):
            v = nu[i - 1]
            if v > 0:
                need = 2 if i == 1 else 1
                cand = [j for j in range(len(filas)) if filas[j] >= v]
                if len(cand) < need:
                    return False, cadenas, 'sin reserva'
                for j in sorted(cand[-need:], reverse=True):
                    filas.pop(j)
                cadena.append(v)
                nu[i - 1] = 0
        if cadena:
            cadenas.append(cadena)
        if q == 0:
            if any(nu):
                return False, cadenas, 'resto'
            return True, cadenas, 'ok'
        p = q


def chequear_cadenas(K, k, R, cadenas):
    n = K + k
    J = len(R)
    sumas = [0] * J
    pedidos = []
    for c in cadenas:
        if not c:
            return 'vacia'
        for a, b in zip(c, c[1:]):
            if not (b < a or (a == b == k)):
                return 'orden'
        for i, v in enumerate(c):
            if v < 1 or v > k:
                return 'rango'
            if i >= J:
                return 'nivel'
            sumas[i] += v
            pedidos.append(v)
        pedidos.append(c[0])
    if sumas != list(R):
        return 'sumas'
    for u in range(1, k + 1):
        if sum(1 for v in pedidos if v >= u) > n - u:
            return 'capacidad'
    return 'ok'


def ideal_desde_cadenas(n, k, cadenas):
    """Sección 4 del informe, implementada de nuevo."""
    # composición del piso 1: ladrillos (id de cadena, tamaño) y unidades (None,1)
    def tam(c, s):
        return 1 + sum(1 for v in c if v >= s)
    comp = []
    for ci, c in enumerate(cadenas):
        if c[0] >= 1:
            comp.append([ci, tam(c, 1)])
    tot = sum(x[1] for x in comp)
    W1 = n - 1
    assert tot <= W1, 'composición excedida'
    comp += [[None, 1] for _ in range(W1 - tot)]
    monos = set()
    for s in range(1, k + 1):
        W = n - s
        partes = [x[1] for x in comp]
        assert sum(partes) == W, ('suma', s, sum(partes), W)
        cortes = []
        acc = 0
        for x in partes[:-1]:
            acc += x
            cortes.append(acc)
        # celda (a,b) en E sii existe corte l con b < l < W - a
        for a in range(W):
            top = max((l for l in cortes if l < W - a), default=0)
            for b in range(top):
                monos.add((a, b, s - 1))
        if s == k:
            break
        # transición a s+1
        afect = [i for i, x in enumerate(comp) if x[0] is not None and tam(cadenas[x[0]], s + 1) == x[1] - 1]
        nuevo = []
        if afect:
            last = afect[-1]
            for i, x in enumerate(comp):
                if i in afect:
                    w = x[1] - 1
                    cid = x[0] if w >= 2 else None
                    nuevo.append([cid, w])
                    if i != last:
                        nuevo.append([None, 1])
                else:
                    nuevo.append(x)
        else:
            j = max(i for i, x in enumerate(comp) if x[0] is None and x[1] == 1)
            nuevo = comp[:j] + comp[j + 1:]
        comp = nuevo
    return monos
