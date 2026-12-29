"""Control completo. Ejecutar con aserciones activas, Python 3 y compilador C++17."""
from collections import Counter
from math import comb
from pathlib import Path
from subprocess import check_output, run
from tempfile import TemporaryDirectory

AQUI = Path(__file__).resolve().parent


def comprobar_tabla():
    vistos = set()
    for linea in (AQUI / "tabla_perfiles_de_cinco_a_ocho.txt").read_text().splitlines():
        vector, datos = linea.split("|")
        h = tuple(map(int, vector.split()))
        assert h not in vistos
        vistos.add(h)
        r = len(h) - 1
        capa = set()
        for ab in datos.split():
            x, y = map(int, ab.split(","))
            assert min(x, y, r - x - y) >= 0
            capa.add((x, y, r - x - y))
        assert len(capa) == len(datos.split())
        for valor in reversed(h):
            assert len(capa) == valor
            capa = {(a - 1, b, c) for a, b, c in capa if a} | {
                (a, b - 1, c) for a, b, c in capa if b} | {
                (a, b, c - 1) for a, b, c in capa if c}
    return vistos


def comprobar_piezas():
    for a, b, p in ((6, 12, 1), (8, 8, 1), (8, 14, 3), (8, 20, 5)):
        e = {(i, j) for i in range(a) for j in range(b)}
        m = {(i, j) for i, j in e if min(i, j) and (i-j) % 3 == 0}
        assert len(m) == a*b//4 + p
        assert len(sombra(m)) == 3*len(m)
        assert sombra(sombra(m)) == e
    e = {(i, j) for i in range(10) for j in range(10-i)}
    m = {(0, 8), (0, 9), (1, 1), (1, 4), (1, 8), (2, 2), (2, 5), (2, 7), (3, 6),
         (4, 1), (4, 3), (4, 5), (5, 4), (6, 1), (6, 3), (7, 2), (8, 1), (9, 0)}
    assert len(m) == 18 and len(sombra(m)) == 41 and sombra(sombra(m)) == e


def sombra(m):
    return m | {(x-1, y) for x, y in m if x} | {(x, y-1) for x, y in m if y}


def verificar():
    assert __debug__
    comprobar_piezas()
    tabla = comprobar_tabla()
    with TemporaryDirectory() as carpeta:
        exe = Path(carpeta) / "comprobar"
        assert run(["ls", "-d", exe], capture_output=True).returncode != 0
        run(["c++", "-std=c++17", "-O3", AQUI / "control_perfiles_de_cinco_a_ocho.cpp",
             "-o", exe], check=True)
        lineas = check_output([exe], text=True).splitlines()
    total, faltan = Counter(), Counter()
    vistos, usados = set(), set()
    for fila in lineas:
        clase, *datos = fila.split()
        u, d, *datos = map(int, datos)
        if clase == 'C':
            assert (u, d) not in vistos and len(datos) == 2
            vistos.add((u, d))
            assert faltan[u, d] == datos[1]
            total[u] += datos[0]
            continue
        assert clase == "H" and (u, d) not in vistos
        R, g, l, *cortes = datos
        W = u+2*d-4
        assert W-l == sum(cortes)
        A = sum(c % 2 for c in cortes)-l+2*R-u
        h = [comb(i+2, 2)-sum(comb(max(0, i-W+c+2), 2) for c in cortes)
             for i in range(W)]
        E = h[-1]
        D, resto = divmod(2*E-A-4*g, 8)
        assert D > 0 and resto == 0
        h = tuple(h+[E-D, E-3*D-g])
        assert h in tabla
        usados.add(h)
        faltan[u, d] += 1
    assert vistos == {(u, d) for u in range(5, 9) for d in range(3, 32)}
    assert usados == tabla
    print("u particiones tuplas que requieren tabla")
    for u in range(5, 9):
        print(u, total[u], sum(faltan[u, d] for d in range(3, 32)))
    print("Totales", sum(total.values()), sum(faltan.values()))
    print("Vectores distintos", len(tabla), "coeficientes", sum(map(len, tabla)))
    print("Por rango", sorted(Counter(len(h)-1 for h in tabla).items()))


if __name__ == "__main__":
    verificar()
