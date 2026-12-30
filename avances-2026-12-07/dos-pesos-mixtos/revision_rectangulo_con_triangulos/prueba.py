"""Control independiente de RTGE1. Python 3.10+, sin -O."""

from collections import Counter


def rectangulo(a, desplazar):
    # Los ejemplos concretos usan las piezas cortas de DMB1 directamente.
    # R_0 = 6a, s = 2a. Para residuo r positivo se elige u múltiplo de a+r.
    lista = [(a*(a+r), 6*a+r) for r in range(1, a)]
    lista += [(3*a, 6*a), (8*a, 6*a)]
    c = a
    if desplazar:
        c = 2*a-1
        alto = sum(u+(7 if R % a else 6)*a for u, R in lista)
        t = (alto-6) % (a+1)
        while t < 3:
            t += a+1
        lista.append((t*a, 6*a))
    lado = max(u+R for u, R in lista)-2*a
    k = lado + (c-lado) % a
    assert all(8*a < u+R <= k+2*a for u, R in lista)
    assert (k-c) % a == 0
    marcas = set()
    cortes = []
    y = 0

    def regular(x0, x1, y0, y1):
        assert (x1-x0) % a == (y1-y0) % a == 0
        marcas.update((x, v) for x in range(x0+a-1, x1, a)
                      for v in range(y0+a-1, y1, a))

    for u, R in lista:
        w = u+R
        r = R % a
        d = 2*a-r if r else a
        x0, y0 = k-u, y+d
        alto = y0+w-a
        assert y % a == alto % a == 0
        assert x0 >= c+a
        regular(c, x0, y, alto)
        if not r:
            regular(x0, k, y, y0)
        else:
            for x in range(x0, k, a+r):
                marcas.update(((x+a-1, y+a-1), (x+a+r-1, y0-1)))
        # Tomar marcas de la cuadrícula completa por encima del nivel w-2.
        for x in range(x0+a-1, k, a):
            for v in range(alto-1, y0-1, -a):
                if x-x0+v-y0 >= w-2:
                    marcas.add((x, v))
        cortes.append((x0, y0, alto, w, R))
        y = alto
    if c == a:
        regular(0, a, 0, y)
    else:
        assert y % (a+1) == 0
        for v in range(0, y, a+1):
            marcas.update(((a-1, v+a-1), (c-1, v+a)))
    return k, y, c, cortes, marcas


def reservas(a, p, k, h, c, cortes, marcas):
    regular = {(x, y) for x in range(a-1, p, a) for y in range(a-1, p, a)}
    libres = []
    cruzan = 0
    for x in range(k-p, c-1, -p):
        for y in range(0, h-p+1, p):
            central = all(x+p <= x0 or y+p <= y0-(2*a-R % a if R % a else a)
                          or y >= tope for x0, y0, tope, w, R in cortes)
            interna = any(x >= x0 and y >= y0 and y+p <= tope
                          and x-x0+y-y0 >= w-2*a+6*a
                          for x0, y0, tope, w, R in cortes)
            if central or interna:
                sitios = {(i, j) for i in range(p) for j in range(p)
                          if (x+i, y+j) in marcas}
                assert sitios == regular
                libres.append((x, y))
                cruzan += any(y < tope < y+p for _, _, tope, _, _ in cortes)
    return libres, cruzan


def medir(a, k, h, cortes, marcas, modo, libres):
    """Comprobar todas las celdas en modo inicial, las excluidas en los otros dos."""
    if modo != 0:
        marcas = marcas.copy()
        p, posiciones = libres
        for x, y in posiciones:
            marcas.difference_update((i, j) for i in range(x, x+p) for j in range(y, y+p))
            if modo > 0:
                marcas.update((i, j) for i in range(x+a-1, x+p) for j in range(y+a-1, y+p))
    distancias = [a-1 if modo > 0 else 10**9]*k+[10**9]
    n = 0
    cuentas = [Counter() for _ in cortes]
    hist = Counter()
    for y in reversed(range(h)):
        for x in reversed(range(k)):
            valor = 0 if (x, y) in marcas else 1+min(distancias[x], distancias[x+1])
            distancias[x] = valor
            if modo == 0:
                hist[valor] += 1
        for i, (x0, y0, tope, w, R) in enumerate(cortes):
            if y0 <= y < tope:
                limite = min(k, x0+w-2*a-y+y0)
                for x in range(x0, limite):
                    edad = w-2-x+x0-y+y0
                    assert distancias[x] == edad > 2*a-2
                    cuentas[i][edad] += 1
                    n += 1
    for cuenta, (_, _, _, w, R) in zip(cuentas, cortes):
        referencia = Counter({j: min(w-R, w-1-j) for j in range(2*a-1, w-1)})
        assert cuenta == referencia
    if modo == 0:
        assert all(hist[j] == (j+1)*len(marcas) for j in range(a))
        assert sum(t for j, t in hist.items() if j >= 2*a-1) == n
    return n


def main():
    if not __debug__:
        raise RuntimeError("Activar las aserciones.")
    totales = Counter()
    for a in range(2, 13):
        for desplazar in (False, True):
            k, h, c, cortes, marcas = rectangulo(a, desplazar)
            n = medir(a, k, h, cortes, marcas, 0, None)
            totales.update(tableros=1, celdas=k*h, regiones=len(cortes), excluidas=n)
            for p in [2*a, 4*a]:
                libres, cruzan = reservas(a, p, k, h, c, cortes, marcas)
                for modo in [-1, 1]:
                    assert medir(a, k, h, cortes, marcas, modo, (p, libres)) == n
                totales.update(cuadrados=len(libres), cruzan=cruzan)
    for clave in sorted(totales):
        print(clave, totales[clave])
    print("Sin discrepancias.")


if __name__ == "__main__":
    main()
