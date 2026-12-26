"""Verifique las secciones mediante cajas y sus intersecciones."""
from collections import Counter
from itertools import combinations, product
from random import Random


def limpiar(c):
    return {k: v for k, v in c.items() if v}


def numerador(cajas):
    # Reúna intersecciones iguales antes de expandir los tres factores.
    inter = Counter()
    for c in cajas:
        paso = Counter({c: 1})
        for p, peso in inter.items():
            paso[tuple(map(min, p, c))] -= peso
        inter.update(paso)
        inter = Counter(limpiar(inter))
    perfil = Counter()
    for p, peso in inter.items():
        for bits in product(range(2), repeat=3):
            grado = sum(x*b for x, b in zip(p, bits))
            perfil[grado] += peso*(-1)**sum(bits)
    return limpiar(perfil)


def extraer(cajas, n):
    # Cada cara se obtiene de las cajas que alcanzan esa coordenada.
    alturas = sorted({c[0] for c in cajas}, reverse=True)
    B = n-alturas[0]
    espesor = [z-y for z, y in zip(alturas, alturas[1:]+[0])]
    filas = []
    contados = Counter({0: 1, n-B: -1})
    vivas = {}
    anteriores = set()
    duraciones = []
    heredadas = 0
    for h, b in zip(alturas, espesor):
        M = n-h
        puntos = {(x, y) for alto, x, y in cajas if alto>=h}
        puntas = {p for p in puntos if not any(q!=p and q[0]>=p[0] and q[1]>=p[1] for q in puntos)}
        edades = {p: M-sum(p) for p in puntas}
        assert min(edades.values()) == 0
        assert {p for p in puntas if edades[p]} == anteriores & puntas
        for p in anteriores - puntas:
            duraciones.append(vivas.pop(p))
        for p in puntas:
            assert vivas.get(p, 0) == edades[p]
            vivas[p] = edades[p]+b
        orden = [(0, M)]+sorted(puntas)+[(M, 0)]
        huecos = [M-p[0]-q[1] for p, q in zip(orden, orden[1:])]
        assert all(u>0 for u in huecos)
        assert sum(huecos) == M+sum(edades.values())
        for u in huecos:
            contados[n-u-b] -= 1
            contados[n-u] += 1
        positivos = [v for v in edades.values() if v>0]
        heredadas += len(positivos)
        filas.append((b, Counter(huecos), Counter(positivos)))
        anteriores = puntas
    duraciones.extend(vivas.values())
    for d in duraciones:
        contados[n-d] += 1
        contados[n] -= 1
    assert limpiar(contados) == numerador(cajas)
    return filas, heredadas


def simples():
    casos = impuros = 0
    for d in range(4):
        posibles = [(1+x,1+y,d+1-x-y) for x in range(d+1) for y in range(d+1-x)]
        for mascara in range(1, 1<<len(posibles)):
            cajas = [c for i, c in enumerate(posibles) if mascara & (1<<i)]
            _, edades = extraer(cajas, d+3)
            casos += 1
            impuros += int(edades>0)
    print('Ideales abstractos', casos, 'con esquinas heredadas', impuros)


def plano(w):
    n = sum(w)
    rectas = [set(map(int, v)) for v in '012 036 048 057 138 147 156 237 246 258 345 678'.split()]
    assert all(sum(set(p)<=L for L in rectas)==1 for p in combinations(range(9), 2))
    def masa(I):
        return sum(w[int(i)] for i in I)

    real = Counter({0: 1, n: -16})
    for L in rectas:
        real[n-masa(L)] -= 1
    for a in w:
        real[n-a] += 3
    # Los cortes dados son únicamente los de las esquinas nuevas.
    lista = ((7, '5'), (8, '5 35'), (6, '5 35'), (2, '37 3578'),
             (1, '7 378 35678'), (0, '8 578 35678'), (4, '178 13578 1235678'))
    usados = {3, 5}
    cajas = []
    rayos = []
    for punto, cortes in lista:
        M = masa(usados)
        rayos.append(Counter(masa(L & usados) for L in rectas if punto in L and L & usados))
        for palabra in cortes.split():
            x = masa(palabra)
            cajas.append((n-M, x, M-x))
        usados.add(punto)
    assert len(cajas)==16 and all(sum(p)==n and min(p)>0 for p in cajas)
    assert numerador(cajas)==limpiar(real)
    filas, heredadas = extraer(cajas, n)
    assert heredadas==1 and len(filas)==len(lista)
    for (b, huecos, edades), (punto, _), grupos in zip(filas, lista, rayos):
        assert b==w[punto] and huecos==edades+grupos
    assert filas[-1][2] == Counter({w[0]: 1})


def principal():
    simples()
    rng = Random(307)
    total = 0
    for d in (100, 101, 200, 1000):
        T = d*d
        for f in (1, d, T*T):
            ref = (2*T+14*d+1, 2*T+14*d, 2*T+10*d, 2*d+2, f,
                   2*d, 2*T+6*d, 2*T, 2*T+2*d)
            plano(ref)
            plano(tuple(sum(ref)*512*w+512-2**p for p, w in enumerate(ref)))
            total += 2
            for _ in range(10):
                valores = [1024*w+rng.randint(-127,127) for w in ref]
                valores[4] = f
                plano(valores)
                total += 1
    print('Pesos del plano', total, 'cajas por caso', 16, 'heredadas por caso', 1)


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Active las aserciones.')
    principal()
