"""Control de UNA desde las incidencias y los monomios. Ejecutar sin -O.
Codex, 7 de diciembre de 2026. Ningún humano revisó este código.
"""
from collections import Counter
from itertools import combinations
from pathlib import Path
from random import Random
import signal
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'virtual-extension'))
from grande import construir, verificar
from control_indep import original_lines, hilbert, check_ideal


def datos(azar, m, U, V, W, cero):
    # Numeramos primero los B y después los tres A. Cada fila A
    # recibe columnas distintas, con grados globales 1, 2 o 3.
    tipos = [1]*U + [2]*V + [3]*W
    destinos = [[] for _ in range(3)]
    i = 0
    for j, t in enumerate(tipos):
        for _ in range(t):
            destinos[i % 3].append(j)
            i += 1
    for _ in range(250):
        usados = [set() for _ in tipos]
        pares = {}
        for x, visitas in enumerate(destinos, m):
            for y, j in zip(azar.sample(range(m), m), visitas):
                if y in usados[j]:
                    break
                usados[j].update((x, y))
                pares[y, x] = j
            else:
                continue
            break
        else:
            break
    else:
        raise AssertionError('falló la generación')
    for x, y in combinations(range(m, m+3), 2):
        libres = [j for j in range(U) if usados[j].isdisjoint((x, y))]
        if libres and azar.random() < 0.65:
            j = azar.choice(libres)
            pares[x, y] = j
            usados[j].update((x, y))
    faltan = set(combinations(range(m), 2))
    if not cero:
        for j in azar.sample(range(len(tipos)), len(tipos)):
            libres = sorted(faltan)
            azar.shuffle(libres)
            for x, y in libres:
                if usados[j].isdisjoint((x, y)) and azar.random() < 0.5:
                    pares[x, y] = j
                    usados[j].update((x, y))
                    faltan.remove((x, y))
    for par in sorted(faltan):
        if cero or azar.random() < 0.3:
            pares[par] = len(tipos)
            tipos.append(0)
    return tipos, pares


def plano(fila):
    # Coordenada corta izquierda = prefijo.
    falta = sum(fila)
    pared = set()
    corte = 0
    for ancho in fila:
        falta -= ancho
        pared.update((u, v) for u in range(corte, corte+ancho) for v in range(falta))
        corte += ancho
    return pared


def apilar(base, fila, espesor):
    pared = plano(fila)
    assert all((x, y) in pared for x, y, z in base)
    return {(x, y, z+espesor) for x, y, z in base} | {
        (x, y, z) for x, y in pared for z in range(espesor)}


def elegir(U, V, d, p, aa):
    uno = sorted(range(U), key=lambda j: (p[j], j in aa))
    dos = sorted(range(U, U+V), key=p.__getitem__)
    if V < d:
        return uno[:-1], uno[-1], 'V<d'
    if V == d:
        if p[uno[-1]] <= p[dos[-1]]:
            return uno, dos[-1], 'V=d,b2>=b1'
        return dos, uno[-1], 'V=d,b1>b2'
    nmax = sum(p[j] == p[dos[-1]] for j in dos)
    return dos[:(-2 if nmax == 2 else -1)], dos[-1], 'V>d'


