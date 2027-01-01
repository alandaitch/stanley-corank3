"""Controles auxiliares de ICD1. Ejecutar sin -O desde la carpeta de notas."""
from collections import Counter
from pathlib import Path
import re
import sys


def edades(x0, y0, x1, y1, marcas):
    e = {}
    for x in reversed(range(x0, x1)):
        for y in reversed(range(y0, y1)):
            if (x, y) in marcas:
                e[x, y] = 0
            else:
                e[x, y] = 1 + min(e.get((x + 1, y), 10**5),
                                  e.get((x, y + 1), 10**5))
    return e


def dibujo(w, h, cadena):
    filas = cadena.split("/")
    assert len(filas) == h
    marcas = {(int(c), j) for j, f in enumerate(filas[::-1])
              for c in f if c != "-"}
    assert all(1 <= i < w and 1 <= j < h for i, j in marcas)
    return marcas


def piezas():
    texto = Path(__file__).with_name("INCIDENCIAS_CON_DOBLES.md").read_text()
    patron = r"^\| (\d+) \| (\d+) \| ([0-9/-]+) \|$"
    tabla = {(int(w), int(h)): dibujo(int(w), int(h), cadena)
             for w, h, cadena in re.findall(patron, texto, re.MULTILINE)}
    assert len(tabla) == 8
    mas = re.search(r"^\s*(147/[0-9/-]+)\s*\.", texto, re.MULTILINE)[1]
    especiales = [(8, dibujo(8, 8, mas)), (6, {(u + i, v + i)
                   for u in (0, 3) for v in (0, 3) for i in (1, 2)})]
    for a, m in especiales:
        q = Counter(edades(0, 0, a, a, m).values())
        assert max(q) == 2 and q[1] == 2 * q[0]
        assert q[0] == a * a // 4 + (1 if a == 8 else -1)

    def obtener(w, h):
        if w > h:
            return {(y, x) for x, y in obtener(h, w)}
        if w % 2 == h % 2 == 0:
            return {(x, y) for x in range(1, w, 2) for y in range(1, h, 2)}
        if w % 3 == h % 3 == 0:
            return {(x, y) for x in range(w) for y in range(h)
                    if x % 3 == y % 3 != 0}
        if h >= 10 or w == 6 or h == 6:
            if h == 6:
                return {(y, x) for x, y in cortar(6, w)}
            return cortar(w, h)
        return tabla[w, h]

    def cortar(w, h):
        i = 2 if w == 6 else 5
        return obtener(w, i) | {(x, y + i) for x, y in obtener(w, h - i)}

    celdas = 0
    for w in range(5, 41):
        for h in range(5, 41):
            q = Counter(edades(0, 0, w, h, obtener(w, h)).values())
            assert q[1] == 2 * q[0] and max(q) <= 2
            celdas += sum(q.values())
    print("Rectángulos de lados 5 a 40. Celdas", celdas)
    print("Cambios en 8 por 8 y 6 por 6", [len(m) for a, m in especiales])


def triangulo(l):
    r = (l + 1) // 2 * 2 + 10
    a = -15
    marca = {(x, l - x) for x in range(0, l + 1, 2)}
    for u in range(1, l - 1, 2):
        marca.update([(-1, u), (u, -1)])
    exterior = {(x, y) for x in range(a + 1, r + 1, 2)
                for y in range(a + 1, r + 1, 2)
                if x < -6 or x >= l + 6 or y < -6 or y >= l + 6}
    marca.update(exterior)
    total = len(marca)
    pasos = [(i, j) for i in range(4) for j in range(4 - i)]
    for y in range(a, r + 1):
        for x in range(a, r + 1):
            if min(x, y) >= 0 and x + y < l:
                continue
            if any((x + i, y + j) in marca for i, j in pasos):
                continue
            assert min(x + 1, y + 1) < 0 or x + y + 2 >= l
            marca.add((x + 1, y + 1))
    e = edades(a, a, r + 1, r + 1, marca)
    q = Counter(e.values())
    assert q[1] == 2 * q[0] and max(q) == l
    for j in range(4, l + 1):
        assert q[j] == l - j + 1
    for (x, y), j in e.items():
        if min(x, y) >= 0 and x + y < l:
            assert j == l - x - y
        else:
            assert j <= 3
    return len(marca) - total, len(e)


def cadena(a, b):
    v = [0] * (a + b)
    for x in range(a):
        for y in range(b):
            v[x + y] += 1
    for j in range(2, a + b):
        d = (j + 1) * v[j - 1] - j * v[j]
        assert d >= 0 and (d > 0) == (a <= j)
    assert v[-3:] == [2, 1, 0]


if __name__ == "__main__":
    assert __debug__
    print("Python", sys.version.split()[0])
    piezas()
    pruebas = [triangulo(l) for l in range(4, 101)]
    print("Triángulos de 4 a 100. Reparaciones y celdas",
          sum(t for t, n in pruebas), sum(n for t, n in pruebas))
    total = 0
    for b in range(2, 81):
        for a in range(2, b + 1):
            cadena(a, b)
            total += 1
    print("Intervalos de diferencias positivas", total)
