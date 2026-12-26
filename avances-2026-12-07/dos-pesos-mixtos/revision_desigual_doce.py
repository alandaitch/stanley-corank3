"""Revisión independiente de los calendarios de Desigual doce.

19 de diciembre de 2026. Codex (OpenAI). Ningún humano revisó este texto.
Uso con Python 3.10 o posterior. Solo biblioteca estándar.
"""
from collections import Counter
from functools import cache
from itertools import combinations


def divisiones(a, auxiliar):
    """Orden de prueba por la cantidad de letras de J, luego por capacidad."""
    todas = tuple(range(a - 1, int(auxiliar), -1))
    for tamano in range(a):
        for J in combinations(todas, tamano):
            T = tuple(w for w in todas if w not in J)
            yield T, J


@cache
def filas(capacidades):
    cuenta = [0] * (max(capacidades, default=0) + 1)
    for w in capacidades:
        for j in range(1, w + 1):
            cuenta[j] += 1
    return tuple(cuenta)


def oferta(capacidades, demanda, gratis, sin_coste, permitidas, obligatoria=0):
    """Máximo de cierres AA. Un resultado negativo señala imposibilidad."""
    presentes = filas(capacidades)
    if demanda < 0 or demanda >= len(presentes):
        return -1
    oferta_inicial = sum(k // 2 for k in presentes)
    if obligatoria:
        if not (0 < obligatoria < len(presentes) and obligatoria in permitidas and demanda):
            return -1
        oferta_inicial -= int(presentes[obligatoria] % 2 == 0)
        demanda -= 1
        gratis = max(0, gratis - int(obligatoria in sin_coste))
    # Categorías por coste en puras (0 o 1) y pérdida de una interna (0 o 1).
    grupos = [[0, 0], [0, 0]]
    for j, cantidad in enumerate(presentes):
        if cantidad and j in permitidas and j != obligatoria:
            grupos[int(j not in sin_coste)][int(cantidad % 2 == 0)] += 1
    minimo = max(gratis, demanda - sum(grupos[1]))
    maximo = min(demanda, sum(grupos[0]))
    if minimo > maximo:
        return -1
    perdida = min(
        max(0, g - grupos[0][0]) + max(0, demanda - g - grupos[1][0])
        for g in range(minimo, maximo + 1)
    )
    return oferta_inicial - perdida


def resuelve(a, x, y, z, m, n, color):
    auxiliar = a >= 4 and m == a - 1
    posibles = set(range(1, a))
    II = set(range(z + 1, z + y + 1))
    T_permitidas = set(range(1, z + y + 1)) if m <= z + y // 2 else posibles
    cuota = (a * (a - 1) // 2 - m - n) // 3
    for T, J in divisiones(a, auxiliar):
        if max(J, default=0) < n or max(T, default=0) < m - int(auxiliar):
            continue
        # 0 indica ausencia de conversión directa en esta prueba.
        obligatoria = z if color == 'T' and (z in T or (auxiliar and z == 1)) else 0
        prohibidas = {z} if color == 'J' and z in J and n <= a // 2 else set()
        qJ = oferta(J, n, min(n, (x + z) // 2), posibles - II, posibles - prohibidas)
        if qJ < 0:
            continue
        qT = oferta(T, m - int(auxiliar), min(m, y // 2), II, T_permitidas, obligatoria)
        if qT >= 0 and qT + qJ >= cuota:
            return True
    return False


def main():
    todas, a_mano = Counter(), Counter()
    faltan = []
    for a in range(3, 13):
        for x in range(1, a + 1):
            for z in range(a - x + 1):
                y = a - x - z
                for m in range(a):
                    for n in range(a):
                        if m + n > a * (a - 1) // 2:
                            continue
                        for color in ('T', 'J') if not y and z else ('0',):
                            todas[a] += 1
                            datos = (a, x, y, z, m, n, color)
                            if not resuelve(*datos):
                                faltan.append(datos)
                                a_mano[a] += 1
    print('a total ordinarios fuera_del_calendario')
    for a in todas:
        print(a, todas[a], todas[a] - a_mano[a], a_mano[a])
    print('Total', sum(todas.values()), sum(todas.values()) - len(faltan), len(faltan))
    print('Fuera del calendario', faltan)
    if faltan != [(3, 2, 1, 0, 2, 1, '0'), (3, 2, 0, 1, 2, 1, 'J')]:
        raise AssertionError('Revisar las excepciones')


if __name__ == '__main__':
    main()
