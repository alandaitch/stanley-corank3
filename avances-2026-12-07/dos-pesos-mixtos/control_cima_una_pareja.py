#!/usr/bin/env python3
"""Control del Hecho 8 de DOMINANCIA_DE_UN_LADO.md, §6: el Lema F′ con dominancia.
Ningún humano revisó este archivo.

Comprueba casos. No prueba ningún enunciado general.

Hecho 8: sean g y c centros seguidos. La palabra de c tiene a lo sumo una pareja.
Si la pareja no contiene a g, alguna de sus dos letras es más liviana que g.
Entonces toda disposición B de la palabra de g tiene una disposición A de la palabra de c
con transición de dominancia. El control arma la A de la prueba y revisa la transición.

Parte 1. Orden puro. Todos los sistemas de 5, 6 y 7 puntos con la cima en a lo sumo una terna.
         Toda disposición B de la palabra anterior. Los dos órdenes dentro de los bloques partidos.
Parte 2. Órdenes de inserción al azar, con semilla fija, que cumplen la hipótesis de peso.
         Cuenta aparte los casos con la segunda letra de la pareja más pesada que g.
Parte 3. El ejemplo de la nota sin la hipótesis de peso: la terna 123 con el orden 1, 2, 0, 3.
         El ejemplo de la nota con dos parejas en la cima: las ternas 014 y 234 con el orden puro.
Parte 4. Consecuencia 1, sin la construcción: si el prefijo anterior admite pila, el sistema también.
         Sistemas de 5 a 8 puntos con la cima en a lo sumo una terna.

Uso: python3 -B control_cima_una_pareja.py
"""
import itertools
import random
import time

import control_dominancia_un_lado as un_lado

MODOS = ("uno", "dos")
ESPERADO_4 = [46, 332, 4472, 117237]
ESPERADO_2 = 2166


def arma(b_vieja, pareja, g, invertido):
    """La disposición A de la prueba del Hecho 8. invertido elige el orden dentro de cada bloque partido."""
    nueva = []
    if pareja is None:
        x = y = None
    elif g in pareja:
        x = [u for u in pareja if u != g][0]
        y = None
    else:
        x = next(u for bloque in b_vieja for u in bloque if u in pareja)
        y = [u for u in pareja if u != x][0]
    if y is not None and y > g:
        # la segunda letra es más pesada que g: g va en el lugar de x y la pareja en el lugar de y
        for bloque in b_vieja:
            for u in (reversed(bloque) if invertido else bloque):
                if u == x:
                    nueva.append((g,))
                elif u == y:
                    nueva.append(tuple(sorted(pareja, reverse=True)))
                else:
                    nueva.append((u,))
        return nueva
    for bloque in b_vieja:
        for u in (reversed(bloque) if invertido else bloque):
            if u == x:
                nueva.append(tuple(sorted(pareja, reverse=True)))
            elif u != y:
                nueva.append((u,))
    if pareja is None or y is not None:
        nueva.append((g,))
    return nueva


def mismos_bloques(a, b):
    return sorted(tuple(sorted(x)) for x in a) == sorted(tuple(sorted(x)) for x in b)


def vale(b_vieja, nueva, g):
    viejos, nuevos = un_lado.prefijos(b_vieja), un_lado.prefijos(nueva)
    return all(un_lado.transicion(viejos, nuevos, g, modo) for modo in MODOS)


def parte_1(n):
    orden = list(range(n))
    g = n - 2
    sistemas = armadas = malas = 0
    for s in un_lado.todos_los_sistemas(n):
        s = list(s)
        bloques_c = un_lado.bloques(orden, s, n - 1)
        parejas = [b for b in bloques_c if len(b) == 2]
        if len(parejas) > 1:
            continue
        sistemas += 1
        pareja = parejas[0] if parejas else None
        for b_vieja in itertools.permutations(un_lado.bloques(orden, s, n - 2)):
            for invertido in (False, True):
                nueva = arma(b_vieja, pareja, g, invertido)
                armadas += 1
                if not (mismos_bloques(nueva, bloques_c) and vale(b_vieja, nueva, g)):
                    malas += 1
    return sistemas, armadas, malas


