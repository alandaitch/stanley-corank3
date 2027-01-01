#!/usr/bin/env python3
"""Control de los corolarios C y D con dominancia de DOMINANCIA_DE_UN_LADO.md, §6.
Ningún humano revisó este archivo.

Comprueba casos. No prueba ningún enunciado general.

Enunciado: todo sistema de ternas acíclico admite pila de dominancia, con todo rotulado.
El orden de inserción es el de la prueba del Corolario D de DOS_NUCLEOS, §7.

Parte 1. Sistemas acíclicos al azar de 6 a 12 puntos, con semilla fija. El rotulado sale del sorteo.
         Calcula el orden de cierre simple. Revisa que cada punto cierre a lo sumo una terna
         y que su centro anterior esté en ella. Arma la pila con las disposiciones del Hecho 8.
         Revisa cada transición con la dominancia y con la dominancia de un lado.
Parte 2. En los sistemas de hasta 8 puntos, busca además una pila de dominancia sin la construcción.

Uso: python3 -B control_aciclicos_dominancia.py
"""
import itertools
import random
import time

import control_dominancia_un_lado as un_lado
from control_cima_una_pareja import arma, mismos_bloques, vale

ESPERADO = (22069, 2602)


def aciclico(n, rng):
    """Sistema de ternas acíclico al azar. Cada terna nueva une tres componentes del grafo de incidencia."""
    jefe = list(range(n))

    def raiz(x):
        while jefe[x] != x:
            x = jefe[x]
        return x

    rectas = []
    densidad = rng.choice((0.3, 0.6, 1.0))
    candidatas = list(itertools.combinations(range(n), 3))
    rng.shuffle(candidatas)
    for t in candidatas:
        raices = sorted({raiz(x) for x in t})
        if len(raices) == 3 and rng.random() < densidad:
            rectas.append(t)
            jefe[raices[1]] = jefe[raices[2]] = raices[0]
    return sorted(rectas)


def orden_de_cierre(n, rectas, rng):
    """Orden de la prueba del Corolario D. No usa el modo en que se generó el sistema."""
    puestos, orden = set(), []
    while len(orden) < n:
        listas = [t for t in rectas if len(puestos & set(t)) == 1]
        if listas:
            nuevos = [x for x in rng.choice(listas) if x not in puestos]
            rng.shuffle(nuevos)
        else:
            nuevos = [rng.choice([x for x in range(n) if x not in puestos])]
        orden += nuevos
        puestos.update(nuevos)
    return orden


def arma_pila(orden, rectas, rng):
    """Devuelve (hipótesis cumplida, pila bien armada)."""
    disposicion = [(orden[0],)]
    for i in range(2, len(orden)):
        g = orden[i - 1]
        bloques_c = un_lado.bloques(orden, rectas, i)
        parejas = [b for b in bloques_c if len(b) == 2]
        if len(parejas) > 1 or any(g not in p for p in parejas):
            return False, False
        nueva = arma(disposicion, parejas[0] if parejas else None, g, rng.random() < 0.5)
        if not (mismos_bloques(nueva, bloques_c) and vale(disposicion, nueva, g)):
            return True, False
        disposicion = nueva
    return True, True


if __name__ == "__main__":
    t0 = time.time()
    rng = random.Random(20261219)
    print("Control de los corolarios C y D con dominancia. Ningún humano revisó este archivo.")
    sistemas = ternas = sin_hipotesis = mal_armadas = buscadas = sin_pila = 0
    for _ in range(6000):
        n = rng.randrange(6, 13)
        rectas = aciclico(n, rng)
        orden = orden_de_cierre(n, rectas, rng)
        sistemas += 1
        ternas += len(rectas)
        hipotesis, armada = arma_pila(orden, rectas, rng)
        sin_hipotesis += not hipotesis
        mal_armadas += hipotesis and not armada
        if n <= 8:
            buscadas += 1
            sin_pila += not un_lado.admite(orden, rectas, "dos")
    print(f"Parte 1. Sistemas acíclicos: {sistemas}. Ternas: {ternas}. Órdenes fuera de la hipótesis: {sin_hipotesis}. "
          f"Pilas mal armadas: {mal_armadas}.")
    print(f"Parte 2. Sistemas de hasta 8 puntos con búsqueda directa: {buscadas}. Sin pila de dominancia: {sin_pila}.")
    bien = (sistemas, sin_hipotesis, mal_armadas, sin_pila) == (6000, 0, 0, 0) and (ternas, buscadas) == ESPERADO
    print(f"Tiempo: {time.time() - t0:.0f} s")
    print("RESULTADO: " + ("todo coincide con la nota." if bien else "NO COINCIDE."))
