"""Controles exactos de representabilidad, descenso y ciclo. Python 3.12."""
from collections import Counter
from itertools import combinations, permutations, product


def limpio(c):
    return {k: v for k, v in c.items() if v}


def perfil_directo(n, sitios):
    ideal = set()
    for x, y, z in sitios:
        ideal.update(product(range(x), range(y), range(z)))
    h = Counter(map(sum, ideal))
    return limpio({n-i: -h[i]+3*h[i-1]-3*h[i-2]+h[i-3] for i in range(1, n)})


def perfil_cajas(n, sitios):
    # Inclusión-exclusión sobre cajas enteras, sin usar el balance de piezas.
    f = Counter()
    for k in range(1, len(sitios)+1):
        for familia in combinations(sitios, k):
            lados = tuple(map(min, zip(*familia)))
            for j in range(4):
                for I in combinations(lados, j):
                    f[sum(I)] += (-1)**(k+j+1)
    assert f.pop(0) == 1 and f.pop(n) == -len(sitios)
    return limpio({n-i: -v for i, v in f.items()})


def objetivo(pesos, rectas):
    grados = Counter(i for L in rectas for i in L)
    resultado = Counter(sum(pesos[i] for i in L) for L in rectas)
    for i, a in enumerate(pesos):
        resultado[a] -= grados[i]-1
    return limpio(resultado)


def balance(n, piezas):
    masa = Counter()
    maximos = []
    for a, b, c, d in piezas:
        masa[b-a+d-c] += 1
        masa[b-a] -= 1
        masa[d-c] -= 1
        if not any(y >= b and z >= d and y+z > b+d for _, y, _, z in piezas):
            maximos.append((b, d))
    anterior = 0
    for y, z in sorted(maximos):
        masa[n-anterior-z] += 1
        masa[n-y-z] -= 1
        anterior = y
    masa[n-anterior] += 1
    return limpio(masa)


def semigrupo(n, perfil):
    numeros = {0}
    for m in sorted(perfil):
        if perfil[m] < 0:
            for i in range(m, n+1):
                if i-m in numeros:
                    numeros.add(i)
    return numeros


def cubiertas(n, sitios):
    # Un rectángulo es admisible cuando su etiqueta es mínima en todas sus celdas.
    def celda(i, j):
        return 1 << (i*n+j)

    def mascara(a, y, b, z):
        return sum(celda(i, j) for i in range(a, y) for j in range(b, z))

    etiquetas = {}
    for _, y, z in sorted(sitios):
        for i in range(y):
            for j in range(z):
                etiquetas[i, j] = y+z
    total = sum(celda(*c) for c in etiquetas)
    opciones = []
    for _, y, z in sitios:
        candidatas = [(mascara(a, y, b, z), (a, y, b, z))
                      for a in range(y) for b in range(z) if etiquetas[a, b] == y+z]
        opciones.append(candidatas)
    opciones.sort(key=len)
    union = [0]*(len(opciones)+1)
    for k in reversed(range(len(opciones))):
        union[k] = union[k+1]
        for m, _ in opciones[k]:
            union[k] |= m

    def buscar(k, faltan, parte):
        if faltan & ~union[k]:
            return
        if k == len(opciones):
            yield parte
            return
        for m, p in opciones[k]:
            if faltan & m == m:
                yield from buscar(k+1, faltan ^ m, parte+(p,))

    yield from buscar(0, total, ())


def pequenos(n):
    universales = [(n-y-z, y, z) for y in range(1, n) for z in range(1, n-y)]
    posibles = multiplicidad = 0
    for k in range(1, len(universales)+1):
        for sitios in combinations(universales, k):
            num = 0
            for piezas in cubiertas(n, sitios):
                if not num:
                    perfil = perfil_directo(n, sitios)
                    s = semigrupo(n, perfil)
                    assert all(v in s for sitio in sitios for v in sitio)
                assert all(b-a in s and d-c in s for a, b, c, d in piezas)
                assert balance(n, piezas) == perfil
                num += 1
            posibles += bool(num)
            multiplicidad += num
    print('masa', n, 'familias', 2**len(universales)-1,
          'rectangulables', posibles, 'particiones interiores', multiplicidad)


def controlar(pesos, piezas, rectas):
    n = sum(pesos)
    sitios = [(n-b-d, b, d) for a, b, c, d in piezas]
    assert all(min(s) > 0 for s in sitios)
    assert len(set(sitios)) == len(sitios)
    for a, b, c, d in piezas:
        assert 0 <= a < b and 0 <= c < d
        for _, y, z in sitios:
            if y > a and z > c:
                assert y+z >= b+d
    for ((a, b, c, d), (e, f, g, h)) in combinations(piezas, 2):
        assert min(b, f) <= max(a, e) or min(d, h) <= max(c, g)
    cortes = sorted({0} | {b for _, b, _ in sitios})
    area = sum((v-u)*max(z for _, y, z in sitios if y >= v)
               for u, v in zip(cortes, cortes[1:]))
    assert area == sum((b-a)*(d-c) for a, b, c, d in piezas)
    assert perfil_cajas(n, sitios) == objetivo(pesos, rectas) == balance(n, piezas)
    return sitios


def uniformes(pesos):
    n = sum(pesos)
    s = [sum(pesos[:i]) for i in range(len(pesos)+1)]
    piezas = [(s[i-1], s[i], n-s[j+1], n-s[j]) for i, j in combinations(range(1, len(pesos)), 2)]
    controlar(pesos, piezas, tuple(combinations(range(len(pesos)), 2)))
    return piezas


def ciclo(pesos):
    A, B, C, D, X = pesos
    assert C < D and X < B < X+D
    piezas = [(A+B, A+B+C, 0, D), (A, A+B, C, C+D),
              (0, A, C, C+D+X), (0, A+B, 0, C)]
    sitios = controlar(pesos, piezas, ((0, 1, 2), (0, 3, 4), (1, 3), (1, 4), (2, 3), (2, 4)))
    ausente = X, A, C
    assert all(not all(s[j] > ausente[j] for j in range(3)) for s in sitios)
    lados = [[s for s in sitios if s[i] == ausente[i]
              and all(s[j] > ausente[j] for j in range(3) if j != i)] for i in range(3)]
    assert list(map(len, lados)) == [2, 1, 1]
    for i, j, k in ((0, 2, 1), (2, 1, 0), (1, 0, 2)):
        assert max(s[k] for s in lados[i]) > max(s[k] for s in lados[j])
    return piezas


def descenso(pesos, modelo):
    q = 2**len(pesos)
    D = 8*sum(pesos)*q
    levantados = tuple(D*p+q-2**i for i, p in enumerate(pesos))
    assert [tuple(a//D for a in P) for P in modelo(levantados)] == modelo(pesos)


if __name__ == '__main__':
    for n in range(3, 8):
        pequenos(n)
    total = 0
    for k in range(3, 7):
        for pesos in product((1, 2), repeat=k):
            descenso(pesos, uniformes)
            total += 1
    print('descensos uniformes', total)
    ref = (16, 30, 24, 31, 28)
    casos = 0
    for valores in permutations(ref):
        A, B, C, D, X = valores
        if C < D and X < B < X+D:
            descenso(valores, ciclo)
            casos += 1
    maneras = [1]+[0]*sum(ref)
    for p in ref:
        for i in range(p, len(maneras)):
            maneras[i] += maneras[i-p]
    assert maneras[-1] == 1
    print('descensos con ciclo', casos, 'representaciones de', sum(ref), maneras[-1])
