"""Comprobaciones auxiliares de PCD1. Ejecutar sin -O."""
from collections import Counter
import sys


def comprobar_triangulo(b, segundo):
    h = b if segundo else b - b % 2
    ancho = 2 * b
    marcas = {0: set(range(0, ancho, 2)), h: {0, b}}
    for s in range(2, h - 1, 2):
        marcas[s] = {0, *range(3 if segundo else 2, h - s + 1, 2)}
    if segundo:
        marcas[b - 2] = {1}
    # La fila inicial alterna marcas y celdas de edad b.
    # Para iniciar la recurrencia basta que toda pareja incluya un cero.
    actual = [0, b] * b
    q = Counter()
    for u in range(1, h + b + 1):
        nuevas = marcas.get(u % (h + b), set())
        fila = [min(x, y) + 1 for x, y in zip(actual, actual[1:] + actual[:1])]
        for i in nuevas:
            assert fila[i] > 1 and (i + 1) % ancho not in nuevas
            fila[i] = 0
        assert max(fila) <= b
        q.update(fila)
        actual = fila
    assert actual == [0, b] * b
    assert q[1] == 2 * q[0]
    assert sum(q.values()) == ancho * (h + b)
    for j in range(4 if segundo else 3, b):
        assert q[j] == 2 * b + h + 1 + j - (j == h)
    if segundo and b == 5:
        assert q[3] == 19 and q[4] == 20
    return q


def comprobar_borrado(b):
    # Se elimina la marca del origen. Solo se necesitan las marcas
    # del cuadrado de radio b para medir el cambio en sus predecesoras.
    n = 2 * b - 1
    antes = {}
    despues = {}
    cambio = Counter()
    for x in range(b, -b - 1, -1):
        for y in range(b, -b - 1, -1):
            marca = (x - y) % n == 0
            for tabla, borra in ((antes, False), (despues, True)):
                edad = min(tabla.get((x + 1, y), b + 1),
                           tabla.get((x, y + 1), b + 1)) + 1
                if marca and not (borra and (x, y) == (0, 0)):
                    edad = 0
                tabla[x, y] = edad
            if x <= 0 and y <= 0:
                assert antes[x, y] == min((x - y) % n, (y - x) % n)
                assert despues[x, y] <= b
                cambio[antes[x, y]] -= 1
                cambio[despues[x, y]] += 1
    assert cambio == Counter({0: -1, 1: -2, 2: -1, b: 4})


def ciclo(i):
    n = 2 * i + 1
    q = Counter(min(x, n - x) for x in range(n))
    return [q[j] for j in range(i + 1)]


if __name__ == "__main__":
    assert __debug__
    print("Python", sys.version.split()[0])
    cuenta = [0, 0]
    for b in range(2, 101):
        rect = [1] + [2] * (b - 1) + [1]
        assert [a + c for a, c in zip(ciclo(b - 1) + [0], ciclo(b))] == [
            2 * r for r in rect
        ]
        if b >= 3:
            comprobar_borrado(b)
        if b >= 5:
            q = comprobar_triangulo(b, False)
            cuenta[0] += 1
            if b % 2:
                v = comprobar_triangulo(b, True)
                cuenta[1] += 1
                factor = 1 + max(0, v[3] - v[4])
                q = [factor * q[j] + v[j] for j in range(b + 1)]
            assert all(q[i] < q[i + 1] for i in range(3, b - 1))
    print("Rectángulos de 2 a 100. Borrados de 3 a 100.")
    print("Primer patrón", cuenta[0], "casos. Segundo patrón", cuenta[1], "casos.")
    print("Crecimiento estricto verificado en la combinación de 5 a 100.")
