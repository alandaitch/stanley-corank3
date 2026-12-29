"""Control completo. Ejecutar con aserciones activas, Python 3 y compilador C++17."""
from collections import Counter
from math import comb
from pathlib import Path
from subprocess import check_output, run
from tempfile import TemporaryDirectory

AQUI = Path(__file__).resolve().parent


def comprobar_tabla():
    vistos = set()
    for linea in (AQUI / "cuatro_perfiles.txt").read_text().splitlines():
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


def libres(ancho, limite, pares):
    yield ()
    for a in range(1, min(ancho, limite) + 1):
        k = a + 2
        if comb(k, 2) <= pares:
            for cola in libres(ancho - a, a, pares - comb(k, 2)):
                yield (k,) + cola


def series(datos):
    tipo, n, t, p, resto, pares, *lista = datos
    compartidas, largas = lista[:6], lista[6:]
    for otras in libres(resto // 2, n - 4, pares):
        if sum(sorted([*otras, *largas, *compartidas], reverse=True)[:2]) > n + 1:
            continue
        pendientes = pares - sum(comb(k, 2) for k in otras)
        masas = [2 * k + 2 for k in compartidas]
        masas[0] += tipo
        masas += [3] * t + [5] * p + [2 * k + 1 for k in largas]
        masas += [2 * k for k in otras] + [4] * pendientes
        yield tuple(comb(i + 2, 2) - sum(comb(max(0, i - 2 * n - 2 + w), 2) for w in masas)
                    for i in range(2 * n + 2))


def verificar():
    assert __debug__
    tabla = comprobar_tabla()
    with TemporaryDirectory() as carpeta:
        exe = Path(carpeta) / "comprobar"
        assert run(["ls", "-d", exe], capture_output=True).returncode != 0
        run(["c++", "-std=c++17", "-O3", AQUI / "control_cuatro_perfiles.cpp", "-o", exe],
            check=True)
        lineas = check_output([exe], text=True).splitlines()
    cuenta = Counter()
    totales = [[0] * 4 for _ in range(2)]
    recorridos, usados = set(), set()
    for fila in lineas:
        clase, *datos = fila.split()
        datos = list(map(int, datos))
        tipo, n = datos[:2]
        if clase == "R":
            cuenta[tipo, n] += 1
            for h in series(datos):
                cuenta[tipo] += 1
                assert h in tabla
                usados.add(h)
        else:
            assert clase == "C" and (tipo, n) not in recorridos
            recorridos.add((tipo, n))
            assert cuenta[tipo, n] == datos[-1]
            for j, valor in enumerate(datos[2:]):
                totales[tipo][j] += valor
    assert recorridos == {(i, n) for i in (0, 1) for n in range(4, 32)}
    assert usados == tabla
    print("tipo perfiles uniformes detallados residuos ampliaciones")
    for i in (0, 1):
        print(i, *totales[i], cuenta[i])
    print("Vectores distintos", len(tabla), "coeficientes", sum(map(len, tabla)))
    print("Por cantidad de dobles", sorted(Counter((len(h) - 2) // 2 for h in tabla).items()))


if __name__ == "__main__":
    verificar()
