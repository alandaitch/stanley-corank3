"""Ensayos independientes de DILS1 con enteros. Python 3.10+."""
from collections import Counter
from itertools import accumulate


def exigir(condicion, mensaje):
    if not condicion:
        raise ValueError(mensaje)


def separacion(marcas, c):
    triangulos = set()
    for u, v in marcas:
        exigir(u >= c and v >= c, "triángulo externo")
        for dx in range(c):
            for dy in range(c - dx):
                punto = u - dx, v - dy
                exigir(punto not in triangulos, "triángulos solapados")
                triangulos.add(punto)


def edades(ancho, alto, marcas):
    """Filas de abajo arriba. Coordenadas de marcas desde uno."""
    exigir((ancho, alto) in marcas, "falta la esquina")
    infinito = ancho + alto
    superior = [infinito] * ancho
    resultado = []
    for y in range(alto, 0, -1):
        derecha = infinito
        for x in range(ancho, 0, -1):
            if (x, y) in marcas:
                derecha = 0
            else:
                derecha = 1 + min(derecha, superior[x - 1])
            superior[x - 1] = derecha
        resultado.append(superior.copy())
    return resultado[::-1]


def histograma(filas):
    return Counter(j for fila in filas for j in fila)


def dilatar(q, d):
    r = Counter()
    for j, a in q.items():
        for u in range(2*d - 1):
            r[d*j + u] += a * (d - abs(d - 1 - u))
    return r


def cuadrados(n):
    """Todas las marcaciones de separación dos en un cuadrado de lado n."""
    esquina = (n, n)
    posibles = [(x, y) for x in range(2, n+1) for y in range(2, n+1)
                if (x, y) != esquina]
    for mascara in range(1 << len(posibles)):
        marcas = {p for i, p in enumerate(posibles) if mascara & (1 << i)}
        marcas.add(esquina)
        cubiertas = {(x-i, y-j) for x, y in marcas
                     for i, j in ((0, 0), (0, 1), (1, 0))}
        if len(cubiertas) == 3 * len(marcas):
            yield marcas


def ensayar_cuadrados(n):
    casos = 0
    for marcas in cuadrados(n):
        origen = {(x, y): min(a+b-x-y for a, b in marcas if a >= x and b >= y)
                  for x in range(1, n+1) for y in range(1, n+1)}
        for d in (1, 2, 3, 4, 5):
            grandes = {(x*d, y*d) for x, y in marcas}
            separacion(grandes, 2*d)
            filas = edades(n*d, n*d, grandes)
            for y, fila in enumerate(filas):
                for x, edad in enumerate(fila):
                    j = origen[x//d + 1, y//d + 1]
                    exigir(edad == d*j + 2*d - 2 - x%d - y%d, "edad dilatada")
            q = Counter(origen.values())
            r = histograma(filas)
            exigir(r == dilatar(q, d), "histograma dilatado")
            exigir(max(r) == d * max(q) + 2*d - 2, "máximo")
            exigir(all(r[j] == (j+1)*q[0] for j in range(2*d)), "empates")
            casos += 1
    print(f"Lado {n}, marcaciones={casos//5}, dilataciones={casos}")


def rectangulo(a, b):
    return Counter(x+y for x in range(a) for y in range(b))


def ensayar_contactos(c0, lista, d):
    """A ambos lados de la inserción se dejan cuatro capas ordinarias."""
    c = d*c0
    pesos = [d*p for p in lista]
    W, t = sum(pesos), max(pesos)
    B = c + t - 2
    L = c + W % c
    M = (W - L) // c
    exigir(L % d == 0 and c <= L < 2*c <= t, "residuo")
    exigir(M >= t//c + 1 >= 3, "ancho")
    for i in {c, L, 2*c, t}:
        exigir(dilatar(rectangulo(c0, i//d), d) == rectangulo(c, i), "producto")
    # Bloque de altura c+1, con marcas cada c columnas en la fila superior.
    h = c*(c+1)
    interior = {(L, y) for y in range(c, h+1, c)}
    interior.update((x, y) for x in range(L+c, W+1, c)
                    for y in range(c+1, h+1, c+1))
    filas = edades(W, h, interior)
    for y, fila in enumerate(filas):
        for x, edad in enumerate(fila):
            if x < L:
                esperada = L-1-x + c-1-y%c
            else:
                esperada = c-1-(x-L)%c + c-y%(c+1)
            exigir(edad == esperada, "interferencia entre franjas o copias")

    extremos = list(accumulate(pesos))
    marcas = {(x, y+4*c) for x, y in interior}
    marcas.update((x, y + offset) for x in extremos for y in range(c, 4*c+1, c)
                  for offset in (0, 4*c+h))
    separacion(marcas, c)
    conjunto = edades(W, h + 8*c, marcas)
    exigir(max(histograma(conjunto)) <= B, "cota de la unión")
    ordinaria = edades(W, 4*c, {(x, y) for x in extremos for y in range(c, 4*c+1, c)})
    exigir(conjunto[-4*c:] == ordinaria, "extremo superior")
    exigir(conjunto[:4*c-B] == ordinaria[:4*c-B], "extremo inferior")
    exigir(conjunto[4*c:4*c+h-B] == filas[:h-B], "interior lejos del contacto")
    return M, L


def main():
    for n in (4, 5):
        ensayar_cuadrados(n)
    total = borde = minimo = 0
    for c0 in range(2, 8):
        for t0 in (2*c0, 2*c0+1):
            for d in (1, 2, 3):
                residuos = set()
                for j in range(c0):
                    lista = [c0+1, c0+1+j, t0]
                    M, L = ensayar_contactos(c0, lista, d)
                    residuos.add(L - d*c0)
                    total += 1
                    borde += t0 == 2*c0
                    minimo += M == 3
                exigir(residuos == set(range(0, d*c0, d)), "residuos incompletos")
    print(f"Contactos={total}, con t=2c hay {borde}, con M=3 hay {minimo}")
    for lista in ([6, 7, 11], [6, 6, 11]):
        sumas = [sum(p for i, p in enumerate(lista) if m & (1 << i))
                 for m in range(1, 8)]
        exigir(all(s % 5 for s in sumas), "sublista de suma múltipla")
        print(f"Pesos divididos {lista}, residuos de las siete sumas", *[s%5 for s in sumas])


if __name__ == "__main__":
    main()
