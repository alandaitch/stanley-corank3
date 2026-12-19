#!/usr/bin/env python3
"""Control del Hecho 6 de DOMINANCIA_DE_UN_LADO.md, §6. Ningún humano revisó este archivo.

Comprueba casos. No prueba ningún enunciado general.

Hecho 6: sea S un sistema de ternas rotulado y f un último punto bueno.
Agregamos un punto aislado z de cualquier rango. Entonces f sigue siendo un último punto bueno.
Si el orden por peso puro de S admite pila, z también es un último punto bueno.
Vale para la pila de un lado y para la pila de dominancia.

Parte 1. Existencia. Todos los sistemas rotulados de 4 a 7 puntos.
         Cada último punto bueno, cada rango del punto nuevo, los dos modos.
Parte 2. Construcción de la prueba. Sistemas al azar de 6 a 9 puntos.
         Toma una pila, arma la pila del sistema agrandado como dice la prueba y revisa cada transición.
Parte 3. La hipótesis de peso del caso (c) hace falta: ejemplo de 6 puntos del revisor.
Parte 4. Dato de la Pregunta G1. Todos los sistemas rotulados de 5 a 8 puntos y cada punto z de grado 1 o 2.
         Compara los últimos puntos buenos del sistema sin z con los del sistema entero.

Uso: python3 -B control_punto_aislado.py [procesos]
"""
import random
import sys
import time
from multiprocessing import Pool

import control_dominancia_un_lado as un_lado


def con_punto(rectas, r):
    """Sube en 1 los rótulos mayores o iguales que r. El punto r queda aislado."""
    return [tuple(x if x < r else x + 1 for x in t) for t in rectas]


def sube(x, r):
    return x if x < r else x + 1


def tarea_1(args):
    n, rectas = args
    casos = fallas = 0
    for modo in ("uno", "dos"):
        buenos = un_lado.ultimos_buenos(rectas, n, modo)
        for r in range(n + 1):
            s2 = con_punto(rectas, r)
            for f in buenos:
                casos += 1
                if not un_lado.admite(un_lado.con_ultimo(n + 1, sube(f, r)), s2, modo):
                    fallas += 1
            if (n - 1) in buenos:             # el orden puro de S admite pila: z es buen último punto
                casos += 1
                if not un_lado.admite(un_lado.con_ultimo(n + 1, r), s2, modo):
                    fallas += 1
    return casos, fallas


MEMORIA_4 = {}


def buenos_sin_z(sin_z, m, modo):
    """Últimos puntos buenos de un sistema de m puntos, con memoria por proceso."""
    clave = (m, modo, sin_z)
    if clave not in MEMORIA_4:
        MEMORIA_4[clave] = tuple(un_lado.ultimos_buenos(list(sin_z), m, modo))
    return MEMORIA_4[clave]


def tarea_4(args):
    """Devuelve, por modo y grado, (casos, casos que pierden algún último punto bueno)."""
    n, rectas = args
    res = {}
    for modo in ("uno", "dos"):
        enteros = None
        for z in range(n):
            grado = sum(1 for t in rectas if z in t)
            if grado not in (1, 2):
                continue
            if enteros is None:
                enteros = un_lado.ultimos_buenos(rectas, n, modo)
            sin_z = tuple(sorted(tuple(x if x < z else x - 1 for x in t) for t in rectas if z not in t))
            buenos = buenos_sin_z(sin_z, n - 1, modo)
            pierde = any(sube(f, z) not in enteros for f in buenos)
            casos, malos = res.get((modo, grado), (0, 0))
            res[(modo, grado)] = (casos + 1, malos + (1 if pierde else 0))
    return res


def una_pila(orden, rectas, modo):
    """Devuelve una pila (lista de listas de prefijos) o None."""
    n = len(orden)
    bls = [None] + [un_lado.bloques(orden, rectas, i) for i in range(1, n)]
    muertos = set()
    pila = [((orden[0],),)]

    def busca(i, viejos):
        if i == n:
            return True
        if (i, viejos) in muertos:
            return False
        for nuevos in un_lado.extensiones(viejos, bls[i], orden[i - 1], modo):
            pila.append(nuevos)
            if busca(i + 1, nuevos):
                return True
            pila.pop()
        muertos.add((i, viejos))
        return False

    return list(pila) if busca(2, pila[0]) else None


def bloques_de(prefijos):
    res, antes = [], set()
    for p in prefijos:
        res.append(tuple(sorted(set(p) - antes, reverse=True)))
        antes = set(p)
    return res


def misma_palabra(prefijos, bloques):
    """¿Los prefijos son una disposición de esos bloques?"""
    return sorted(sorted(b) for b in bloques_de(prefijos)) == sorted(sorted(b) for b in bloques)


