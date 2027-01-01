"""Comprobación de las uniones y ventanas en ejemplos, con enteros positivos."""
from collections import Counter
from functools import cache
from itertools import combinations, groupby, permutations


def puntual(huecos):
    p = 0
    ans = [(0, 0)]
    for g in huecos:
        p += g
        ans.append((p, p))
    return tuple(ans)


def ventanas(previa, nueva, b, delta):
    return all(any(x <= u + delta and v + delta <= q + b for u, v in nueva)
               for x, q in previa)


def unir(filas):
    ans = [(0, 0)]
    for fila in filas:
        assert fila[0] == (0, 0)
        t, v = ans[-1]
        assert t == v
        ans.extend((t + x, t + q) for x, q in fila[1:])
    return tuple(ans)


def candidatos(masas, b):
    for perm in permutations(masas):
        yield puntual(perm)
    if not b:
        return
    for perm in permutations(masas + (b,)):
        cortes = puntual(perm)
        for j in range(1, len(cortes) - 1):
            if min(perm[j - 1], perm[j]) <= b:
                continue
            z = cortes[j][0]
            yield cortes[:j] + ((z - b, z),) + tuple(
                (p - b, p - b) for p, _ in cortes[j + 1:])


@cache
def resolver(datos):
    """Probar primero filas puras. Como máximo una herencia en una racha larga."""
    for heredar in range(1 + (len(datos) >= 3)):
        tabla = {(): ()}
        for fila, (masas, parejas, b, delta) in enumerate(datos):
            permite = heredar and fila and datos[fila - 1][1]
            nuevas = {}
            for lista in candidatos(masas, b if permite else 0):
                impuras = [(x, x) for x, q in lista if q > x]
                for vieja, camino in tabla.items():
                    if impuras and (delta or impuras[0] not in vieja or
                                    any(x < q for f in camino for x, q in f)):
                        continue
                    if ventanas(vieja, lista, b, delta):
                        if lista not in nuevas or not any(
                                x < q for f in camino for x, q in f):
                            nuevas[lista] = camino + (lista,)
            tabla = nuevas
        if tabla:
            return next(iter(tabla.values()))
    raise AssertionError(datos)


def probar(a, rectas, partes):
    n = len(a)
    assert n <= 12 and tuple(sorted(a)) == a and min(a) > 0
    assert sorted(j for u, _ in partes for j in u) == list(range(n))
    for l, l2 in combinations(rectas, 2):
        assert len(l & l2) <= 1
    rayos = {}
    for i in range(1, n):
        faltan = set(range(i))
        rayos[i] = []
        for l in rectas:
            if i in l and (g := l & set(range(i))):
                assert g <= faltan
                faltan -= g
                rayos[i].append(g)
        rayos[i].extend({j} for j in sorted(faltan))
        assert all(any(g <= u for u, _ in partes) for g in rayos[i])

    def peso(g):
        return sum(a[j] for j in g)

    def pura(grupos):
        return puntual(map(peso, grupos))

    pilas = []
    previos = set()
    for u, rachas in partes:
        locales = {i: [g for g in rayos[i] if g <= u] for i in rayos}
        # Preparar de antemano los exteriores y las filas no marcadas.
        pila = {i: pura(grupos) for i, grupos in locales.items()}
        marcadas = set()
        for r, s, c in rachas:
            assert c <= u & set(range(s))
            assert not (marcadas & set(range(r - 1, s + 2)))
            assert s - r < 2 or (set(range(r, s)) <= c and len(c) <= 8)
            datos = []
            exteriores = {}
            for i in range(r, s + 1):
                marcadas.add(i)
                interiores = [g for g in locales[i] if g <= c]
                exterior = [g for g in locales[i] if not g <= c]
                assert all(len(g) <= 2 for g in interiores)
                assert all(not g & c and peso(g) <= a[i - 1] + 1 for g in exterior)
                exteriores[i] = pura(exterior)
                datos.append((tuple(map(peso, interiores)),
                              any(len(g) == 2 for g in interiores),
                              a[i - 1], a[i - 1] if i - 1 in previos else 0))
            solucion = resolver(tuple(datos))
            for i, f in enumerate(solucion, r):
                pila[i] = unir((f, exteriores[i]))
            if r == 1:
                continue
            assert all(not g & c or len(g) == 1 for g in locales[r - 1])
            grupos = [g for g in locales[r] if g <= c]
            letras = []
            for (x, q), (z, t) in zip(solucion[0], solucion[0][1:]):
                assert x == q and z == t
                g = next(g for g in grupos if peso(g) == z - x)
                grupos.remove(g)
                letras.extend(sorted(g, reverse=True))
            assert not grupos
            pila[r - 1] = unir((puntual(a[j] for j in letras if j != r - 1),
                                 pura(g for g in locales[r - 1] if not g & c)))
        for i, grupos in locales.items():
            if i not in marcadas:
                assert all(peso(g) <= a[i - 1] + 1 for g in grupos)
        pilas.append(pila)
        previos.update(u)

    previa = ()
    edades = 0
    for i in range(1, n):
        nueva = unir(p[i] for p in pilas)
        assert nueva[0] == (0, 0) and nueva[-1] == (sum(a[:i]),) * 2
        assert all(x <= q for x, q in nueva)
        assert all(x < z and q < t for (x, q), (z, t) in zip(nueva, nueva[1:]))
        huecos = Counter(t - x for (x, _), (_, t) in zip(nueva, nueva[1:]))
        objetivo = Counter(map(peso, rayos[i]))
        for x, q in nueva[1:-1]:
            if q > x:
                assert (x, q - a[i - 1]) in previa[1:-1]
                objetivo[q - x] += 1
                edades += 1
        assert huecos == objetivo
        assert ventanas(previa[1:-1], nueva[1:-1], a[i - 1], 0)
        previa = nueva
    return edades


