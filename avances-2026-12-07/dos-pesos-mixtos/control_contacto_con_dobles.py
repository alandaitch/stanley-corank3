"""Ensayos auxiliares para CONTACTO_CON_DOBLES.md. Ejecutar sin -O."""

from collections import Counter
from itertools import combinations, combinations_with_replacement, product


def edades(alturas, marcas):
    """Calcular distancias por sucesores. Recorrer las coordenadas en orden inverso."""
    inf = 1 + sum(alturas)
    d = {}
    for x in reversed(range(len(alturas))):
        for y in reversed(range(alturas[x])):
            d[x, y] = 0 if (x, y) in marcas else 1 + min(
                d.get((x + 1, y), inf), d.get((x, y + 1), inf))
            assert d[x, y] < inf
    assert marcas <= d.keys()
    return d


def objetivo(pesos):
    """Usar el numerador de CT, (1)."""
    w = sum(pesos)
    j = len(pesos)
    return Counter({
        k: (j - 1) * (k + 1) - sum(max(0, k - a + 1) for a in pesos)
        for k in range(w - 1)
    })


def familias(candidatas, pares):
    """Enumerar familias de ternas que no repiten pares."""
    yield [], pares
    for i, triple in enumerate(candidatas):
        usados = set(combinations(triple, 2))
        if usados <= pares:
            for elegidas, resto in familias(candidatas[i + 1:], pares - usados):
                yield [triple] + elegidas, resto


def fusion(a, rayos):
    puntos = [(r, i) for r, lista in enumerate(rayos) for i in range(len(lista))]
    peso = {(r, i): rayos[r][i] for r, i in puntos}
    pares = {(u, v) for u, v in combinations(puntos, 2) if u[0] != v[0]}
    ternas = [(x, y, z) for x, y, z in combinations(puntos, 3)
              if x[0] == 0 < y[0] < z[0] and peso[y] == peso[z] == a]
    n = len(rayos)
    orden = list(range(n))
    if n >= 3:
        u = max(range(1, n), key=lambda r: max(rayos[r]))
        orden.remove(u)
        orden.insert(2, u)
    s = orden[1]
    prefijo = [w for r in orden[2:] for w in rayos[r] if w != a]
    sufijo = [w for w in rayos[s] if w != a]
    m = sum(rayos[r].count(a) for r in orden[1:])
    casos = 0
    for grandes, chicos in familias(ternas, pares):
        esperado = Counter()
        for linea in grandes + sorted(chicos):
            esperado.update(objetivo([peso[x] for x in linea]))
        f = Counter(x for x, _, _ in grandes)
        alturas = []
        marcas = set()
        for j, r in enumerate(orden[:-1]):
            h = sum(sum(rayos[l]) for l in orden[j + 1:])
            columnas = [x for x in puntos if x[0] == r]
            if j == 0:
                columnas.sort(key=lambda x: f[x])
            if j == 2:
                columnas.sort(key=lambda x: -peso[x])
            for x in columnas:
                if j == 0:
                    partes = prefijo + [2*a] * f[x] + [a] * (m - 2*f[x]) + sufijo
                elif j == 1:
                    partes = prefijo + [a] * (m - rayos[s].count(a))
                else:
                    partes = [w for l in reversed(orden[j + 1:]) for w in rayos[l]]
                assert sum(partes) == h
                alturas.extend([h] * peso[x])
                y = 0
                for v in partes:
                    y += v
                    marcas.add((len(alturas) - 1, y - 1))
        assert Counter(edades(alturas, marcas).values()) == esperado
        casos += 1
    return casos


def composiciones(n):
    if not n:
        yield ()
    for c in (1, 2):
        if c <= n:
            for resto in composiciones(n - c):
                yield (c,) + resto


def tableros():
    """Generar todos los tableros marcados finitos dentro de tres por tres."""
    for h in combinations_with_replacement(range(4), 3):
        alturas = [u for u in reversed(h) if u]
        celdas = {(x, y) for x, a in enumerate(alturas) for y in range(a)}
        obligatorias = {(x, y) for x, y in celdas
                        if (x + 1, y) not in celdas and (x, y + 1) not in celdas}
        opcionales = sorted(celdas - obligatorias)
        for k in range(len(opcionales) + 1):
            for mas in combinations(opcionales, k):
                yield alturas, obligatorias.union(mas)


def dilatacion():
    cuenta = pares = 0
    for alturas, marcas in tableros():
        d = edades(alturas, marcas)
        m = alturas[0] if alturas else 1
        cuenta += 1
        for b in range(1, 7):
            base = [h*b for h in alturas for _ in range(b)]
            for listas in product(composiciones(m), repeat=2):
                ancho = 0
                repuestas = set()
                esperadas = {}
                for u, lista in zip((b + 2, b + 1), listas):
                    piso = 0
                    for c in lista:
                        cima = piso + b*c - 1
                        borde = ancho + u - 1
                        repuestas.add((borde, cima))
                        for x in range(ancho, ancho + u):
                            for y in range(piso, cima + 1):
                                esperadas[x, y] = borde - x + cima - y
                        piso = cima + 1
                    ancho += u
                nuevas = repuestas | {(ancho + b*x + b - 1, b*y + b - 1)
                                      for x, y in marcas}
                reales = edades([m*b] * ancho + base, nuevas)
                for (x, y), e in reales.items():
                    if x < ancho:
                        assert e == esperadas[x, y]
                    else:
                        l, i = divmod(x - ancho, b)
                        r, j = divmod(y, b)
                        assert e == b*d[l, r] + 2*b - 2 - i - j
                pares += 1
    return cuenta, pares


def main():
    if not __debug__:
        raise RuntimeError("Activar las aserciones.")
    muestras = [
        (3, ((2, 2), (3, 3), (3, 4), (3, 5))),
        (3, ((2, 3), (3, 3), (3, 4), (3,))),
        (3, ((4, 2, 2), (3,), (3,), (3,))),
        (2, ((1, 2), (2, 2))),
        (1, ((1, 3), (1, 2), (1, 1), (1,), (1,))),
        (6, ((1, 4, 5), (8, 6), (6,), (6, 6), (7, 9))),
    ]
    for a, rayos in muestras:
        print("Fusión", a, rayos, "familias", fusion(a, rayos))
    cuenta, pares = dilatacion()
    print("Dilatación. Tableros marcados", cuenta, "ensayos", pares)
    print("Sin discrepancias.")


if __name__ == "__main__":
    main()
