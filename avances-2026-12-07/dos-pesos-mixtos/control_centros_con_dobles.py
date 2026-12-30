"""Control auxiliar de CCD1. Ejecutar con Python 3.12 sin -O."""
from collections import Counter
from fractions import Fraction
from random import Random
import sys


def medir(alturas, marcas):
    e = {}
    for x in reversed(range(len(alturas))):
        for y in reversed(range(alturas[x])):
            e[x, y] = (0 if (x, y) in marcas else 1 + min(
                e.get((x + 1, y), 10000), e.get((x, y + 1), 10000)))
    assert max(e.values()) < 10000 and marcas <= e.keys()
    return e


def deficit(e):
    c = Counter(e.values())
    return 2 * c[0] - c[1]


def cuadrado(t):
    if t == 2:
        return {(1, 1)}
    assert t == 3
    return {(1, 1), (2, 2)}


def separador(k):
    s = [2] * (k // 2) if k % 2 == 0 else [3] + [2] * ((k - 3) // 2)
    x = 0
    m = set()
    for a in s:
        for y in range(0, 6, a):
            m.update((x + i, y + j) for i, j in cuadrado(a))
        x += a
    assert x == k
    e = medir([6] * k, m)
    assert max(e.values()) == 2 and deficit(e) == 0
    return m


def perfil(k, azar):
    a = azar.randint(2, 7)
    b = []
    while k:
        t = azar.randint(1, min(k, 9 - a))
        b.append(t)
        k -= t
    return a, b


def banda(a, b, n):
    cortes = set()
    x = 0
    for t in b:
        x += t
        cortes.add(x - 1)
    m = {(i, j) for i in cortes for j in range(a - 1, n * a, a)}
    e = medir([a * n] * x, m)
    q = Counter(e.values())
    objetivo = Counter(i + j for ancho in b for i in range(a)
                       for j in range(ancho))
    assert q == Counter({i: n * c for i, c in objetivo.items()})
    assert deficit(e) == n * b.count(1)
    return m, e


def ensayo(k, azar):
    base = set()
    y = 0
    esperado = 0
    antes = {}
    fracciones = Fraction(0)
    ideal = Fraction(0)
    for _ in range(azar.randint(2, 7)):
        a, b = perfil(k, azar)
        coef = Fraction(azar.randint(5, 16), 5)
        n = int(coef)
        m, e = banda(a, b, n)
        ideal += coef * b.count(1)
        fracciones += (coef - n) * b.count(1)
        base.update((i, j + y) for i, j in m)
        antes.update({(i, j + y): v for (i, j), v in e.items()})
        esperado += deficit(e)
        y += a * n
    base.update((i, j + y) for i, j in separador(k))
    y += 6
    e = medir([y] * k, base)
    assert deficit(e) == esperado and ideal - esperado == fracciones
    assert all(e[x] <= v for x, v in antes.items())
    altas = sorted([azar.randint(2, 12) for _ in range(k)], reverse=True)
    arriba = {(i, y + j) for i, h in enumerate(altas)
              for j in range(1, h) if j == h - 1 or azar.randrange(2)}
    union = medir([y + h for h in altas], base | arriba)
    assert all(union[x] == v for x, v in e.items())
    return len(e), sum(e[x] < v for x, v in antes.items()), esperado


def grupo(a, c, pequenos):
    t = sum(pequenos)
    g = [a, *pequenos, c]
    h = [sum(g[j + 1:]) for j, w in enumerate(g) for _ in range(w)]
    celdas = {(x, y) for x, alto in enumerate(h) for y in range(alto)}
    izq = {(x, y) for x in range(a - 5) for y in range(c + t)}
    der = {(x, y) for x in range(a - 5, a + t) for y in range(c - 5)}
    assert izq.isdisjoint(der) and (izq | der) <= celdas
    resto = celdas - izq - der
    assert all(a - 5 <= x < a + t and c - 5 <= y < c + t
               for x, y in resto)
    assert len(resto) <= (5 + t)**2
    return len(celdas)


def cambio():
    filas = ["245", "1", "3", "25", "14", ""]
    marcas = {(int(i), 5 - j) for j, f in enumerate(filas) for i in f}
    e = medir([6] * 6, marcas)
    assert Counter(e.values()) == Counter({0: 9, 1: 17, 2: 10})
    for p in (2, 4, 6, 8):
        n = 2 * p + 6
        m = {(x, y) for x in range(1, n, 2) for y in range(1, n, 2)
             if not (p <= x < p + 6 and p <= y < p + 6)}
        m.update((x + p, y + p) for x, y in marcas)
        e = medir([n] * n, m)
        assert deficit(e) == 1 and max(e.values()) == 2


if __name__ == "__main__":
    assert __debug__
    print("Python", sys.version.split()[0])
    cambio()
    print("Cambio de déficit aislado y con cuatro márgenes.")
    azar = Random(1203)
    ensayos = [ensayo(k, azar) for k in range(5, 51) for _ in range(12)]
    celdas, acortadas, perdidas = map(sum, zip(*ensayos))
    print("Bandas y separador", len(ensayos), "casos", celdas, "celdas")
    print("Edades acortadas antes de unir arriba", acortadas)
    print("Déficit total antes y después del pegado", perdidas)
    grupos = [grupo(azar.randint(16, 42), azar.randint(16, 42),
                    [azar.randint(1, 3) for _ in range(r)])
              for r in range(1, 6) for _ in range(80)]
    print("Grupos", len(grupos), "casos", sum(grupos), "celdas")
