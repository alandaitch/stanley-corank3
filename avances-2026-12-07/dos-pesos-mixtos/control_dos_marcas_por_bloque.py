"""Controles auxiliares de los parámetros de DMB. Ejecutar sin -O."""
from collections import Counter
from math import gcd, lcm
from random import Random
import sys


def bloque(a, r, s):
    w, h = a+r, a+s
    marcas = {(a-1, a-1), (w-1, h-1)}
    q = Counter()
    for x in range(w):
        for y in range(h):
            q[min(u+v-x-y for u, v in marcas if u >= x and v >= y)] += 1
    assert max(q) <= 2*a-2
    return q, w*h


def tamanos(a):
    tipos = [(a, a)] + [(a+r, 2*a-r) for r in range(1, a)]
    primos = [p for p in range(2, 2*a)
              if all(p % t for t in range(2, p))]
    anchos = []
    for p in primos:
        lista = [(u, v) for u, v in tipos if u % p]
        assert gcd(*(v for u, v in lista)) == 1
        anchos.append(lcm(*(u for u, v in lista)))
    assert gcd(*anchos) == 1


def dos_marcas():
    casos = celdas = 0
    for a in range(2, 41):
        cuadrado = Counter(i+j for i in range(a) for j in range(a))
        for r in range(1, a):
            s = a-r
            q, area = bloque(a, r, s)
            previsto = cuadrado + cuadrado + Counter(
                a+i+j for i in range(r) for j in range(s))
            assert q == previsto
            celdas += area
            q, area = bloque(a, r, 0)
            assert all((j+1)*q[0]-q[j] == max(0, j+1-r)
                       for j in range(a))
            celdas += area
            casos += 2
    for a in range(3, 121):
        tamanos(a)
    print("Bloques", casos, "celdas", celdas)
    print("Máximos comunes divisores de 3 a 120.")


def pareja(n, t, g, b):
    # Simulación aritmética, sin materializar las celdas de masas grandes.
    assert b >= n + len(g)*(n + t)
    h = b + sum(g)
    v = h
    a = n
    area = a*h
    falta = area
    gastadas = 0
    for i, r in enumerate(g, 1):
        h -= r
        area += r*h
        falta += r*h
        cortes = max(0, (h-v+n+t-1)//t)
        y = h - t*cortes
        assert y >= b-i*(n+t) and v-y >= n
        if cortes:
            assert y+t > v-n
        gastadas += a*(v-y)+r*(h-y)
        falta -= a*(v-y)+r*(h-y)
        a += r
        v = y
        assert falta == a*v
    assert area == gastadas + falta
    assert v >= n and a >= n
    return gastadas


def particion(p, g):
    tot = sum(g)
    bordes = [0, tot]
    grupos = []
    i = 0
    for v in g:
        grupos.append((i, i+v))
        i += v
        if i != tot:
            x = i//p*p
            bordes.extend([x-p, x+2*p])
    bordes.append(tot//p*p-p)
    bordes.sort()
    partes = list(zip(bordes, bordes[1:]))
    assert all(v-u >= p for u, v in partes)
    total = 0
    perdidas = 0
    def intersecciones(x, y):
        return {j: min(y, v)-max(x, u) for j, (u, v) in enumerate(grupos)
                if min(y, v) > max(x, u)}
    datos = [intersecciones(*r) for r in partes]
    assert all(len(d) <= 2 and min(d.values()) >= p for d in datos)
    for i, f in enumerate(datos):
        for j in range(i, len(datos)):
            d = datos[j]
            especial = not f.keys().isdisjoint(d) or j == len(datos)-1
            if not especial:
                assert all((y-x) % p == 0 for x, y in (partes[i], partes[j]))
            for a, u in f.items():
                for b, v in d.items():
                    if a < b:
                        total += u*v
                        if especial:
                            assert min(u, v) <= 3*p
                            perdidas += u*v
    assert total == sum(r*s for i, r in enumerate(g) for s in g[:i])
    assert perdidas <= 50*p*tot


if __name__ == "__main__":
    assert __debug__
    print("Python", sys.version.split()[0])
    dos_marcas()
    azar = Random(3518)
    k = 0
    for _ in range(3000):
        a = azar.randint(2, 12)
        t = lcm(*range(a, 2*a))
        n = azar.randint(a, 1000)
        p = azar.randint(n, 2*n)
        u = 10*(p+n+t)
        g = [azar.randint(a, u-1) for _ in range(azar.randint(1, 30))]
        b = max(u, n+len(g)*(n+t)+azar.randint(0, t))
        pareja(n, t, g, b)
        k += len(g)
        particion(p, [azar.randint(u, 13*u) for _ in range(azar.randint(2, 12))])
    print("3000 parejas con", k, "inserciones. 3000 particiones.")
