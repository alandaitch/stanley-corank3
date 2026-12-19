#!/usr/bin/env python3
"""Control del puente de DOMINANCIA_DE_UN_LADO.md, §2. Ningún humano revisó este archivo.

Comprueba casos. No prueba ningún enunciado general.

Compara dos lenguajes en ejemplos.
- Noviembre: regla R1 con primer centro libre y pila D. Programas de
  avances-2026-11-28/rectas-de-tres y avances-2026-11-28/rectas-de-tres-2.
- Diciembre: orden por peso con último punto libre y criterio de parejas.
  Programa control_dominancia_un_lado.py.

Uso: python3 -B control_puente_r1.py [casos] [fallas9]

El archivo de fallas es optativo. Lo escribe control_dominancia_ternas.py.

Partes:
1. Pila D con primer centro p contra pila de parejas con último punto p.
   Sistemas al azar de 5 a 9 puntos, los 30 rotulados del plano de Fano y una muestra del archivo.
2. Pila real R1 con primer centro p contra pila anidada con último punto p, con pesos enteros distintos.
   La pila anidada del orden por peso se busca acá con un programa propio.
   Sistemas al azar de 5 a 8 puntos y los 30 rotulados del plano de Fano.
3. Plano T_2 con los pesos 4 a 10: primeros centros con pila R1.
"""
import os
import random
import sys
import time

AQUI = os.path.dirname(os.path.abspath(__file__))
BASE = os.path.normpath(os.path.join(AQUI, "..", ".."))
sys.path.insert(0, os.path.join(BASE, "avances-2026-11-28", "rectas-de-tres-2"))
sys.path.insert(0, os.path.join(BASE, "avances-2026-11-28", "rectas-de-tres"))
sys.path.insert(0, AQUI)

import dominio  # noqa: E402  (noviembre)
import nucleo  # noqa: E402  (noviembre)
import control_dominancia_un_lado as un_lado  # noqa: E402  (diciembre)

sys.setrecursionlimit(100000)


def sistema_azar(n, rng):
    """Sistema de ternas al azar: dos ternas comparten a lo sumo un punto."""
    ternas = [(x, y, z) for x in range(n) for y in range(x + 1, n) for z in range(y + 1, n)]
    rng.shuffle(ternas)
    usados = set()
    res = []
    tope = rng.randrange(0, len(ternas) + 1)
    for t in ternas[:tope]:
        pares = {(t[0], t[1]), (t[0], t[2]), (t[1], t[2])}
        if not (pares & usados):
            usados |= pares
            res.append(t)
    return sorted(res)


def anidada_real(orden, rectas, a):
    """Decide si el orden de inserción admite pila anidada con los pesos a. Búsqueda exhaustiva."""
    n = len(orden)
    bls = [None] + [un_lado.bloques(orden, rectas, i) for i in range(1, n)]
    muertos = set()

    def cortes(disposicion):
        c, res = 0, []
        for b in disposicion:
            c += sum(a[x] for x in b)
            res.append(c)
        return res

    def permutaciones(bl):
        if not bl:
            yield ()
            return
        for k in range(len(bl)):
            for resto in permutaciones(bl[:k] + bl[k + 1:]):
                yield (bl[k],) + resto

    def busca(i, vieja):
        if i == n:
            return True
        clave = (i, vieja)
        if clave in muertos:
            return False
        g = orden[i - 1]
        viejos = cortes(vieja)
        for nueva in permutaciones(bls[i]):
            nuevos = cortes(nueva)
            if all(any(c <= d <= c + a[g] for d in nuevos) for c in viejos):
                if busca(i + 1, nueva):
                    return True
        muertos.add(clave)
        return False

    return busca(2, tuple(bls[1])) if n >= 2 else True


def parte_1(rng, casos, archivo):
    sistemas = [(n, sistema_azar(n, rng)) for n in (rng.randrange(5, 10) for _ in range(casos))]
    sistemas += [(7, list(r)) for r in un_lado.rotulados_fano()]
    if archivo:
        lista = un_lado.lee(archivo)
        sistemas += [(9, list(r)) for r in rng.sample(lista, min(casos, len(lista)))]
    iguales = con_pila = 0
    for n, rectas in sistemas:
        rango = [n - 1 - x for x in range(n)]      # el rótulo n-1 es el más pesado: rango 0
        for p in range(n):
            pisos = dominio.pisos_de_orden(n, rectas, dominio.orden_r1_rangos(n, rectas, rango, p))
            nov = dominio.pila_dom(pisos, rango, None) is not None
            dic = un_lado.admite(un_lado.con_ultimo(n, p), rectas, "parejas")
            assert nov == dic, ("pila D contra parejas", n, rectas, p, nov, dic)
            iguales += 1
            con_pila += nov
    return iguales, con_pila


def parte_2(rng, casos):
    sistemas = [(n, sistema_azar(n, rng)) for n in (rng.randrange(5, 9) for _ in range(casos))]
    sistemas += [(7, list(r)) for r in un_lado.rotulados_fano()] * 3
    iguales = con_pila = 0
    for n, rectas in sistemas:
        if rng.random() < 0.5:
            desvios = rng.sample(range(0, 40), n)
            a = sorted(1000 + e for e in desvios)   # casi iguales
        else:
            a = sorted(rng.sample(range(1, 60), n))  # generales
        for p in range(n):
            estado, _ = nucleo.buscar_r1(n, rectas, a, primero=p)
            assert estado in ("si", "no"), ("límite", n, rectas, a, p)
            dic = anidada_real(un_lado.con_ultimo(n, p), rectas, a)
            assert (estado == "si") == dic, ("pila R1 contra orden por peso", n, rectas, a, p, estado, dic)
            iguales += 1
            con_pila += dic
    return iguales, con_pila


def parte_3():
    t2 = [(0, 1, 4), (0, 2, 3), (0, 5, 6), (1, 2, 5), (1, 3, 6), (2, 4, 6), (3, 4, 5)]
    w = [4, 5, 6, 7, 8, 9, 10]
    validos = nucleo.primeros_validos(7, t2, w)
    assert validos == [0, 1, 2, 3, 4, 5]
    assert [p for p in range(7) if anidada_real(un_lado.con_ultimo(7, p), t2, w)] == validos
    return validos


if __name__ == "__main__":
    casos = int(sys.argv[1]) if len(sys.argv) > 1 else 300
    rng = random.Random(20261219)
    t0 = time.time()
    print("Control del puente de DOMINANCIA_DE_UN_LADO.md. Ningún humano revisó este archivo.")
    archivo = sys.argv[2] if len(sys.argv) > 2 else None
    ig, con = parte_1(rng, casos, archivo)
    print(f"Parte 1. Pila D con primer centro p y pila de parejas con último punto p: {ig} pares de sistema y punto.")
    print(f"   Coinciden todos. Con pila: {con}. Sin pila: {ig - con}.", flush=True)
    ig, con = parte_2(rng, casos)
    print(f"Parte 2. Pila real R1 con primer centro p y pila anidada con último punto p: {ig} pares.")
    print(f"   Coinciden todos. Con pila: {con}. Sin pila: {ig - con}.", flush=True)
    print(f"Parte 3. Plano T_2 con los pesos 4 a 10. Primeros centros con pila R1: {parte_3()}. Coincide con los últimos puntos válidos.")
    print(f"Tiempo: {time.time() - t0:.0f} s")
    print("RESULTADO: los dos lenguajes coinciden en todos los casos.")
