"""Control de los abanicos y las piezas. Python 3.10 o posterior."""
from collections import Counter
from functools import lru_cache
from itertools import combinations, product
from math import comb


def abanico(n, sitios):
    frontera = [(0, 1), (1, 0)]
    yield (0, 0), (1, 0), (0, 1)
    for s in range(2, n+1):
        yield (0, s), frontera[0], frontera[1]
        frontera[0] = (0, s)
        for y in range(1, s):
            z = s-y
            p = y, z
            if s < n and p not in sitios:
                continue
            i = max(k for k, (_, b) in enumerate(frontera) if b > z)
            j = min(k for k, (a, _) in enumerate(frontera)
                    if a > y or k == len(frontera)-1)
            assert i < j
            assert all(a <= y and b <= z for a, b in frontera[i+1:j])
            for k in range(i, j):
                yield p, frontera[k], frontera[k+1]
            frontera[i+1:j] = [p]
        yield (s, 0), frontera[-2], frontera[-1]
        frontera[-1] = (s, 0)
    assert frontera == [(a, n-a) for a in range(n+1)]


@lru_cache(None)
def etiqueta(n, cara):
    return (n-max(a+b for a, b in cara), min(a for a, _ in cara),
            min(b for _, b in cara))


def numerador_abanico(n, sitios):
    res = Counter({(0, 0, 0): 1})
    aristas = Counter()
    area = cantidad = 0
    for t in abanico(n, sitios):
        (a, b), (c, d), (x, y) = t
        doble = (c-a)*(y-b)-(x-a)*(d-b)
        assert doble > 0, t
        area += doble
        cantidad += 1
        res[etiqueta(n, t)] -= 1
        for e in combinations(t, 2):
            aristas[tuple(sorted(e))] += 1
    assert area == n*n
    assert cantidad == 2*len(sitios)+3*n-2
    for e, veces in aristas.items():
        b = etiqueta(n, e)
        borde = all(a == 0 for a, _ in e) or all(z == 0 for _, z in e)
        borde = borde or all(a+z == n for a, z in e)
        assert veces == (1 if borde else 2)
        if veces == 2:
            res[b] += 1
    for a, b in sitios:
        res[n-a-b, a, b] -= 1
    return res, cantidad


def numerador_monomios(n, sitios):
    ideal = set()
    for a, b in sitios:
        ideal.update(product(range(n-a-b), range(a), range(b)))
    res = Counter()
    serie = [0]*(n-2)
    for i, j, k in ideal:
        serie[i+j+k] += 1
        for a, b, c in product(range(2), repeat=3):
            res[i+a, j+b, k+c] += (-1)**(a+b+c)
    return res, tuple(serie)


def piezas(n, sitios, serie):
    duenos = {}
    piezas = {}
    marcas = sorted(sitios | {(i, n-i) for i in range(1, n)},
                    key=lambda p: (sum(p), p[0]))
    perfil = [0]*(n-1)
    for a, b in marcas:
        pieza = set()
        for i in range(a):
            for j in range(b):
                if (i, j) not in duenos:
                    duenos[i, j] = a+b-2
                    pieza.add((a-1-i, b-1-j))
                    perfil[a+b-2-i-j] += 1
        assert (0, 0) in pieza
        for x, y in pieza:
            assert x == 0 or (x-1, y) in pieza
            assert y == 0 or (x, y-1) in pieza
        piezas[a, b] = pieza
    assert len(duenos) == comb(n, 2)
    for (i, j), suma in duenos.items():
        assert duenos.get((i+1, j), suma) >= suma
        assert duenos.get((i, j+1), suma) >= suma
    esperado = list(range(n-1, 0, -1))
    for k, x in enumerate(reversed(serie)):
        esperado[k] += x
        esperado[k+1] -= x
    assert esperado == perfil
    return tuple(perfil)


def familias(n):
    interiores = [(a, b) for a in range(1, n) for b in range(1, n-a)]
    total = triangulos = 0
    realizaciones = {}
    for k in range(1+len(interiores)):
        for seleccion in combinations(interiores, k):
            sitios = set(seleccion)
            p, num = numerador_abanico(n, sitios)
            q, h = numerador_monomios(n, sitios)
            assert p == q
            a = piezas(n, sitios, h)
            assert realizaciones.setdefault(a, h) == h
            total += 1
            triangulos += num
    print('n, sitios, triángulos, perfiles', n, total, triangulos, len(realizaciones))
    return realizaciones


def lineales(s):
    """Enumere familias de rectas de tres o más puntos sin pares repetidos."""
    pares = {frozenset(p) for p in combinations(range(s), 2)}
    opciones = [frozenset(p) for k in range(3, s) for p in combinations(range(s), k)]
    cubiertas = {l: {frozenset(p) for p in combinations(l, 2)} for l in opciones}

    def agregar(inicio, largas, libres):
        yield largas+tuple(libres)
        for j in range(inicio, len(opciones)):
            l = opciones[j]
            if cubiertas[l] <= libres:
                yield from agregar(j+1, largas+(l,), libres-cubiertas[l])
    yield from agregar(0, (), pares)


def pesos(n, s):
    if s == 1:
        yield (n,)
        return
    for a in range(1, n-s+2):
        for cola in pesos(n-a, s-1):
            yield (a,)+cola


def matroide(n, lineas, w):
    """Sume por subconjuntos generadores con elementos etiquetados."""
    clases = tuple(i for i, a in enumerate(w) for _ in range(a))
    h = [0]*(n-2)
    for k in range(3, n+1):
        for elegidos in combinations(clases, k):
            soporte = set(elegidos)
            if len(soporte) < 3 or any(soporte <= l for l in lineas):
                continue
            for j in range(k-2):
                h[n-k+j] += (-1)**j * comb(k-3, j)
    return tuple(h)


def bosque(n, lineas, w):
    perfil = [0]*(n-1)
    listas = [[w[i] for i in l] for l in lineas]+[[1]*a for a in w]
    for partes in listas:
        acumulado = partes[0]
        for v in partes[1:]:
            for x in range(acumulado):
                for y in range(v):
                    perfil[x+y] += 1
            acumulado += v
    return tuple(perfil)


def control_ponderado(n, realizaciones):
    casos = 0
    perfiles = set()
    for s in range(3, n+1):
        for lineas in lineales(s):
            for w in pesos(n, s):
                h = matroide(n, lineas, w)
                a = bosque(n, lineas, w)
                assert realizaciones.get(a) == h
                perfiles.add(a)
                casos += 1
    print('n, geometrías ponderadas, perfiles', n, casos, len(perfiles))


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Active las aserciones.')
    for n in range(3, 8):
        control_ponderado(n, familias(n))