def parte_2(rng, casos):
    armadas = malas = segunda_pesada = 0
    while armadas < casos:
        n = rng.randrange(5, 10)
        s = un_lado.espacio_azar(n, rng, 3)
        orden = list(range(n))
        rng.shuffle(orden)
        g = orden[-2]
        bloques_c = un_lado.bloques(orden, s, n - 1)
        parejas = [b for b in bloques_c if len(b) == 2]
        if len(parejas) > 1 or any(len(b) > 2 for b in bloques_c):
            continue
        pareja = parejas[0] if parejas else None
        if pareja is not None and g not in pareja and min(pareja) > g:
            continue
        b_vieja = list(un_lado.bloques(orden, s, n - 2))
        rng.shuffle(b_vieja)
        if pareja is not None and g not in pareja:
            segunda = [u for bloque in b_vieja for u in bloque if u in pareja][1]
            segunda_pesada += segunda > g
        nueva = arma(b_vieja, pareja, g, rng.random() < 0.5)
        armadas += 1
        if not (mismos_bloques(nueva, bloques_c) and vale(b_vieja, nueva, g)):
            malas += 1
    return armadas, malas, segunda_pesada


def parte_3(s, orden):
    """Cuenta las disposiciones B de la palabra del penúltimo centro sin ninguna A, por tipo."""
    g = orden[-2]
    bloques_g = un_lado.bloques(orden, s, len(orden) - 2)
    bloques_c = un_lado.bloques(orden, s, len(orden) - 1)
    sin_a = {modo: 0 for modo in MODOS}
    for b_vieja in itertools.permutations(bloques_g):
        viejos = un_lado.prefijos(b_vieja)
        for modo in MODOS:
            if not any(un_lado.transicion(viejos, un_lado.prefijos(a), g, modo) for a in itertools.permutations(bloques_c)):
                sin_a[modo] += 1
    return len(list(itertools.permutations(bloques_g))), sin_a


def parte_4(n):
    casos = fallas = 0
    for s in un_lado.todos_los_sistemas(n):
        s = list(s)
        if sum(1 for t in s if n - 1 in t) > 1:
            continue
        resto = [t for t in s if n - 1 not in t]
        for modo in MODOS:
            if un_lado.admite(list(range(n - 1)), resto, modo):
                casos += 1
                if not un_lado.admite(list(range(n)), s, modo):
                    fallas += 1
    return casos, fallas


if __name__ == "__main__":
    t0 = time.time()
    print("Control del Hecho 8: cima con a lo sumo una pareja. Ningún humano revisó este archivo.")
    uno = {}
    for n in (5, 6, 7):
        uno[n] = parte_1(n)
        print(f"Parte 1. Sistemas de {n} puntos con la cima en a lo sumo una terna: {uno[n][0]}. "
              f"Disposiciones armadas: {uno[n][1]}. Con bloques o transición mala: {uno[n][2]}.", flush=True)
    dos = parte_2(random.Random(20261219), 20000)
    print(f"Parte 2. Órdenes al azar con la hipótesis de peso. Disposiciones armadas: {dos[0]}. Malas: {dos[1]}. "
          f"Con la segunda letra más pesada que g: {dos[2]}.", flush=True)
    tres = parte_3([(1, 2, 3)], [1, 2, 0, 3])
    print(f"Parte 3. Terna 123, orden 1, 2, 0, 3. Disposiciones B: {tres[0]}. "
          f"Sin ninguna A: {tres[1]['uno']} de un lado, {tres[1]['dos']} de dominancia.", flush=True)
    tres_b = parte_3([(0, 1, 4), (2, 3, 4)], [0, 1, 2, 3, 4])
    print(f"Parte 3. Ternas 014 y 234, orden puro, dos parejas en la cima. Disposiciones B: {tres_b[0]}. "
          f"Sin ninguna A: {tres_b[1]['uno']} de un lado, {tres_b[1]['dos']} de dominancia.", flush=True)
    cuatro = {}
    for n in (5, 6, 7, 8):
        cuatro[n] = parte_4(n)
        print(f"Parte 4. {n} puntos. Pares de sistema y tipo de pila con prefijo anterior bueno: {cuatro[n][0]}. "
              f"Sin pila en el sistema: {cuatro[n][1]}.", flush=True)
    bien = (uno == {5: (23, 180, 0), 6: (166, 3420, 0), 7: (2236, 139320, 0)}
            and dos[:2] == (20000, 0) and dos[2] == ESPERADO_2
            and tres == (2, {"uno": 2, "dos": 2})
            and tres_b == (6, {"uno": 2, "dos": 2})
            and all(cuatro[n][1] == 0 for n in cuatro)
            and [cuatro[n][0] for n in (5, 6, 7, 8)] == ESPERADO_4)
    print(f"Tiempo: {time.time() - t0:.0f} s")
    print("RESULTADO: " + ("todo coincide con la nota." if bien else "NO COINCIDE."))
