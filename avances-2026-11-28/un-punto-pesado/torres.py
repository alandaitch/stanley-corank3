"""Teorema de las torres: diseno transversal TD(t,g) con su centro de peso libre.

1. matriz(m, g): la matriz N de la prueba (induccion en m, aditividad en g).
2. pared(t, g, N): escalera E de los rayos (g,...,g), filas por torres, marcas.
3. ideal_N(...): ideal tridimensional del criterio de marcas, apilado con peso a.
Todo se controla contra el vector h calculado por definicion.
"""
import itertools
import sys
from collections import Counter
from verificador import control_completo, hvec_por_rectas, hvec_fuerza_bruta


def matriz(m, g):
    """N[w][c] >= 0 enteros, 1<=w,c<=m, con
    sum_c c*N[w][c] = g para todo w y sum_w w*N[w][c] = g para todo c.
    Requiere g >= m >= 0. Sigue la demostracion del lema 2."""
    assert g >= m >= 0
    N = [[0] * (m + 1) for _ in range(m + 1)]
    if m == 0:
        return N
    if g >= 2 * m:
        A = matriz(m, m)
        B = matriz(m, g - m)
        for w in range(1, m + 1):
            for c in range(1, m + 1):
                N[w][c] = A[w][c] + B[w][c]
        return N
    r = g - m  # 0 <= r <= m-1
    if r == 0:
        for w in range(1, m):
            N[w][m - w] += 1
            N[w][w] += 1
        N[m][m] += 1
        return N
    for w in range(r, m + 1):
        N[w][g - w] += 1
        N[w][w] += 1
    if r >= 2:
        S = matriz(r - 1, g)
        for w in range(1, r):
            for c in range(1, r):
                N[w][c] += S[w][c]
    return N


def control_matriz(m, g, N):
    for w in range(1, m + 1):
        if sum(c * N[w][c] for c in range(1, m + 1)) != g:
            return False
    for c in range(1, m + 1):
        if sum(w * N[w][c] for w in range(1, m + 1)) != g:
            return False
    return all(N[w][c] >= 0 for w in range(m + 1) for c in range(m + 1))


def pared(t, g):
    """Devuelve (E, marcas). Columnas de cuadrados a=0..t-2; la torre de la
    columna a es c=t-1-a y todas sus filas usan la misma composicion."""
    m = t - 1
    N = matriz(m, g)
    assert control_matriz(m, g, N)
    comp = {}
    for c in range(1, m + 1):
        partes = []
        for w in range(m, 0, -1):
            partes += [w] * N[w][c]
        assert sum(partes) == g
        comp[c] = partes
    E, U = set(), set()
    W = t * g
    for y in range((t - 1) * g):
        j = y // g + 1
        ancho = (t - j) * g
        assert ancho == W - j * g
        for a in range(t - j):
            x0 = a * g
            for w in comp[t - 1 - a]:
                for x in range(x0, x0 + w):
                    E.add((x, y))
                U.add((x0 + w - 1, y))
                x0 += w
    return E, U


def distancias(E, U):
    d = {}
    for (x, y) in sorted(E, key=lambda v: -(v[0] + v[1])):
        if (x, y) in U:
            d[(x, y)] = 0
        else:
            vec = [d[v] for v in ((x + 1, y), (x, y + 1)) if v in E]
            d[(x, y)] = 1 + min(vec) if vec else 10 ** 9
    return d


def escalera_rayos(t, g):
    W = t * g
    E = set()
    for j in range(1, t):
        l = j * g
        for x in range(W - l):
            for y in range(l):
                E.add((x, y))
    return E


def ideal_N(t, g, a):
    W = t * g
    E, U = pared(t, g)
    assert E == escalera_rayos(t, g)
    d = distancias(E, U)
    I = {(x, y, z) for (x, y) in E for z in range(a)}
    for (x, y), dv in d.items():
        h = W - 2 - x - y - dv
        for z in range(h):
            I.add((x, y, a + z))
    return I, d


def histograma_ok(t, g, d):
    cnt = Counter(d.values())
    # objetivo: g^2 rectas exteriores de t puntos: (t-1-v) sitios a distancia v
    return all(cnt.get(v, 0) == g * g * (t - 1 - v) for v in range(t - 1)) and \
        sum(cnt.values()) == g * g * t * (t - 1) // 2


def td_afin(t, q):
    """TD(t,q) dentro de AG(2,q), q primo: t columnas, mas el centro (punto
    del infinito de las columnas). Devuelve (pesos-indices, rectas)."""
    pts = [(x, y) for x in range(t) for y in range(q)]
    idx = {p: i for i, p in enumerate(pts)}
    centro = len(pts)
    rectas = [frozenset([idx[(x, y)] for y in range(q)] + [centro]) for x in range(t)]
    for s in range(q):
        for b in range(q):
            rectas.append(frozenset(idx[(x, (s * x + b) % q)] for x in range(t)))
    return len(pts) + 1, rectas, centro


def td_latino(g):
    """TD(3,g) desde el cuadrado latino ciclico de orden g (cualquier g)."""
    pts = [(i, y) for i in range(3) for y in range(g)]
    idx = {p: i for i, p in enumerate(pts)}
    centro = len(pts)
    rectas = [frozenset([idx[(i, y)] for y in range(g)] + [centro]) for i in range(3)]
    for r in range(g):
        for c in range(g):
            rectas.append(frozenset([idx[(0, r)], idx[(1, c)], idx[(2, (r + c) % g)]]))
    return len(pts) + 1, rectas, centro


def es_espacio(n, rectas):
    vistos = set()
    for R in rectas:
        for par in itertools.combinations(sorted(R), 2):
            if par in vistos:
                return False
            vistos.add(par)
    return len(vistos) == n * (n - 1) // 2


if __name__ == "__main__":
    # 1. la matriz existe para todo m <= 40 y m <= g <= 4m+3
    nm = 0
    for m in range(0, 41):
        for g in range(m, 4 * m + 4):
            assert control_matriz(m, g, matriz(m, g)), (m, g)
            nm += 1
    print("matrices controladas:", nm, flush=True)
    # 2. ideales completos contra el vector h por definicion
    casos = []
    for q in (2, 3, 5, 7):
        for t in range(2, q + 2 if q > 2 else 3):
            if t <= q + 1:
                if t <= q:
                    casos.append(("AG%d-t%d" % (q, t), t, q) + td_afin(t, q))
    for g in (2, 4, 6):
        casos.append(("latino%d" % g, 3, g) + td_latino(g))
    total = 0
    for nom, t, g, n, rectas, centro in casos:
        assert es_espacio(n, rectas), nom
        _, d = ideal_N(t, g, 1)
        assert histograma_ok(t, g, d), nom
        for a in (1, 2, 3, 7):
            pesos = [1] * n
            pesos[centro] = a
            H = hvec_por_rectas(pesos, rectas)
            if sum(pesos) <= 16:
                assert H == hvec_fuerza_bruta(pesos, rectas), nom
            I, _ = ideal_N(t, g, a)
            ok, info = control_completo(I, H)
            assert ok, (nom, a, info)
            total += 1
        print(nom, "W=%d" % (t * g), "ok", flush=True)
    print("ideales controlados:", total)
    # 3. solo la pared (histograma y escalera) para parametros mayores
    np_ = 0
    for g in range(2, 23):
        for t in range(2, g + 2):
            E, U = pared(t, g)
            assert E == escalera_rayos(t, g)
            d = distancias(E, U)
            assert histograma_ok(t, g, d), (t, g)
            np_ += 1
    print("paredes controladas (2<=g<=22, 2<=t<=g+1):", np_)
