#!/usr/bin/env python3
"""Control de DOS_PAREJAS_EN_EL_MEDIO.md, §6: fallas de dos pasos con una pareja en W_{c-2}, con c = 11.

Ningún humano revisó este archivo. Comprueba casos finitos. No prueba ningún enunciado general.

Uso: python3 -B control_pareja_abajo.py
Importa control_dos_parejas_medio.py, de esta carpeta: usa su búsqueda de continuaciones.
No usa el control inverso ni sus registros.

Para cada una de las tres ternas de palabras del §6:
  Parte 1. Clasifica toda disposición C de W_9: sin continuación, falla de dos pasos o buena.
           C es buena si tiene una continuación viva. Comprueba la forma de la Proposición N
           en toda continuación de toda falla.
  Parte 2. Tres pasos. Recorre toda palabra abstracta W_8 y toda disposición D suya.
           Si D tiene continuación en W_9, busca una continuación buena.
"""

import itertools
import sys
import time
from collections import Counter

import control_dos_parejas_medio as k

C_CIMA = 11
TERNAS_DE_PALABRAS = [
    (((0, 8),), ((1, 5), (6, 7)), ((1, 2), (3, 4)), 32),
    (((0, 8),), ((2, 5), (6, 7)), ((1, 2), (3, 4)), 112),
    (((1, 8),), ((1, 5), (6, 7)), ((1, 2), (3, 4)), 80),
]


def clasifica(W2, W1, W0, ct):
    """Devuelve las disposiciones buenas y las fallas de W_{c-2}."""
    c = C_CIMA
    n, g = c - 2, c - 1
    cima = tuple(sorted(z for p in W0 for z in p))
    u, v, x, y = cima
    bl2 = k.bloques(range(c - 2), W2)
    bl1 = k.bloques(range(c - 1), W1)
    blE = k.bloques(range(c), W0)
    muerta = {}

    def es_muerta(B):
        clave = tuple(B)
        if clave not in muerta:
            E = k.continuacion(list(B), blE, g)
            if E is not None:
                ct.exige(k.transicion(list(B), E, g), "cadena inválida B -> E")
            muerta[clave] = E is None
        return muerta[clave]

    buenas, fallas, sin = set(), [], 0
    for C in itertools.permutations(bl2):
        C = list(C)
        hay = viva = False
        for B in k.continuaciones(C, bl1, n):
            hay = True
            if not es_muerta(B):
                viva = True
                break
        if viva:
            buenas.add(tuple(C))
        elif hay:
            fallas.append(C)
        else:
            sin += 1
    # Las continuaciones de las fallas: transición literal, muertas y con la forma.
    conts = 0
    for C in fallas:
        for B in k.continuaciones(C, bl1, n):
            conts += 1
            ct.exige(k.transicion(C, B, n), "continuación inválida C -> B")
            ct.exige(es_muerta(B), "continuación viva en una falla")
            ct.exige(not k.fuera_de_las_puntas(B, u, y), "punto 1 de la Proposición N")
            ct.exige(k.forma_muerta(k.nucleo_de(B, cima), cima), "puntos 2, 3 y 4 de la Proposición N")
    return buenas, fallas, sin, conts


def tres_pasos(W2, W1, W0, buenas, fallas, ct):
    """Toda D de toda W_{c-3} con continuación en W_{c-2} tiene que llegar a una disposición buena."""
    c = C_CIMA
    n3 = c - 3
    bl2 = k.bloques(range(c - 2), W2)
    conj_fallas = {tuple(C) for C in fallas}
    ternas = [set(p) | {c - 2} for p in W2] + [set(p) | {c - 1} for p in W1] + [set(p) | {c} for p in W0]
    tot = Counter()
    for W3 in k.emparejamientos(range(c - 3)):
        compatible = all(len((set(p) | {c - 3}) & T) <= 1 for p in W3 for T in ternas)
        tot["palabras W_8"] += 1
        tot["palabras W_8 compatibles"] += compatible
        for D in itertools.permutations(k.bloques(range(c - 3), W3)):
            D = list(D)
            tot["disposiciones D"] += 1
            hay = cadena = toca_falla = False
            for C in k.continuaciones(D, bl2, n3):
                hay = True
                if tuple(C) in buenas:
                    ct.exige(k.transicion(D, C, n3), "continuación inválida D -> C")
                    cadena = True
                    break
                toca_falla = toca_falla or tuple(C) in conj_fallas
            if not hay:
                tot["D sin continuación"] += 1
            elif not cadena:
                tot["D sin cadena de tres pasos"] += 1
        sys.stdout.flush()
    return tot


def main():
    t0 = time.time()
    ct = k.Cuenta()
    for W2, W1, W0, esperadas in TERNAS_DE_PALABRAS:
        nombre = (f"W_9 = {k.texto(k.bloques([], W2))}; W_10 = {k.texto(k.bloques([], W1))}; "
                  f"W_11 = {k.texto(k.bloques([], W0))}")
        print(nombre)
        buenas, fallas, sin, conts = clasifica(W2, W1, W0, ct)
        print(f"   Parte 1. Disposiciones de W_9: {len(buenas)} buenas, {len(fallas)} fallas de dos pasos, "
              f"{sin} sin continuación.")
        ct.exige(len(fallas) == esperadas, f"se esperaban {esperadas} fallas")
        print(f"            Continuaciones de las fallas: {conts}. Todas son muertas y tienen la forma "
              "de la Proposición N.")
        print(f"            Ejemplo: C = {k.texto(fallas[0])}.")
        tot = tres_pasos(W2, W1, W0, buenas, fallas, ct)
        print(f"   Parte 2. Palabras W_8: {tot['palabras W_8']} ({tot['palabras W_8 compatibles']} compatibles). "
              f"Disposiciones D: {tot['disposiciones D']}. Sin continuación en W_9: {tot['D sin continuación']}. "
              f"Sin cadena de tres pasos: {tot['D sin cadena de tres pasos']}.")
        ct.exige(tot["D sin cadena de tres pasos"] == 0, "hay una D sin cadena de tres pasos")
        sys.stdout.flush()
    print(f"Tiempo total: {time.time() - t0:.0f} s.")
    print("RESULTADO: sin fallas" if ct.fallas == 0 else f"RESULTADO: {ct.fallas} FALLAS")


if __name__ == "__main__":
    main()
