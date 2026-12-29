"""Controles locales en cuartos de unidad, sin usar datos ni código del autor."""
from collections import Counter
from itertools import combinations, product


def huecos_tramo(p, i, a, b, orientacion, t):
    # Trasladamos los extremos hasta X_izq=Y_der=0. La masa previa de i es p.
    j = i + p - a - b
    x, y = (a, j + b) if orientacion else (j + b, a)
    assert x + y == p + i and x % 4 != y % 4
    variacion = (int(y % 4 != 0) - int(x % 4 != 0)) * t
    X, Y = x + (t if x % 4 else 0), y - (t if y % 4 else 0)
    assert X + Y + variacion == p + i
    # M-X_izq-Y_der para cada par de extremos contiguos.
    pila = Counter()
    for z, masa, paso in ((0, p, i - t), (i - t, p + i - t, 2*t), (i + t, p + i + t, j - t)):
        interior = [(X, Y)] if i - variacion <= z else []
        puntos = [(0, masa)] + interior + [(masa, 0)]
        for (_, yd), (xi, _) in zip(puntos[1:], puntos):
            pila[paso, masa - xi - yd] += 1
    return pila, variacion


def camino(destino, pasos):
    resultado = Counter()
    peso = destino
    for paso in reversed(pasos):
        resultado[paso, peso] += 1
        peso += paso
    return peso, resultado


def probar(p, i, a, b, t, orientacion):
    j = i + p - a - b
    x, signo = huecos_tramo(p, i, a, b, orientacion, t)
    y, contrario = huecos_tramo(p, i, b, a, not orientacion, t)
    assert signo == -contrario
    if signo < 0:
        a, b = b, a
    d, m, e = i-t, 2*t, j-t
    pasos = [(p, [m, d]), (p, [d]), (a, [e, e, m]), (b, [e, m, e])]
    esperados = [p+i+t, p+i-t, a+2*j, b+2*j]
    total = Counter()
    for (destino, lista), anterior in zip(pasos, esperados):
        peso, pares = camino(destino, lista)
        assert peso == anterior
        total.update(pares)
    assert x+y == total
    # Un tramo sin nacimiento, con Q independiente de P.
    q = 4*(1+a//4)
    peso, pares = camino(q, [e, m, d])
    assert peso == q + i + j
    assert pares == Counter([(d,q), (m,q+i-t), (e,q+i+t)])


pares = 0
for A, B, P, I in product(range(1, 6), range(1, 6), range(1, 6), range(10)):
    if I + P - A - B < 0:
        continue
    for orientacion in [False, True]:
        probar(4*P, 4*I+2, 4*A, 4*B, 1, orientacion)
        pares += 1

ordenes = 0
for c in range(1, 10):
    for grupo in combinations(range(2*c), c):
        colores = set(grupo)
        for inicio in (1, -1):
            cuenta = Counter((p in colores, inicio*(-1)**p) for p in range(2*c))
            assert all(cuenta[not g, -s] == cantidad for (g,s), cantidad in cuenta.items())
            ordenes += 1

lecturas = 0
for n in range(9):
    # Se omiten los pasos sin cambio. Cada transición conserva su sentido.
    for huecos in combinations(range(2*n), n):
        h = set(huecos)
        variacion = 1
        neg, dif = [], []
        for k in range(2*n):
            if k in h:
                dif.append(variacion)
            else:
                neg.append(-variacion)
            variacion *= -1
        assert sorted(dif) == sorted(neg)
        lecturas += 1

print("Parejas con comparación de huecos geométricos y caminos", pares)
print("Órdenes de tramos de dos tipos", ordenes)
print("Lecturas de paridades fuera de R", lecturas)
