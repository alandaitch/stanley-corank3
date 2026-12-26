#!/usr/bin/env python3
"""Control del Hecho 7 y de la Proposición 4 de DOMINANCIA_DE_UN_LADO.md, §6. Ningún humano revisó este archivo.

Comprueba casos. No prueba ningún enunciado general.

Hecho 7 (hilos): un punto aislado z entra en cada disposición posterior justo después de un prefijo.
Los prefijos elegidos forman un hilo: cada uno sirve al anterior.
Proposición 4: caso de la Pregunta G1 en que el punto b de la terna de z es el centro siguiente a z.

Parte 1. Sistemas al azar de 6 a 9 puntos. Toma una pila, elige un hilo al azar,
         arma la pila del sistema agrandado y revisa cada palabra y cada transición.
Parte 2. Todos los sistemas rotulados de 5 a 7 puntos con un punto z de grado 1.
         En cada orden por peso donde b sigue a z, arma la pila como dice la prueba y la revisa.

Uso: python3 -B control_hilos.py [procesos]
"""
import random
import sys
import time
from multiprocessing import Pool

import control_dominancia_un_lado as un_lado
from control_punto_aislado import bloques_de, con_punto, misma_palabra, sube, una_pila


def servidores(p, nuevos, g, modo):
    """Prefijos de la disposición nueva que sirven al prefijo viejo p. El prefijo vacío sirve al vacío."""
    res = [()] if p == () else []
    return res + [v for v in nuevos if un_lado.sirve(p, v, g, modo)]


def con_z(prefijos, q, z):
    """La disposición dada, con la letra suelta z justo después del prefijo q."""
    bl = bloques_de(prefijos)
    lugar = 0
    if q != ():
        lugar = list(prefijos).index(q) + 1
    return tuple(un_lado.prefijos(bl[:lugar] + [(z,)] + bl[lugar:]))


def partida(prefijos, rng):
    """La disposición dada, con cada pareja partida en dos letras sueltas, en orden al azar."""
    sueltas = []
    for b in bloques_de(prefijos):
        letras = list(b)
        rng.shuffle(letras)
        sueltas += [(x,) for x in letras]
    return tuple(un_lado.prefijos(sueltas))


def revisa(orden, rectas, nueva, modo):
    """nueva[i - 1] es la disposición del centro orden[i]. Revisa palabras y transiciones."""
    n = len(orden)
    if len(nueva) != n - 1:
        return False
    for i in range(1, n):
        if not misma_palabra(nueva[i - 1], un_lado.bloques(orden, rectas, i)):
            return False
    for i in range(2, n):
        if not un_lado.transicion(nueva[i - 2], nueva[i - 1], orden[i - 1], modo):
            return False
    return True


def sigue_hilo(o2, p2, desde, q, z, modo, rng, nueva):
    """Agrega a nueva las disposiciones de los centros o2[desde], o2[desde + 1], ...
    con z después de un hilo que arranca en el prefijo q de la disposición de o2[desde]."""
    for i in range(desde, len(o2)):
        nueva.append(con_z(p2[i], q, z))
        if i + 1 < len(o2):
            q = rng.choice(servidores(q, p2[i + 1], o2[i], modo))


def tarea_1(semilla):
    rng = random.Random(semilla)
    casos = fallas = 0
    for _ in range(40):
        n = rng.randint(6, 9)
        rectas = un_lado.espacio_azar(n, rng, 3)
        if rng.random() < 0.5:
            rectas = rectas[:rng.randint(1, len(rectas))]
        modo = rng.choice(["uno", "dos"])
        f = rng.randrange(n)
        orden = un_lado.con_ultimo(n, f)
        pila = una_pila(orden, rectas, modo)
        if pila is None:
            continue
        for r in range(n + 1):
            s2 = con_punto(rectas, r)
            o2 = [sube(x, r) for x in orden]
            p2 = [None] + [tuple(tuple(sorted((sube(x, r) for x in p), reverse=True)) for p in d) for d in pila]
            j = sum(1 for x in o2[:n - 1] if x < r)        # lugar de z en el orden por peso
            for _ in range(3):
                nueva = [p2[i] for i in range(1, j)]       # centros anteriores a z
                if j == 0:                                 # z primero: la palabra del centro siguiente es z sola
                    nueva.append(((r,),))
                    q = rng.choice(servidores((), p2[1], o2[0], modo))
                    sigue_hilo(o2, p2, 1, q, r, modo, rng, nueva)
                else:                                      # z en el medio, más pesado que los anteriores
                    nueva.append(partida(p2[j], rng))
                    q = rng.choice([()] + list(p2[j]))
                    sigue_hilo(o2, p2, j, q, r, modo, rng, nueva)
                o3 = o2[:j] + [r] + o2[j:]
                casos += 1
                if not revisa(o3, s2, nueva, modo):
                    fallas += 1
    return casos, fallas


