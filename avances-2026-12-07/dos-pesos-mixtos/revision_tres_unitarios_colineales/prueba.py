"""Control independiente de las particiones y del ideal de orden."""
from collections import Counter
from itertools import combinations_with_replacement as multis, accumulate
from math import comb
from functools import cache


def partes(n, limite):
    if not n:
        yield ()
    for a in range(1, min(n, limite) + 1):
        for b in partes(n - a, a):
            yield (a,) + b


@cache
def refinamientos(v):
    # Guardamos también el orden que lleva los cortes de v a cortes de w.
    if not v:
        return {(): ()}
    return {tuple(sorted(p + q)): p + q for p in partes(v[0], v[0])
            for q in refinamientos(v[1:]).values()}


def perfiles(s):
    filas = list(partes(s, s))
    coste = {u: sum(max(0, 2 * i - 3) for i in u) for u in filas}
    perfiles = {tuple(sorted(u + v + w)): 0 for u, v, w in multis(filas, 3)
                if coste[u] + coste[v] + coste[w] <= 2 * s}
    numero = len(perfiles)
    for v in filas:
        for orden in refinamientos(v).values():
            for u in filas:
                llave = tuple(sorted(u + v + orden))
                if llave in perfiles:
                    perfiles[llave] += 1
                    if s <= 7:
                        yield u[::-1], v[::-1], orden[::-1]
    assert min(perfiles.values()) >= 1
    print(s, len(filas), numero, sum(perfiles.values()))


def grado(total):
    return {(a, b, total - a - b) for a in range(total + 1)
            for b in range(total + 1 - a)}


def ver(s, g, u, v, w, libres, ramas):
    d = s + g
    largas = [i for i in (g,) + u + v + w + libres if i >= 3]
    altas = sorted(largas, reverse=True)
    if sum(altas[:2]) > d + 1 or any(i > d for i in altas):
        return
    pares = comb(d, 2) - sum(comb(i, 2) for i in (g,) + u + v + w + libres)
    if pares < 0:
        return
    # Serie calculada directamente a partir de todas las rectas.
    rectas = [3 + 2 * g] + [2 * i + 1 for i in u + v + w]
    rectas += [2 * i for i in libres] + [4] * pares
    h = [comb(j + 2, 2) - sum(comb(max(j - 2 * d - 1 + a, 0), 2)
                              for a in rectas) for j in range(2 * d + 1)]
    assert h[-3] >= (h[-4] if len(h) > 3 else 0)
    otros = [i for i in w + libres if i >= 3]
    r, t = max(0, max(u) - 2), max(0, max(v) - 2)
    base = d >= 3 and d not in altas
    conos = set()
    if base:
        if r + t + sum(i - 2 for i in otros) > d - 2:
            if r or t:
                ramas['un lado con exceso'] += 1
                if r:
                    u = u[::-1]
                if t:
                    v, w = v[::-1], w[::-1]
            else:
                ramas['sin lados con exceso'] += 1
                conos.add((0, 0, d - otros.pop()))
            r = 0
        else:
            ramas['normal', bool(r) + bool(t)] += 1
        for eje, fila in enumerate((u, v)):
            b = 0
            for k in (g,) + fila:
                if k >= 3:
                    conos.add((eje * b, (1 - eje) * b, d - b - k))
                b += k
        for k in otros:
            conos.add((r, d - k - r, 0))
            r += k - 2
        assert len(conos) == len(largas) and all(min(a) >= 0 for a in conos), (s, g, u, v, w, libres, conos, altas)
    else:
        ramas['rango bajo'] += 1
    # Se enumeran solamente los maximales. El cierre por divisores determina la serie.
    superior = {(2 * x + 1, 2 * y + 1, 2 * z + 1) for x, y, z in grado(d - 3)
                if base and not any(a <= x and b <= y and c <= z for a, b, c in conos)}
    for l, fila in enumerate((u, v, w)):
        eje = int(l != 0)
        superior = {(x + 1 - eje, y + eje, z) for x, y, z in superior}
        for c in accumulate((2 * g + l,) + tuple(2 * i for i in fila[:-1])):
            if c:
                superior.add(((c - 1) * eje, (c - 1) * (1 - eje), 2 * d + l - c - 1))
    for j in range(2 * d, -1, -1):
        assert len(superior) == h[j], (s, g, u, v, w, libres, j)
        superior = {(x - 1, y, z) for x, y, z in superior if x} | {
            (x, y - 1, z) for x, y, z in superior if y} | {
            (x, y, z - 1) for x, y, z in superior if z}


ramas = Counter()
print('s, particiones, perfiles, redistribuciones con refinamiento')
for s in range(1, 17):
    for u, v, w in perfiles(s):
        resto = 2 * s - sum(max(0, 2 * a - 3) for a in u + v + w)
        for g in range(4):
            for R in range(1 + (resto - (g == 0)) // 2):
                for anchos in partes(R, R):
                    ver(s, g, u, v, w, tuple(2 + i for i in anchos), ramas)
print(ramas)
print('ideales', sum(ramas.values()))