def fanos():
    ternas = ('014', '023', '056', '125', '136', '246', '345')
    for a in (tuple(range(4, 16)), tuple(range(13, 25)), (2,) * 12):
        hist = Counter()
        for a0 in combinations(range(12), 7):
            u = set(a0)
            v = set(range(12)) - u
            rectas = []
            partes = []
            for parte in (u, v):
                labels = sorted(parte)
                rectas.extend({labels[j] for j in map(int, t)}
                              for t in ternas if int(t[-1]) < len(labels))
                rachas = []
                for es, indices in groupby(range(1, 12), key=parte.__contains__):
                    lista = list(indices)
                    if es:
                        s = lista[-1]
                        rachas.append((lista[0], s, parte & set(range(s))))
                partes.append((parte, rachas))
            for orden in (partes, partes[::-1]):
                hist[probar(a, rectas, orden)] += 1
        print("Fano y restricción, pesos", a[0], a[-1], "por herencias", sorted(hist.items()))
        assert sum(hist.values()) == 1584
        if a[0] == 4:
            assert hist[1]


def simultaneas():
    # Dos ciclos de cuatro letras y los dos últimos centros fuera de ambos.
    rectas = [{i + j, i + k, z} for i in (0, 4) for j, k, z in (
        (0, 1, 10), (2, 3, 10), (0, 2, 11), (1, 3, 11))]
    u, v, w = (set(range(i, i + 4)) for i in (0, 4, 8))
    partes = [(u, [(10, 11, u)]), (v, [(10, 11, v)]), (w, [])]
    for orden in permutations(partes):
        assert probar(tuple(range(13, 25)), rectas, orden) == 0
    # Una recta de cuatro puntos y un exterior ligero en una de las partes.
    a = (1,) * 3 + (2,) * 7 + (3, 4)
    c, d = {3, 4, 5, 6}, {7, 8, 9, 10}
    rectas = [{0, 1, 2, 10}, {3, 6, 10}, {4, 5, 10}, {3, 4, 11},
              {5, 6, 11}, {7, 8, 10}, {9, 10, 11}]
    partes = [(c | {0, 1, 2}, [(10, 11, c)]), (d | {11}, [(10, 11, d)])]
    for orden in permutations(partes):
        assert probar(a, rectas, orden) == 0
    print("Dos rachas simultáneas, 6 órdenes con ciclos y 2 con recta de cuatro")


if __name__ == "__main__":
    assert __debug__
    fanos()
    simultaneas()
