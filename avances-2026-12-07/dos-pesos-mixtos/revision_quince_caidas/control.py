"""Revisión independiente de las bandas para quince caídas. Python 3.10+."""
from collections import Counter
from fractions import Fraction
from itertools import combinations, combinations_with_replacement
from math import lcm
from pathlib import Path
import sys


PARES = ((6, 8, 11), (6, 11, 11), (7, 9, 10), (7, 10, 10))


def exigir(condicion, motivo):
    if not condicion:
        raise ValueError(motivo)


def revisar_banda(clave, mascaras):
    c, g, t = clave
    ancho, alto = g + t, len(mascaras)
    exigir(alto > 0 and alto % c == 0, "altura")
    exigir(all(0 <= m < 2**ancho for m in mascaras), "ancho")

    # Origen en (0,0). La primera capa ordinaria superior basta para
    # consultar todos los caminos que salen por arriba.
    marcas = [(x, y) for y, m in enumerate(mascaras)
              for x in range(ancho) if m & (1 << x)]
    marcas.extend([(g - 1, alto + c - 1), (ancho - 1, alto + c - 1)])
    ocupadas = set()
    for u, v in marcas:
        for i in range(c):
            for j in range(c - i):
                celda = (u - i, v - j)
                exigir(min(celda) >= 0, "triángulo fuera de la banda o de su capa")
                exigir(celda not in ocupadas, "triángulos superpuestos")
                ocupadas.add(celda)

    def ordinaria(x, y):
        borde = g if x < g else ancho
        return borde - 1 - x + c - 1 - y % c

    D = c + t - 2
    delta = [0] * (D + 1)
    arriba = [ordinaria(x, 0) for x in range(ancho)]
    for y in reversed(range(alto)):
        derecha = D + 1
        for x in reversed(range(ancho)):
            if mascaras[y] & (1 << x):
                j = 0
            else:
                j = 1 + min(arriba[x], derecha)
            arriba[x] = derecha = j
            exigir(j <= D, "edad excesiva")
            antigua = ordinaria(x, y)
            exigir(y > 0 or j == antigua, "falta el retorno inferior")
            delta[j] += 1
            delta[antigua] -= 1
    exigir(sum(delta) == 0, "área")
    exigir(all(delta[j] == (j + 1) * delta[0] for j in range(c)), "empates")
    return delta


def relacion(c, t, cambios):
    # En suma cero, las edades c,...,D determinan también la edad cero.
    d = t - 1
    exigir(len(cambios) == d + 1, "cantidad de vectores")
    tabla = [[Fraction(vector[j]) for vector in cambios]
             for j in range(c, c + d)]
    for i in range(d):
        k = next((k for k in range(i, d) if tabla[k][i]), None)
        exigir(k is not None, "primeras columnas dependientes")
        tabla[i], tabla[k] = tabla[k], tabla[i]
        pivote = tabla[i][i]
        tabla[i] = [x / pivote for x in tabla[i]]
        for k in range(d):
            if k != i:
                a = tabla[k][i]
                tabla[k] = [x - a * y for x, y in zip(tabla[k], tabla[i])]

    coef = [-fila[-1] for fila in tabla] + [Fraction(1)]
    escala = lcm(*(x.denominator for x in coef))
    pesos = [int(escala * x) for x in coef]
    exigir(all(x > 0 for x in pesos), "falta positividad estricta")
    for fila in zip(*cambios):
        exigir(sum(a * b for a, b in zip(pesos, fila)) == 0, "relación inválida")
    return pesos


def ternas():
    for c, maximo, especial in [(6, 10, 8), (7, 9, 9), (8, 9, None)]:
        total = 0
        pendientes = []
        for trio in combinations_with_replacement(range(c + 1, 18 - c), 3):
            total += 1
            pares = list(combinations(trio, 2))
            if any(t <= maximo and
                   (g != t or t != especial or trio.count(t) == 3)
                   for g, t in pares):
                continue
            pendientes.append(trio)
            exigir(any((c, g, t) in PARES for g, t in pares), f"sin cubrir {trio}")
        print(f"c={c}, ternas={total}, cubiertas por AETE2={total - len(pendientes)}")
        print("Ternas restantes cubiertas por las bandas", pendientes)


def main(ruta):
    grupos = {par: [] for par in PARES}
    celdas = Counter()
    for i, linea in enumerate(ruta.read_text(encoding="ascii").splitlines(), 1):
        try:
            a, b, d, v, *filas = linea.split()
            clave = c, g, t = int(a), int(b), int(d)
            exigir(clave in grupos and v == "0", "cabecera")
            grupos[clave].append(revisar_banda(clave, [int(m, 16) for m in filas]))
            celdas[clave] += (g + t) * len(filas)
        except ValueError as error:
            raise ValueError(f"línea {i}, {error}") from error

    for clave, cambios in grupos.items():
        c, g, t = clave
        pesos = relacion(c, t, cambios)
        print(f"{clave} bandas={len(cambios)} celdas={celdas[clave]} rango={t - 1}")
        print("Relación positiva en el orden del archivo", *pesos)
    print(f"Total de bandas={sum(map(len, grupos.values()))} celdas={sum(celdas.values())}")
    ternas()


if __name__ == "__main__":
    predeterminada = Path(__file__).resolve().parent.parent / "bandas_quince_caidas.txt"
    main(Path(sys.argv[1]) if len(sys.argv) > 1 else predeterminada)
