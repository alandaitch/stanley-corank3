"""Teorema de las baldosas: un embaldosado de E por rectangulos da una pila con pared.

E = E(orden). La fila y del bloque i tiene ancho G_i. Una baldosa es un rectangulo de celdas de E.
Marcas: la fila de arriba y la columna derecha de cada baldosa.
f(x) = distancia a la marca mas cercana hacia arriba o hacia la derecha.
Contenido de una baldosa a x b (b = lado menor, d = diferencia de lados):
  (1 - d) rectas de b puntos y (d + 1) rectas de b + 1 puntos. Una recta de 1 punto no cuenta.
Si el contenido total coincide con las exteriores, las marcas dan una pila fina con primer piso anidado en la pared.
"""
import itertools
from functools import lru_cache

import base as B

K = B.K


def contenido(a, b):
    """Vector de contenido de una baldosa a x b como dict tamano -> coeficiente."""
    if a < b:
        a, b = b, a
    d = a - b
    c = {}
    if b >= 2 and 1 - d != 0:
        c[b] = 1 - d
    c[b + 1] = c.get(b + 1, 0) + d + 1
    return c


def sumar(c1, c2):
    out = dict(c1)
    for k, v in c2.items():
        out[k] = out.get(k, 0) + v
        if out[k] == 0:
            del out[k]
    return out


def celdas_E(orden):
    om = B.anchos(orden)
    return {(x, y) for y, w in enumerate(om) for x in range(w)}


def marcas_de(baldosas):
    U = set()
    for (x0, y0, a, b) in baldosas:  # a columnas, b filas
        for x in range(x0, x0 + a):
            U.add((x, y0 + b - 1))
        for y in range(y0, y0 + b):
            U.add((x0 + a - 1, y))
    return U


def distancias(orden, U):
    """f(x) por recurrencia desde arriba a la derecha."""
    E = celdas_E(orden)
    f = {}
    for (x, y) in sorted(E, key=lambda c: -(c[0] + c[1])):
        if (x, y) in U:
            f[(x, y)] = 0
            continue
        vec = [f[c] for c in ((x + 1, y), (x, y + 1)) if c in E]
        assert vec, ("esquina sin marca", x, y)
        f[(x, y)] = 1 + min(vec)
    return f


def histograma_ok(f, ext_todas):
    mx = max(max(f.values()), max(ext_todas)) + 1
    for v in range(mx + 1):
        if sum(1 for d in f.values() if d == v) != sum(max(l - 1 - v, 0) for l in ext_todas):
            return False
    return True


def pisos_de(orden, U):
    """Pisos de la pila: cortes = marcas de cada antidiagonal. Devuelve lista de composiciones."""
    W = sum(orden)
    comps = []
    s = 1
    while True:
        d = W - 2 - s
        cortes = sorted(y + 1 for (x, y) in U if x + y == d)
        if d < 0 or not cortes:
            break
        comp, prev = [], 0
        for l in cortes:
            comp.append(l - prev)
            prev = l
        comp.append(W - s - prev)
        comps.append(tuple(comp))
        s += 1
    return comps


def verificar_pila(m, R, p, orden, comps, pesos_a=(1, 2, 5)):
    """Pila de N(a): piso de p con espesor a, luego los pisos finos. Ventanas e ideal contra h."""
    for a in pesos_a:
        pesos = [1] * m
        pesos[p] = a
        h = K.hvec(m, R, pesos)
        taus = [a] + [1] * len(comps)
        todo = [tuple(orden)] + list(comps)
        if not K.ventanas_ok(taus, todo):
            return False, "ventanas"
        ok, msg = K.verificar(taus, todo, h)
        if not ok:
            return False, "a=%d %s" % (a, msg)
    return True, "ok"


@lru_cache(maxsize=None)
def particiones(n, tope=None):
    """Particiones de n con partes <= tope, como tuplas decrecientes."""
    if tope is None:
        tope = n
    if n == 0:
        return ((),)
    out = []
    for k in range(min(n, tope), 0, -1):
        for r in particiones(n - k, k):
            out.append((k,) + r)
    return tuple(out)


def contenidos_bloque(g, G, lmax):
    """Contenidos posibles de un bloque g x G embaldosado por una grilla. dict contenido -> (filas, columnas)."""
    out = {}
    for lam in particiones(g):
        for mu in particiones(G):
            c = {}
            for r in lam:
                for cc in mu:
                    c = sumar(c, contenido(cc, r))
            if any(k > lmax for k in c):
                continue
            clave = tuple(sorted(c.items()))
            if clave not in out:
                out[clave] = (lam, mu)
    return out


def buscar_grillas(orden, ext_todas):
    """Busca una grilla por bloque con contenido total igual a las exteriores. Devuelve baldosas o None."""
    t = len(orden)
    lmax = max(ext_todas)
    meta = {}
    for l in ext_todas:
        meta[l] = meta.get(l, 0) + 1
    W = sum(orden)
    h = list(itertools.accumulate(orden))
    bloques = [(orden[i], W - h[i]) for i in range(t - 1)]
    opciones = [contenidos_bloque(g, G, lmax) for g, G in bloques]
    # programacion dinamica sobre bloques con el contenido acumulado
    estados = {(): []}
    for i, op in enumerate(opciones):
        nuevos = {}
        for acc, camino in estados.items():
            for clave, eleccion in op.items():
                c = sumar(dict(acc), dict(clave))
                if any(v > meta.get(k, 0) + 40 for k, v in c.items()):
                    continue
                cl = tuple(sorted(c.items()))
                if cl not in nuevos:
                    nuevos[cl] = camino + [eleccion]
        estados = nuevos
        if len(estados) > 200000:
            return None
    fin = tuple(sorted(meta.items()))
    if fin not in estados:
        return None
    baldosas = []
    for i, (lam, mu) in enumerate(estados[fin]):
        y0 = h[i - 1] if i > 0 else 0
        y = y0
        for r in lam:
            x = 0
            for cc in mu:
                baldosas.append((x, y, cc, r))
                x += cc
            y += r
    return baldosas
