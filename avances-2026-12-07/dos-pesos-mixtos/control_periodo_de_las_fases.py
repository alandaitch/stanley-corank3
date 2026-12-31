"""Control de recorridos para el lema PTFX1. Python 3.10 o posterior."""
from math import gcd


def ruta(c, t, r, y, n, primero):
    # Montos de cada pareja por operación. Fase B inicial cero.
    v = [(r+1) % c, 0, y % c]
    historial = []
    for bloque in primero:
        i = int(bloque == 'Q')
        for _ in range(n if i else 1):
            for tau in (t if i else 1, 0):
                a, b = v[i:i+2]
                u = (a-b-tau) % c
                if i == 0 and u:
                    assert t+((v[2]-b) % c or c) >= c+u
                    assert t+((v[2]-b-u) % c or c) >= c+(-u) % c
                historial.append((i, u))
                v[i:i+2] = [(a-u) % c, (b+u) % c]
    return v, historial


def rectangulo(c, t, r, l, e, n):
    y = (r-e) % c
    v, a = ruta(c, t, r, y, n, 'PQ')
    w, b = ruta(c, t, r, y, n, 'QP')
    assert v == w == [r % c, (1-l) % c, (y+l) % c]
    assert a[:2] == [(0, r % c), (0, (1-r) % c)]
    assert b[-2:] == [(0, (r+l) % c), (0, (1-r-l) % c)]
    for m, z in ((a[2:], y-1), (b[:-2], y)):
        for j in range(n):
            assert m[2*j:2*j+2] == [(1, (-z-t) % c), (1, (z+2*t) % c)]
            z += 2*t


def alternar(c, y, t, r, k):
    abc = [r+k, k, 0]
    montos = []
    for i in [0, 1]*3:
        u = (abc[i]-abc[i+1]) % c
        if i == 0:
            assert t+((abc[2]-abc[1]) % c or c) >= y+(u-y) % c
        abc[i], abc[i+1] = abc[i+1], abc[i]
        montos.append(u)
    assert abc == [r+k, k, 0]
    assert montos == [r, r+k, k, c-r, c-r-k, c-k]


pasos = extras = trenzas = 0
for c in range(2, 38):
    for t in range(c+2, 3*c+1):
        k, d = t-c, gcd(c, t)
        for r in range(c):
            rectangulo(c, t, r, k, k, 1)
            pasos += 1
        if d < k:
            n = next(i for i in range(1, c+1) if (i*k-d) % c == 0)
            for r in range(c):
                for e in [d, d+1]:
                    rectangulo(c, t, r, d, e, n)
                    extras += 1
        elif k < c:
            for r in range(2, k+1):
                rectangulo(c, t, r, k, k+1, 1)
                extras += 1
            for r in range(k, c-2*k+1):
                for y in range(c+1, t+1):
                    alternar(c, y, t, r, k)
                    trenzas += 1

print("Cuadrados de paso k", pasos)
print("Cuadrados adicionales", extras)
print("Circuitos de seis intercambios", trenzas)
