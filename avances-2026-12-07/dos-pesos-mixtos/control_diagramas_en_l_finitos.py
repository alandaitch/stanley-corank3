"""Verificación auxiliar de TDRL1. Python 3.12 con aserciones."""
from collections import Counter
from itertools import product


def verificar(ancho, alto, marcas, d):
    edad = {}
    for x, y in product(range(ancho), range(alto)):
        edad[x, y] = 0 if (x, y) in marcas else 1 + min(
            edad.get((x-1, y), d+1), edad.get((x, y-1), d+1))
    assert max(edad.values()) <= d
    h = Counter(edad.values())
    for j in range((d+1)//2):
        assert h[j] == (j+1)*len(marcas)


def contorno(p, r, u, v, n):
    al, be = p-u, r-v
    xm, ym = -(n-1)*al, -(n-1)*be
    x0, y0 = xm-3, ym-3
    lado = max(n*p-x0, n*r-y0)+3
    x1, y1 = x0+lado, y0+lado
    cuenta = Counter()
    marcas = set()
    objetivo = Counter()
    for i, j in product(range(n), repeat=2):
        ox, oy = p*i-al*j, r*j-be*i
        marcas.add((ox, oy))
        for x, y in product(range(p), range(r)):
            if x < u or y < v:
                cuenta[ox+x, oy+y] += 1
                objetivo[x+y] += 1
    edades = {}
    for x, y in sorted(cuenta):
        edades[x, y] = 0 if (x, y) in marcas else 1 + min(
            edades.get((x-1, y), p+r), edades.get((x, y-1), p+r))
    assert objetivo == Counter(edades.values())
    assert max(objetivo) == max(p+v, r+u)-2

    def rect(a, b, c, d):
        assert a < b and c < d
        cuenta.update(product(range(a, b), range(c, d)))

    rect(x0, 0, y0, 0)
    rect(n*u, x1, n*v, y1)
    rect(x0, xm+u, n*r, y1)
    rect(n*p, x1, y0, ym+v)
    for i in range(n):
        rect(i*p, i*p+p, y0, -i*be)
        rect(x0, -i*al, i*r, i*r+r)
        if i:
            x, y = xm+u+i*p, ym+v+i*r
            rect(x-p, x, n*r-i*be, y1)
            rect(n*p-i*al, x1, y-r, y)
    assert len(cuenta) == lado*lado
    assert all(k == 1 and x0 <= x < x1 and y0 <= y < y1
               for (x, y), k in cuenta.items())
    return len(cuenta)


def control():
    bloques = diagramas = total = 0
    for a in range(2, 32):
        for u in range(a):
            for paso in range(2):
                g = a+u
                h = (2*a-u if u else a)+paso
                marcas = {(0, 0)}
                if u:
                    marcas.add((g-a, h-a))
                verificar(g, h, marcas, 2*a-1)
                bloques += 1
    for p, r in product(range(2, 9), repeat=2):
        for u, v, n in product(range(1, p), range(1, r), (1, 2, 5)):
            if min(p+v, r+u) <= max(p, r, u+v):
                continue
            total += contorno(p, r, u, v, n)
            diagramas += 1
    print("Bloques", bloques)
    print("Contornos", diagramas)
    print("Celdas en los cuadrados", total)


if __name__ == "__main__":
    control()