def ensayo(azar, m, U, V, W, cero, stats):
    tipos, pares = datos(azar, m, U, V, W, cero)
    t = dict(enumerate(tipos))
    g = {j: azar.randint(1, 3) for j in t}
    aa = {j for (x, y), j in pares.items() if x >= m}
    p = Counter(j for (x, y), j in pares.items() if y < m)
    Z, h, grupo = elegir(U, V, m-W, p, aa)
    assert Z
    A = azar.randint(1, 2)
    B = azar.randint(A, 3)
    if cero:
        A, B = 1, 2
        for j in range(U+V+W):
            g[j] = 1
    for j, k in zip(Z, Z[1:]):
        if j in aa and k not in aa:
            g[k] = max(g[k], A)
            stats['apertura_AA'] += 1
    pesos = [B]*m + [A]*3 + list(g.values())
    lineas = original_lines(m+3, pesos, pares)
    activos = set(t)-set(Z)
    marcas = {j for j in activos if t[j]}
    especiales = aa & activos
    libres = m*(m-1)//2-sum(p[j] for j in activos)
    P = max(p[j] for j in Z)
    if not libres and t[Z[0]] == 2 and not P and not p[h]:
        h = max(sorted(marcas), key=p.__getitem__)
    r = p[h]
    donante = None
    if g[h] < B:
        r = max(r, 2*P+t[Z[0]]-1)
        if libres < r-p[h]:
            assert r == 1 and not libres and not p[h]
            donante = next(j for j in activos if p[j] and not t[j])
            activos.remove(donante)
            r = p[donante]
            stats['donante'] += 1
        else:
            libres -= r-p[h]
            stats['prestamos'] += r-p[h]
    stats[grupo] += 1
    stats['q_grande'] += r > m//2
    stats['AA_en_Z'] += bool(aa & set(Z))
    stats['mixtas_con_AA_en_base'] += bool(marcas & especiales)

    def nulo():
        j = len(g)
        g[j] = t[j] = 0
        activos.add(j)
        return j

    while len(especiales) < 3:
        especiales.add(nulo())
    while len(marcas) < m:
        marcas.add(nulo())
    for _ in range(libres):
        p[nulo()] = 1
    indices = sorted(activos)
    cargas = [r if j == h else p[j] for j in indices]
    X = {indices.index(j) for j in marcas}
    H = indices.index(h)
    orden, filas, _ = construir(cargas, X, H)
    verificar(cargas, X, H, orden, filas)
    columnas = [indices[i] for i in orden]
    if donante is not None:
        columnas.insert(1, donante)
    receptores = dict(zip((j for j in columnas if j in especiales), [0, 1, 0]))
    losas = []
    for i in range(3):
        fila = []
        for j in columnas:
            c = g[j] + A*(receptores.get(j) == i)
            if j not in marcas:
                fila.append(c)
            elif i+t[j] >= 3:
                assert c == g[j]
                fila.append(c+B)
            else:
                fila.extend((B, c))
        losas.append((fila, A))
    for i, entradas in enumerate(filas[1:]+[[0]*len(orden)]):
        fila = [g[indices[k]]+B*e for k, e in zip(orden, entradas)]
        if donante is not None:
            c = g[donante]
            fila[:1] = [c+B, g[h]] if i < r else sorted([c, g[h]], reverse=True)
        elif i < r-p[h]:
            fila[:1] = [B, g[h]]
        losas.append((fila, B))
    ideal = set()
    for fila, alto in reversed(losas):
        ideal = apilar(ideal, fila, alto)
    # El prefijo de la losa es el ancho que se descarta al proyectar.
    ideal = {(z, y, x) for x, y, z in ideal}
    masa = sum(g[j] for j in activos) + (g[donante] if donante is not None else 0)
    for j in reversed(Z):
        inicio = [A, A, A+B] if t[j] == 1 else [A, A+B, A+B]
        if j in aa:
            inicio[:2] = [2*A]
        rayos = inicio + [2*B]*p[j] + [B]*(m-t[j]-2*p[j])
        ideal = apilar(ideal, rayos+[masa], g[j])
        masa += g[j]
        stats['paredes'] += 1
    verdad, metodo = hilbert(m+3, pesos, lineas)
    assert check_ideal(ideal, sum(pesos)-3) == verdad
    stats[metodo] += 1
    stats['ideales'] += 1
    stats['monomios'] += len(ideal)


def main():
    signal.alarm(95)
    azar = Random(20261207)
    stats = Counter()
    for m in range(3, 9):
        for W in range(m):
            d = m-W
            for V in range(3*d//2+1):
                for U in range(max(0, d-V+1), 3*d-2*V+1):
                    ensayo(azar, m, U, V, W, False, stats)
                    if V > d and not U:
                        ensayo(azar, m, U, V, W, True, stats)
    print(dict(stats))


if __name__ == '__main__':
    main()
