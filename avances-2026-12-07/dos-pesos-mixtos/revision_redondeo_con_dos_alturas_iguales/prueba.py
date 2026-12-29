"""Controles locales y polinomios de las cajas para los dos sentidos de redondeo."""
from itertools import permutations, product
from collections import Counter


def intersecciones(puntos):
    # Coeficientes firmados de las intersecciones por mínimos de coordenadas.
    coef = Counter()
    for p in puntos:
        c = Counter({p: 1})
        for q, v in coef.items():
            c[tuple(map(min, p, q))] -= v
        coef.update(c)
        coef = Counter({k: x for k, x in coef.items() if x})
    h = Counter()
    for p, valor in coef.items():
        for b in product((0, 1), repeat=3):
            h[sum(x * y for x, y in zip(b, p))] += (-1) ** sum(b) * valor
    return h


def ejemplo(base, escala):
    # Generación de los sitios de DOS_SEMIENTEROS desde sus filas.
    x, p, u, v, *a = [escala * (c * base ** 12 + base ** j)
                      for j, c in enumerate([9, 11, 9, 9, 12, 13, 7, 5, 21, 21, 19, 1])]
    H = x + p
    I = (x - p + u + v) // 2
    J = x - I
    B = sum(a)
    n = B + H + u + v
    sitios = []
    for z, lista, anteriores in (
        (n - B, a, {}),
        (x + u + v, [p, *a[:4], p, *a[4:7], a[7] + p], {2: p, 7: p}),
        (J + u + v, [J + u, v] + [y + I for y in a[:4]] + [u, J + v]
         + [y + I for y in a[4:7]] + [a[7] + p + I],
         {k: I + (p if k in [3, 9] else 0) for k in [2, 3, 4, 5, 6, 8, 9, 10, 11]}),
        (u + v, [2 * J + u, a[3], *a[:3], 2 * J + v, *a[4:7], a[7] + H],
         {1: J, 5: J, 7: H}),
        (v, [2 * J + 2 * u, a[1], a[3], a[2], u, a[0], a[6], a[5], a[4], a[7] + H + u],
         {1: J + u, 6: J + u, 9: u})):
        X = 0
        for i, hueco in enumerate(lista, 1):
            X += hueco - anteriores.get(i, 0)
            if i < len(lista) and i not in anteriores:
                sitios.append((X, n - z - X, z))
        assert X == n - z
    assert len(sitios) == 28
    ref = intersecciones(sitios)
    assert all(k % escala == 0 for k in ref if ref[k])
    for j in range(-escala // 2, escala // 2 + 1):
        nuevo = []
        for X, Y, Z in sitios:
            X += j * int(X % escala != 0)
            Y -= j * int(Y % escala != 0)
            nuevo.append((X, Y, n - X - Y))
        assert intersecciones(nuevo) == ref
        if abs(j) == escala // 2:
            assert all(x % escala == 0 for p in nuevo for x in p)


def signos():
    # Una pareja de tramos en D con cuatro huecos distinguidos y dos esquinas.
    # L, R denotan la negativa izquierda y la derecha.
    lam = dict(a=0, b=0, A=1, B=1)
    mu = dict(a=1, b=-1, A=1, B=-1)
    total = 0
    for sec in permutations('abABLR'):
        if sec.index('R') < sec.index('L'):
            continue
        for signo in (1, -1):
            estado = 0
            pasos = {}
            for c in sec:
                if c in 'abLR':
                    pasos[c] = 1 - 2 * estado
                    estado ^= 1
            if pasos['L'] != -signo or pasos['R'] != signo:
                continue
            # El tramo puede empezar en el borde o acabar en la separadora.
            i = sec.index('L')
            tramos = [sec[:i]] if signo == 1 else [
                sec[i + 1:j] for j in range(i + 1, sec.index('R') + 1)]
            for t in tramos:
                if sum(lam[c] for c in t) == 0 and sum(mu[c] for c in t) == 1:
                    assert pasos['a'] == signo and pasos['b'] == -signo
                    total += 1
    return total


def caminos():
    ensayos = validos = 0
    for n in range(2, 7):
        for clase in product('ABD', repeat=n):
            if 'A' not in clase or 'B' not in clase:
                continue
            for positivos in product(range(3), repeat=n):
                ensayos += 1
                # Mínimo de copias de l en huecos positivos anteriores al primer J.
                if any(positivos[k] + int(clase[k] != 'D') > positivos[k]
                       for k in range(n) for l in range(k + 1, n) if clase[l] == 'D'):
                    continue
                # Las copias de los dos destinos en cada paso de D.
                if any(2 + positivos[k] > 2 * positivos[k]
                       for k in range(n) if clase[k] == 'D'):
                    continue
                d = clase.count('D')
                assert clase[:d] == ('D',) * d and positivos[:d] == (2,) * d
                validos += 1
    return ensayos, validos


print('Caminos, datos iniciales y tras los filtros', *caminos())
print('Tramos con signos', signos())
for base in [100, 10 ** 5, 10 ** 30]:
    ejemplo(base, 20)
print('Comparaciones de numeradores por inclusión y exclusión', 3 * 21)
