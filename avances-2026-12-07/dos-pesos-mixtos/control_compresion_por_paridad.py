"""Control de COMPRESION_POR_PARIDAD. Python 3.10+, sin -O."""

from collections import Counter, defaultdict
from itertools import combinations
from random import Random


def datos(a, azar):
    """Cada punto no central tiene su propio rayo. Reservar una transversal de masa 4a."""
    pesos = [a]*31 + [a+1, 1, a-1]
    n = len(pesos)
    lineas = [(0, 1, 2, 3)]
    libres = set(combinations(range(n), 2))-set(combinations(range(4), 2))
    omitidos = {}
    for j in range(220):
        x = len(pesos)
        pesos.append(a + j % 2 if j else 1)
        sueltos = set(range(n))
        seleccion = []
        if j >= 120:
            candidatos = sorted(libres)
            azar.shuffle(candidatos)
            cuota = azar.randrange(9)
            for u, v in candidatos:
                if len(seleccion) == cuota:
                    break
                if u in sueltos and v in sueltos and pesos[u]+pesos[v] <= 2*a:
                    sueltos.difference_update((u, v))
                    seleccion.append((u, v))
                    libres.remove((u, v))
                    lineas.append((x, u, v))
        for u in sorted(sueltos):
            lineas.append((x, u))
        if j >= 120:
            lista = [pesos[u] for u in sueltos]
            lista.extend(pesos[u]+pesos[v] for u, v in seleccion)
            omitidos[x] = lista
    lineas.extend(sorted(libres))
    pares = Counter(p for l in lineas for p in combinations(sorted(l), 2))
    assert all(v == 1 for v in pares.values())
    assert len(pares) == n*220+n*(n-1)//2
    return n, pesos, lineas, omitidos


def objetivo(pesos, lineas, suprimidos):
    """Usar el numerador simétrico del polinomio T."""
    h = Counter()
    for l in lineas:
        v = [pesos[x] for x in l if x not in suprimidos]
        if len(v) < 2:
            continue
        for j in range(sum(v)-1):
            h[j] += (len(v)-1)*(j+1)-sum(max(0, j+1-u) for u in v)
    return h


def comprimir(listas, a):
    actual = []
    for l in listas:
        v = Counter(l)
        actual.append(tuple(v[b] for b in range(1, 2*a+1)))
    inicial = tuple(map(sum, zip(*actual)))
    pasos = 0
    while True:
        vistos = {}
        for i, v in enumerate(actual):
            firma = tuple(x % 2 for x in v)
            if firma not in vistos:
                vistos[firma] = i
            elif actual[vistos[firma]] != v:
                j = vistos[firma]
                media = tuple((x+y)//2 for x, y in zip(actual[j], v))
                actual[i] = actual[j] = media
                pasos += 1
                break
        else:
            break
    assert inicial == tuple(map(sum, zip(*actual)))
    assert len(set(actual)) == len(vistos)
    return Counter(actual), pasos


def construir(a, k, pesos, omitidos):
    grupos = defaultdict(list)
    for x, v in omitidos.items():
        grupos[pesos[x]].append(v)
    marcas = set()
    y = bandas = promedios = 0
    for altura, listas in grupos.items():
        comprimidas, pasos = comprimir(listas, a)
        promedios += pasos
        bandas += len(comprimidas)
        for v, c in comprimidas.items():
            l = [i+1 for i, veces in enumerate(v) for _ in range(veces)]
            assert sum(l) == k and sum(v[:a-1]) <= 2
            assert l[-1] >= a
            for _ in range(c):
                x = 0
                y += altura
                for b in reversed(l):
                    x += b
                    marcas.add((x-1, y-1))
    assert y == sum(pesos[x] for x in omitidos)
    c, r = divmod(k, a)
    x = 0
    tope = y+a*(2*a-1)
    for ancho in [a+1]*r+[a]*(c-r):
        if ancho == a:
            for j in range(y, tope, a):
                marcas.add((x+a-1, j+a-1))
        else:
            for j in range(y, tope, 2*a-1):
                marcas.update(((x+a-1, j+a-1), (x+a, j+2*a-2)))
        x += ancho
    assert x == k and all(a-1 <= x < k and a-1 <= y < tope for x, y in marcas)
    return marcas, tope, bandas, promedios


def medir(marcas, k, alto, encima):
    """Saturar la primera fila permitida del tablero superior si encima es positivo."""
    if encima:
        distancias = [encima-1]*k
    else:
        distancias = [10**6]*k
    tablero = []
    for y in reversed(range(alto)):
        fila = [10**6]*(k+1)
        for x in reversed(range(k)):
            fila[x] = 0 if (x, y) in marcas else 1+min(distancias[x], fila[x+1])
        distancias = fila[:k]
        tablero.extend(distancias)
    return tablero


def main():
    if not __debug__:
        raise RuntimeError("Activar las aserciones.")
    azar = Random(713)
    for a in range(2, 11):
        n, pesos, lineas, omitidos = datos(a, azar)
        k = sum(pesos[:n])
        q = objetivo(pesos, lineas, set())
        v = objetivo(pesos, lineas, omitidos)
        m, alto, bandas, pasos = construir(a, k, pesos, omitidos)
        edades = medir(m, k, alto, 0)
        assert edades == medir(m, k, alto, a)
        h = Counter(edades)
        assert max(h) < 3*a
        z = q.copy()
        z.subtract(h)
        assert min(z.values()) >= 0
        assert all(z[j] == v[j] for j in range(3*a, 4*a))
        assert all((j+1)*(z[0]-v[0]) == z[j]-v[j] for j in range(a))
        assert sum(z.values()) == sum(v.values())-k*a*(2*a-1)
        print("a", a, "K", k, "promedios", pasos, "bandas", bandas,
              "celdas", len(edades), "error", max(abs(z[i]-v[i]) for i in z))
    print("Sin discrepancias.")


if __name__ == "__main__":
    main()
