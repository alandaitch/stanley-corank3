"""Control auxiliar de Parches con dobles. Ejecutar sin -O."""
from collections import Counter
import random
import sys


def deficit(c):
    return 2 * c[0] - c[1]


def histograma(ancho, alto, marca):
    p = Counter()
    superior = [ancho + alto] * (ancho + 1)
    for y in reversed(range(alto)):
        fila = [ancho + alto] * (ancho + 1)
        for x in reversed(range(ancho)):
            if marca(x, y):
                fila[x] = 0
            else:
                fila[x] = 1 + min(superior[x], fila[x+1])
        # Solo se cuenta la zona con margen suficiente por arriba y derecha.
        if y < alto // 2:
            p.update(fila[:ancho // 2])
        superior = fila
    return p


def cambio(i, caso):
    r = 2 * (i + 2)
    p = 2 * i - 1
    m = 2 * p - 1

    def marca(x, y):
        if caso == 0:
            return (x - y) % p == 0
        if caso == 1:
            return (x - y) % m in (0, p)
        if caso == 2:
            return x % 2 == 0 and (y + 1) % 3 == 0
        return x % 2 == 0 and y % (i - 1) == 0

    def medir(mover):
        def elegida(x, y):
            if mover and (x, y) == (r, r):
                return caso == 2
            return marca(x - r, y - r)

        return histograma(4 * r, 4 * r, elegida)

    antes, despues = medir(False), medir(True)
    assert max(antes) <= i
    assert max(despues) == (i + 1 if caso == 3 else i) or caso == 2
    # La ventana puede cortar un período. Solo se compara la variación.
    assert deficit(despues) - deficit(antes) == (caso == 2)
    despues.subtract(antes)
    if caso < 2:
        d = Counter({0: -1, 1: -2, 2: -1})
        d[i] += 4
        if caso == 1:
            d[i - 1] += 1
            d[i] -= 1
        assert d == despues
    elif caso == 3:
        assert despues[i + 1] == 1
    else:
        assert all(despues[j] == 0 for j in range(4, max(despues) + 1))


def edades(alturas, marcas):
    e = {}
    for x in reversed(range(len(alturas))):
        for y in reversed(range(alturas[x])):
            if (x, y) in marcas:
                e[x, y] = 0
            else:
                e[x, y] = 1 + min(e.get((x + 1, y), 10**5),
                                  e.get((x, y + 1), 10**5))
    return e


def tablero(b, defecto, alto):
    # Escalera de lados pares. Dos cortes internos y tres patrones.
    alturas = [280 - 8 * (x // 80) for x in range(660)]
    fondo = {(x, y) for x, h in enumerate(alturas) if x % 2
             for y in range(1, h, 2)}
    if defecto:
        fondo.add((21, 22))
    if alto:
        fondo = {(x, y) for x, y in fondo if x > 29 or y > 15}
    e = edades(alturas, fondo)
    p = Counter(e.values())
    assert max(p) < 10**5 and (max(p) > b) == alto
    assert (deficit(p) > 0) == defecto
    protegidos = set()
    for x, y in e:
        if (x == 0 or y == 0 or (x + 1, y) not in e or (x, y + 1) not in e
                or x in (219, 220, 439, 440) or e[x, y] > b):
            protegidos.add((x, y))
    if defecto:
        protegidos.update({(21, 22), (21, 21), (20, 22), (20, 21), (21, 20)})
    # Propagación de la distancia de máximo en el tablero.
    capas = [protegidos]
    union = protegidos.copy()
    l = 10 * (b + 2)
    for _ in range(l + 2):
        siguiente = {(x + i, y + j) for x, y in capas[-1]
                     for i in (-1, 0, 1) for j in (-1, 0, 1)
                     if (x + i, y + j) in e and (x + i, y + j) not in union}
        capas.append(siguiente)
        union.update(siguiente)
    copia = set().union(*capas[:l + 1]) & fondo
    for x, y in e.keys() - union:
        if x < 220:
            nueva = (x - y) % (2 * b - 1) == 0
        elif x < 440:
            nueva = x % b == y % 2 == 0
        else:
            nueva = (x - y) % (4 * b - 3) in (0, 2 * b - 1)
        if nueva:
            copia.add((x, y))
    assert len(e.keys() - union) > 0
    falta = edades(alturas, copia)
    agregadas = 0
    for x, y in sorted(falta):
        if e[x, y] > b or falta[x, y] <= b:
            continue
        if any((x + i, y + j) in copia
               for i in range(b + 1) for j in range(b + 1 - i)):
            continue
        assert (x + 1, y + 1) in e
        copia.add((x + 1, y + 1))
        agregadas += 1
    final = edades(alturas, copia)
    z = Counter(final.values())
    assert deficit(z) == deficit(p)
    assert all(final[u] == j if j > b else final[u] <= b for u, j in e.items())
    assert sum(p.values()) == sum(z.values())
    return agregadas, len(final)


def correcciones(b, azar):
    v = [azar.randint(-30, 30) for _ in range(b + 1)]
    v[1] = 2 * v[0]
    v[2] -= sum(v)
    norma = max(map(abs, v))
    total = abs(v[0])
    v[2] += 3 * v[0]
    v[0] = v[1] = 0
    for j in range(b, 2, -1):
        total += 2 * abs(v[j])
        v[j - 1] += v[j]
        v[j] = 0
    assert not any(v) and total <= 10 * (b + 1)**2 * norma


if __name__ == "__main__":
    assert __debug__
    print("Python", sys.version.split()[0])
    azar = random.Random(3114)
    cambio(2, 0)
    for b in range(3, 41):
        for caso in range(4):
            cambio(b, caso)
        for _ in range(100):
            correcciones(b, azar)
    print("153 cambios locales y 3800 correcciones enteras.")
    for b in (3, 5, 7):
        datos = [tablero(b, u, v) for u in (False, True) for v in (False, True)]
        print("Edad", b, "reparaciones", [r for r, _ in datos],
              "celdas", sum(n for _, n in datos))
