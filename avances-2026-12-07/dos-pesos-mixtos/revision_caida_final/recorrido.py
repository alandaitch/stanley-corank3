"""Control independiente de la última caída. Ejecutar con Python 3.9 o posterior."""
from math import comb


def particiones(resto, tope, prefijo=()):
    """Recorra todas las sumas hasta el límite."""
    yield prefijo
    for x in range(1, 1 + min(resto, tope)):
        yield from particiones(resto - x, x, prefijo + (x,))


def tableros():
    cantidad = 0
    for filas in particiones(21, 21):
        tablero = {(i, j) for j, ancho in enumerate(filas) for i in range(ancho)}

        def sombra(celdas):
            return {(x - a, y - b) for x, y in celdas
                    for a, b in ((0, 0), (1, 0), (0, 1)) if x >= a and y >= b}

        suma = 0
        for color in range(3):
            base = {(i, j) for i, j in tablero if (i + 2*j) % 3 == color}
            seleccion = base | (tablero - sombra(base))
            assert sombra(seleccion) == tablero
            suma += len(seleccion)
        assert suma == len(tablero) + len(filas) + max(filas, default=0)
        cantidad += 1
    print('Tableros con hasta 21 celdas, incluido el vacío', cantidad)


def aritmetica():
    print('n    particiones    pares con b    mínimo    casos de igualdad')
    cantidad = 0
    pares = limitados = 0
    for n in range(11, 33):
        m = n - 3
        p = t = iguales = 0
        minimo = None
        for partes in particiones(m, m - 6):
            if sum(partes[:2]) > m - 1:
                continue
            p += 1
            x = max(partes, default=0)
            e = m - x
            h = comb(m + 1, 2) - sum(comb(a + 1, 2) for a in partes)
            resto = sum((a + 1) // 2 for a in partes)
            d = sum(comb(a, 2) for a in partes)
            assert h * 2 >= e * m
            assert max(3, x) * (m - resto) >= d
            if x:
                cota = m * (x - 1) - e * max(0, x - e + 1)
                assert 2*d <= cota
                if e == 6 and m == 12:
                    assert 2*d < cota
            for b in range(m - 7):
                t += 1
                limitados += 2*b <= n
                j = max(-comb(b - 1, 2), b - 1 - resto) if b else 0
                j += (h - j) % 2
                margen = h + 3*j + 4 - 2*(e + m)
                assert margen >= 0, (n, b, partes, h, j)
                e0 = e if partes else n - 2
                assert (h + j) // 2 >= (h + e0 + m) // 3
                minimo = margen if minimo is None else min(minimo, margen)
                iguales += margen == 0
        print(f'{n:2d} {p:14d} {t:14d} {minimo:9d} {iguales:20d}')
        cantidad += p
        pares += t
    print('Totales', cantidad, pares)
    print('Pares con 2b menor o igual que n', limitados)


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Active las aserciones.')
    tableros()
    aritmetica()
