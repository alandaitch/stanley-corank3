"""Revisor, ronda 3. Herramientas propias, sin codigo del autor.

- hvec_perfil: h(N(a)^*) por conteo de conjuntos generadores (Tutte T_N(1,y)).
- Escalera E del orden, filas por regiones, chequeo de teselado, marcas, d por DP,
  ideal del lema 0 por columnas, cierre, pureza y funcion de Hilbert.
"""
from math import comb


def lineas_perfil(rayos, ext3):
    """Tamanos (en Q) y si pasan por p. ext3: exteriores de >= 3 puntos."""
    W = sum(rayos)
    pares = sum(rayos[i] * rayos[j] for i in range(len(rayos)) for j in range(i + 1, len(rayos)))
    e2 = pares - sum(comb(l, 2) for l in ext3)
    assert e2 >= 0, "perfil imposible"
    return W, e2


def hvec_perfil(rayos, ext3, a):
    """h-vector de N(a)^*: h_i = coef de y^(n-3-i) en T_N(1,y)."""
    W, e2 = lineas_perfil(rayos, ext3)
    n = W + a
    # rectas: (tamano ponderado, lista de pesos de sus puntos)
    lines = [(g + a, [a] + [1] * g) for g in rayos]
    lines += [(l, [1] * l) for l in ext3]
    lines += [(2, [1, 1])] * e2
    pts_w = [a] + [1] * W
    T = [0] * (n + 1)  # coeficientes de T(1,y) en y
    for k in range(0, n + 1):
        r = (1 if k == 0 else 0)
        if k >= 1:
            r += sum(comb(w, k) for w in pts_w)
        for s, ws in lines:
            r += comb(s, k) - (1 if k == 0 else sum(comb(w, k) for w in ws))
        sk = comb(n, k) - r
        if k < 3:
            assert sk == 0, (k, sk)
            continue
        e = k - 3
        # (y-1)^e
        for i in range(e + 1):
            T[i] += sk * comb(e, i) * (-1) ** (e - i)
    d = n - 3
    assert all(T[i] == 0 for i in range(d + 1, n + 1))
    return [T[d - i] for i in range(d + 1)]


def geometria(orden):
    """1-based: g[j], h[j]=g1+..+g_{j-1}, L[j] (torre j en [L_j, L_j+g_j)), j=2..t."""
    t = len(orden)
    g = {j: orden[j - 1] for j in range(1, t + 1)}
    h, acc = {}, 0
    for j in range(1, t + 1):
        h[j] = acc
        acc += g[j]
    L = {t: 0}
    for j in range(t - 1, 1, -1):
        L[j] = L[j + 1] + g[j + 1]
    return t, g, h, L


def ancho_fila(orden, y):
    t, g, h, L = geometria(orden)
    return sum(g[j] for j in range(2, t + 1) if h[j] > y)


def construir(orden, regiones):
    """regiones: lista de (x0, estados), estados[y] = tupla de partes (o None) para y=0,1,...
    Devuelve marcas por fila (columnas de celda) y chequea teselado exacto de cada fila."""
    t, g, h, L = geometria(orden)
    alto = h[t]
    marcas = []
    errores = []
    for y in range(alto):
        w = ancho_fila(orden, y)
        cubre = [0] * w
        mk = set()
        for x0, est in regiones:
            if y >= len(est) or est[y] is None:
                continue
            pos = x0
            for part in est[y]:
                assert part >= 1
                for c in range(pos, pos + part):
                    if c < 0 or c >= w:
                        errores.append(("fuera", y, c))
                    else:
                        cubre[c] += 1
                pos += part
                mk.add(pos - 1)
        if any(v != 1 for v in cubre):
            errores.append(("tesela", y, [i for i, v in enumerate(cubre) if v != 1][:5]))
        marcas.append(mk)
    return marcas, errores


def apoyo(marcas):
    for y in range(len(marcas) - 1):
        for c in marcas[y + 1]:
            if c not in marcas[y] and (c + 1) not in marcas[y]:
                return False, (y + 1, c)
    return True, None


def histo(orden, marcas, regiones):
    """Cuenta segmentos por ancho a partir de las marcas por fila."""
    cnt = {}
    for y, mk in enumerate(marcas):
        prev = -1
        for c in sorted(mk):
            w = c - prev
            cnt[w] = cnt.get(w, 0) + 1
            prev = c
    return cnt


def verificar_ideal(orden, marcas, a, hv):
    """Ideal del lema 0 por columnas. Devuelve (cerrado, puro, hilbert_ok, detalle)."""
    t, g, h, L = geometria(orden)
    W = sum(orden)
    alto = h[t]
    E = {}
    for y in range(alto):
        for x in range(ancho_fila(orden, y)):
            E[(x, y)] = True
    # d por DP desde arriba-derecha
    d = {}
    for y in range(alto - 1, -1, -1):
        for x in range(ancho_fila(orden, y) - 1, -1, -1):
            if x in marcas[y]:
                d[(x, y)] = 0
            else:
                cands = [d[c] for c in ((x + 1, y), (x, y + 1)) if c in d]
                d[(x, y)] = 1 + min(cands) if cands else 10 ** 9
    top = {}
    for (x, y) in E:
        hh = W - 2 - x - y - d[(x, y)]
        if hh < 0:
            return False, False, False, ("h<0", x, y)
        top[(x, y)] = a + hh - 1  # mayor z de la columna
    # cierre: columnas no crecen al subir x o y
    for (x, y), tp in top.items():
        for c in ((x + 1, y), (x, y + 1)):
            if c in top and top[c] > tp:
                return False, False, False, ("cierre", x, y)
    # pureza
    deg = None
    for (x, y), tp in top.items():
        z = tp
        if top.get((x + 1, y), -1) < z and top.get((x, y + 1), -1) < z:
            dd = x + y + z
            if deg is None:
                deg = dd
            elif dd != deg:
                return True, False, False, ("puro", x, y, dd, deg)
    hil = [0] * (W + a + 2)
    for (x, y), tp in top.items():
        for z in range(tp + 1):
            hil[x + y + z] += 1
    while hil and hil[-1] == 0:
        hil.pop()
    return True, True, hil == hv, (deg, hil[:6], hv[:6])
