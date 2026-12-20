#!/usr/bin/env python3
"""Control de ONCE_PUNTOS_POR_CAPAS.md, §7: listas universales y lema de tres pasos.
Ningún humano revisó este archivo. Comprueba casos. La prueba de la Proposición U está en la nota.

Uso: python3 -B control_listas_universales.py [archivos_de_fallas] [c_máximo_de_la_parte_1]
     (por defecto: dos_pasos_fallas.txt,dos_pasos_fallas_c10.txt y 8)

Modelo: orden por peso puro y pila de un lado. W_{c-2} tiene las letras 0..c-3 y ninguna pareja.
La lista universal U_j tiene las letras 0..c-4 en orden creciente y la letra c-3 en el lugar j.

Parte 1 (Proposición U, por búsqueda). Para todo emparejamiento de W_{c-3}, toda disposición C0
   y todo lugar j: comprueba que C0 -> U_j es una transición, con el centro anterior c-3.
Parte 2 (datos). Lee las fallas de dos pasos con dos parejas arriba. Para cada terna de palabras
   con fallas busca, de forma exhaustiva, qué listas U_j tienen una cadena U_j -> B -> E.
   Si alguna la tiene, toda disposición de W_{c-3} llega a W_c en tres pasos en esa terna.
   Comprueba además que toda falla tiene W_{c-2} sin parejas.
"""
import collections
import itertools
import sys
import time

import control_dominancia_un_lado as un_lado
from control_dos_parejas import bloques, emparejamientos


def universal(c, j):
    """La lista U_j como tupla de letras."""
    base = list(range(c - 3))
    return tuple(base[:j] + [c - 3] + base[j:])


def parejas(texto):
    """Lee parejas escritas como «ab» o como «a,b»."""
    res = []
    for p in texto.split():
        if "," in p:
            a, b = p.split(",")
        else:
            a, b = p[0], p[1]
        res.append((int(a), int(b)))
    return res


def hay_cadena(c, lista, m2, m3):
    """¿Hay cadena C -> B -> E desde la lista de letras C?"""
    viejos = un_lado.prefijos([(z,) for z in lista])
    b2 = bloques(range(c - 1), m2)
    b3 = bloques(range(c), m3)
    for pb in un_lado.extensiones(viejos, b2, c - 2, "uno"):
        if any(True for _ in un_lado.extensiones(list(pb), b3, c - 1, "uno")):
            return True
    return False


def lee(archivos):
    ternas = collections.Counter()
    con_parejas_abajo = 0
    for archivo in archivos:
        for linea in open(archivo, encoding="utf-8"):
            if "m1:" not in linea or "C (prefijos):" not in linea:
                continue
            c = int(linea.split("c=")[1].split()[0])
            con_parejas_abajo += bool(linea.split("m1:")[1].split("|")[0].split())
            m2 = linea.split("m2:")[1].split("|")[0].strip()
            m3 = linea.split("m3:")[1].split("|")[0].strip()
            ternas[(c, m2, m3)] += 1
    return ternas, con_parejas_abajo


def main():
    t0 = time.time()
    archivos = (sys.argv[1] if len(sys.argv) > 1 else "dos_pasos_fallas.txt,dos_pasos_fallas_c10.txt").split(",")
    tope = int(sys.argv[2]) if len(sys.argv) > 2 else 8
    print("Control de las listas universales. Ningún humano revisó este archivo.")
    fallas = 0
    print("Parte 1. Toda disposición de W_{c-3} continúa en toda lista U_j.")
    for c in range(4, tope + 1):
        casos = malas = 0
        nuevos = [un_lado.prefijos([(z,) for z in universal(c, j)]) for j in range(c - 2)]
        for m0 in emparejamientos(range(c - 3)):
            for disp in itertools.permutations(bloques(range(c - 3), m0)):
                viejos = un_lado.prefijos(disp)
                for pu in nuevos:
                    casos += 1
                    malas += not un_lado.transicion(viejos, pu, c - 3, "uno")
        fallas += malas
        print("c = %d: %d casos (emparejamiento de W_%d, disposición C0, lugar j); transiciones que fallan: %d." % (c, casos, c - 3, malas))
    print("Parte 2. Ternas de palabras con fallas de dos pasos: listas U_j con cadena.")
    ternas, con_parejas_abajo = lee(archivos)
    print("Fallas leídas: %d. Fallas con parejas en W_{c-2}: %d." % (sum(ternas.values()), con_parejas_abajo))
    fallas += con_parejas_abajo
    por_c = collections.defaultdict(list)
    for (c, m2, m3), cuantas in sorted(ternas.items()):
        con = [j for j in range(c - 2) if hay_cadena(c, universal(c, j), parejas(m2), parejas(m3))]
        por_c[c].append(con)
        print("c = %d | m2: %s | m3: %s | fallas de dos pasos: %d | lugares j con cadena: %s"
              % (c, m2, m3, cuantas, " ".join(map(str, con)) if con else "NINGUNO"))
    for c in sorted(por_c):
        sin = sum(not con for con in por_c[c])
        interiores = sum(set(con) >= set(range(1, c - 3)) for con in por_c[c])
        fallas += sin
        print("RESUMEN c = %d: %d ternas de palabras con fallas; sin ninguna U_j con cadena: %d; con cadena en todo lugar interior (0 < j < %d): %d."
              % (c, len(por_c[c]), sin, c - 3, interiores))
    print("Fallas: %d." % fallas)
    print("Tiempo: %.0f s" % (time.time() - t0))


if __name__ == "__main__":
    main()