def pila_agrandada(orden, pila, j, z):
    """La construcción de la prueba. orden y pila son del sistema viejo, ya con los rótulos corridos.
    El punto z entra en el lugar j del orden, con 1 <= j <= len(orden)."""
    n = len(orden)
    nueva = [pila[i] for i in range(1, j)]                 # disposiciones de los centros anteriores a z
    if j == n:                                             # z es el último centro
        vieja = bloques_de(pila[n - 1])
        sueltas = [(x,) for b in vieja for x in sorted(b)] + [(orden[n - 1],)]
        nueva.append(tuple(un_lado.prefijos(sueltas)))
        return orden + [z], nueva
    sig = bloques_de(pila[j])                              # disposición del centro que sigue a z
    sueltas = [(x,) for b in sig for x in sorted(b)]       # refinamiento: la letra más liviana primero
    nueva.append(tuple(un_lado.prefijos(sueltas)))         # disposición de z
    for i in range(j, n):                                  # z primera en las disposiciones siguientes
        nueva.append(tuple(un_lado.prefijos([(z,)] + bloques_de(pila[i]))))
    return orden[:j] + [z] + orden[j:], nueva


def tarea_2(semilla):
    rng = random.Random(semilla)
    casos = fallas = 0
    for _ in range(40):
        n = rng.randint(6, 9)
        rectas = un_lado.espacio_azar(n, rng, 3)
        modo = rng.choice(["uno", "dos"])
        f = rng.randrange(n)
        orden = un_lado.con_ultimo(n, f)
        pila = una_pila(orden, rectas, modo)
        if pila is None:
            continue
        pila = [None] + pila                               # pila[i] = disposición del centro orden[i]
        for r in range(n + 1):
            s2 = con_punto(rectas, r)
            o2 = [sube(x, r) for x in orden]
            p2 = [None] + [tuple(tuple(sorted((sube(x, r) for x in p), reverse=True)) for p in d) for d in pila[1:]]
            # lugar de z: después de los puntos más livianos de la parte creciente
            j = sum(1 for x in o2[:n - 1] if x < r)
            if j == 0:
                continue                                   # z primero: es el Hecho 4
            lugares = [j] + ([n] if f == n - 1 and j != n else [])
            for lugar in lugares:
                o3, nueva = pila_agrandada(o2, p2, lugar, r)
                casos += 1
                # nueva[i - 1] es la disposición del centro o3[i]; revisa palabras y transiciones
                bien = len(nueva) == n
                for i in range(1, n + 1):
                    if not misma_palabra(nueva[i - 1], un_lado.bloques(o3, s2, i)):
                        bien = False
                for i in range(2, n + 1):
                    if not un_lado.transicion(nueva[i - 2], nueva[i - 1], o3[i - 1], modo):
                        bien = False
                if not bien:
                    fallas += 1
    return casos, fallas


if __name__ == "__main__":
    procesos = int(sys.argv[1]) if len(sys.argv) > 1 else 4
    t0 = time.time()
    print("Control del Hecho 6. Ningún humano revisó este archivo.")
    bien = True
    with Pool(procesos) as pool:
        for n in (4, 5, 6, 7):
            sistemas = [list(s) for s in un_lado.todos_los_sistemas(n)]
            total = len(sistemas)
            casos = fallas = 0
            for c, f in pool.imap_unordered(tarea_1, [(n, s) for s in sistemas], chunksize=8):
                casos += c
                fallas += f
            print(f"Parte 1. Sistemas de {n} puntos: {total}. Casos: {casos}. Fallas: {fallas}.", flush=True)
            bien = bien and fallas == 0 and casos > 0
        casos = fallas = 0
        for c, f in pool.imap_unordered(tarea_2, range(100, 148)):
            casos += c
            fallas += f
        print(f"Parte 2. Pilas armadas como dice la prueba: {casos}. Con alguna transición mala: {fallas}.")
        bien = bien and fallas == 0 and casos > 0
    terna = [(3, 4, 5)]
    for modo in ("uno", "dos"):
        antes = un_lado.admite([2, 3, 4, 5, 1], terna, modo)
        despues = un_lado.admite([2, 3, 4, 0, 5, 1], terna, modo)
        print(f"Parte 3. Terna 345, modo {modo}. El orden 2 3 4 5 1 tiene pila: {'sí' if antes else 'no'}. "
              f"El orden 2 3 4 0 5 1 tiene pila: {'sí' if despues else 'no'}.")
        bien = bien and antes and not despues
    with Pool(procesos) as pool:
        total = {}
        for n in (5, 6, 7, 8):
            sistemas = [list(s) for s in un_lado.todos_los_sistemas(n)]
            for res in pool.imap_unordered(tarea_4, [(n, s) for s in sistemas], chunksize=64):
                for (modo, grado), (casos, malos) in res.items():
                    c0, m0 = total.get((n, modo, grado), (0, 0))
                    total[(n, modo, grado)] = (c0 + casos, m0 + malos)
        for (n, modo, grado), (casos, malos) in sorted(total.items()):
            print(f"Parte 4. {n} puntos, modo {modo}, puntos de grado {grado}: {casos}. Pierden algún último punto bueno: {malos}.")
            esperado = {(7, "uno", 2): 63, (7, "dos", 2): 90, (8, "uno", 2): 144, (8, "dos", 2): 648}.get((n, modo, grado), 0)
            bien = bien and malos == esperado
        pares = sum(casos for (n, modo, grado), (casos, malos) in total.items() if modo == "uno" and grado == 1)
        print(f"Parte 4. Pares de sistema y punto de grado 1: {pares}.")
        bien = bien and pares == 439053
    print(f"Tiempo: {time.time() - t0:.0f} s")
    print("RESULTADO: " + ("todo coincide con la nota." if bien else "NO COINCIDE."))