def tarea_2(args):
    n, rectas = args
    casos = fallas = 0
    rng = random.Random(len(rectas) * 1000 + n)
    for z in range(n):
        suyas = [t for t in rectas if z in t]
        if len(suyas) != 1:
            continue
        sin_z = sorted(tuple(x if x < z else x - 1 for x in t) for t in rectas if z not in t)
        for modo in ("uno", "dos"):
            for f in range(n - 1):
                orden = un_lado.con_ultimo(n - 1, f)
                o2 = [sube(x, z) for x in orden]
                j = sum(1 for x in o2[:n - 2] if x < z)
                if j == 0 or j > n - 2:
                    continue
                o3 = o2[:j] + [z] + o2[j:]
                b = o3[j + 1]
                if b not in suyas[0]:
                    continue
                a = [x for x in suyas[0] if x not in (z, b)][0]
                if o3.index(a) > j:
                    continue
                pila = una_pila(orden, sin_z, modo)
                if pila is None:
                    continue
                p2 = [None] + [tuple(tuple(sorted((sube(x, z) for x in p), reverse=True)) for p in d) for d in pila]
                nueva = [p2[i] for i in range(1, j)]
                nueva.append(partida(p2[j], rng))          # disposición de z
                bl = [tuple(sorted((z, a), reverse=True)) if blq == (a,) else blq for blq in bloques_de(p2[j])]
                nueva.append(tuple(un_lado.prefijos(bl)))  # disposición de b: la pareja [z a] en el lugar de a
                if j + 1 < len(o2):
                    con_a = [p for p in p2[j] if a in p][0]
                    q = rng.choice(servidores(con_a, p2[j + 1], o2[j], modo))
                    sigue_hilo(o2, p2, j + 1, q, z, modo, rng, nueva)
                casos += 1
                if not revisa(o3, rectas, nueva, modo):
                    fallas += 1
    return casos, fallas


if __name__ == "__main__":
    procesos = int(sys.argv[1]) if len(sys.argv) > 1 else 3
    t0 = time.time()
    print("Control del Hecho 7 y de la Proposición 4. Ningún humano revisó este archivo.")
    bien = True
    with Pool(procesos) as pool:
        casos = fallas = 0
        for c, f in pool.imap_unordered(tarea_1, range(200, 260)):
            casos += c
            fallas += f
        print(f"Parte 1. Pilas armadas con un hilo al azar: {casos}. Con alguna palabra o transición mala: {fallas}.", flush=True)
        bien = bien and fallas == 0 and casos > 0
        for n in (5, 6, 7):
            sistemas = [list(s) for s in un_lado.todos_los_sistemas(n)]
            casos = fallas = 0
            for c, f in pool.imap_unordered(tarea_2, [(n, s) for s in sistemas], chunksize=16):
                casos += c
                fallas += f
            print(f"Parte 2. Sistemas de {n} puntos. Casos con b después de z: {casos}. Con alguna palabra o transición mala: {fallas}.", flush=True)
            bien = bien and fallas == 0 and casos > 0
    print(f"Tiempo: {time.time() - t0:.0f} s")
    print("RESULTADO: " + ("todo coincide con la nota." if bien else "NO COINCIDE."))
