"""Revisión independiente de CPP1 con máscaras por fila."""
from collections import Counter
from itertools import accumulate
from random import Random


def cuenta(K, filas, techo):
    libres = [(1 << K)-1 for _ in filas]
    frontera = filas[:]
    historia = []
    while any(frontera):
        historia.append(sum(v.bit_count() for v in frontera))
        libres = [r ^ f for r, f in zip(libres, frontera)]
        frontera = [(q >> 1 | u) & r for q, u, r in
                    zip(frontera, frontera[1:]+[0], libres)]
    assert not any(libres)
    assert len(historia) <= techo
    return historia + [0]*(techo-len(historia))


def mezclar(copias):
    c = Counter(copias)
    n = 0
    while True:
        tipos = {}
        for u in list(c):
            if not c[u]:
                continue
            clave = tuple(x % 2 for x in u)
            if clave not in tipos:
                tipos[clave] = u
                continue
            v = tipos[clave]
            w = tuple((x+y)//2 for x, y in zip(u, v))
            assert sum(x*x+y*y-2*z*z for x, y, z in zip(u, v, w)) > 0
            c[u] -= 1
            c[v] -= 1
            c[w] += 2
            n += 1
            break
        else:
            assert +c == Counter({u: c[u] for u in tipos.values()})
            assert [sum(q) for q in zip(*copias)] == [
                sum(q) for q in zip(*c.elements())]
            return +c, n


def elegir(rng, a, K):
    # Tres anchos bajos como máximo. Se llega exactamente a K.
    z = []
    for _ in range(rng.randrange(4)):
        z.append(rng.randrange(1, a))
    falta = K-sum(z)
    while falta > 2*a:
        z.append(rng.randrange(a, min(a+2, falta-a)+1))
        falta -= z[-1]
    z.append(falta)
    return tuple(z.count(j) for j in range(1, 2*a+1))


def caso(rng, a, K):
    techo = 3*a+1
    ideal = [0]*techo
    filas = []
    pasos = bandas = 0
    for h in (a, a+1, a+2):
        originales = [elegir(rng, a, K) for _ in range(90)]
        for v in originales:
            for w, n in enumerate(v, 1):
                for j in range(techo):
                    ideal[j] += n*max(0, min(j+1, w, h, w+h-1-j))
        tipos, n = mezclar(originales)
        pasos += n
        bandas += len(tipos)
        for v, veces in tipos.items():
            partes = [i for i, m in enumerate(v, 1) for _ in range(m)]
            assert sum(partes) == K and sum(j < a for j in partes) <= 3
            mask = sum(1 << (x-1) for x in accumulate(reversed(partes)))
            filas.extend(([0]*(h-1)+[mask])*veces)
    H = a*(2*a-1)
    sep = [0]*H
    x = 0
    for i in range(K//a):
        w = a+(i < K % a)
        alto = 2*a-1 if w > a else a
        for y in range(0, H, alto):
            sep[y+a-1] |= 1 << (x+a-1)
            sep[y+alto-1] |= 1 << (x+w-1)
        x += w
    assert x == K
    regular = cuenta(K, sep, 2*a-1)
    t = filas+sep
    real = cuenta(K, t, techo)
    # Exterior máximo sobre el separador a distancia a.
    assert cuenta(K, t+[0]*(a-1)+[(1 << K)-1], techo) == [
        n+K*(i < a) for i, n in enumerate(real)]
    for i in range(a):
        assert regular[i] == real[i]-ideal[i] == (i+1)*regular[0]
    assert sum(real)-sum(ideal) == K*H
    error = sum(abs(x-y) for x, y in zip(real, ideal))
    assert error <= K*(H+2*techo*bandas)
    return pasos, bandas, K*len(t)


if __name__ == "__main__":
    rng = Random(6049)
    datos = [caso(rng, a, 17*a+r) for a in range(2, 10) for r in range(a)]
    print("Casos", len(datos))
    print("Promedios, bandas y celdas", *(sum(v) for v in zip(*datos)))
