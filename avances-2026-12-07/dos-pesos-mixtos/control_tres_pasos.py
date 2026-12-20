#!/usr/bin/env python3
"""Control de ONCE_PUNTOS_POR_CAPAS.md, §7: forma de las fallas de dos pasos y lema de tres pasos.
Ningún humano revisó este archivo. Comprueba casos. No prueba ningún enunciado general.

Uso: python3 -B control_tres_pasos.py dos_pasos_fallas.txt [c_máximo]

Entrada: las fallas de dos pasos con dos parejas en la palabra de arriba, con c = 7, 8 y 9.
Cada línea sale de control_dos_pasos.cpp:
    ./control_dos_pasos g hilos 1 2000 | grep "parejas_arriba=2 "       (g = c - 1)
con el comienzo «EJEMPLO parejas_arriba=2» cambiado por «c=...». Un prefijo es una máscara hexadecimal.

Parte 1. Las fallas de cada c son exactamente la familia F:
   W_{c-2} sin parejas; W_{c-1} con las parejas {0, c-3}, {1, c-2} o {0, c-2}, {1, c-3};
   W_c con la pareja {0, 1} y otra pareja de letras entre 2 y c-4;
   C = las letras 0 y 1, después las letras 2, ..., c-4 en cualquier orden, después c-3; o esos tres tramos al revés.
   Son 8 * C(c-5, 2) * (c-5)! casos.
Parte 2. Lema de tres pasos con dos parejas. Sea C0 una disposición de W_{c-3} con alguna continuación C
   que a su vez tiene continuación en W_{c-1} (C «viva»). C0 falla en tres pasos si todas sus continuaciones
   vivas son fallas de dos pasos. Solo puede pasar en las ternas de palabras de la Parte 1.
   El control recorre, para cada una, todo emparejamiento compatible de W_{c-3} y toda disposición C0.

Usa las transiciones de control_dominancia_un_lado.py, con la pila de un lado.
"""
import collections
import itertools
import math
import sys
import time

import control_dominancia_un_lado as un_lado


def emparejamientos(letras):
    letras = list(letras)
    if not letras:
        yield ()
        return
    x, resto = letras[0], letras[1:]
    for m in emparejamientos(resto):
        yield m
    for i, y in enumerate(resto):
        for m in emparejamientos(resto[:i] + resto[i + 1:]):
            yield ((x, y),) + m


def bloques(letras, pares):
    usadas = set()
    res = []
    for p in pares:
        res.append(tuple(sorted(p, reverse=True)))
        usadas.update(p)
    return res + [(x,) for x in letras if x not in usadas]


def compatibles(ternas):
    return all(len(set(a) & set(b)) <= 1 for a, b in itertools.combinations(ternas, 2))


def lee_emp(texto):
    return tuple(sorted(tuple(sorted(int(ch) for ch in p)) for p in texto.split()))


def mascaras(cadena):
    return tuple(sum(1 << x for x in p) for p in cadena)


def familia(c):
    """La familia F, con cada C como tupla de máscaras de prefijos."""
    res = set()
    medio = list(range(2, c - 3))
    for m2 in (((0, c - 3), (1, c - 2)), ((0, c - 2), (1, c - 3))):
        for ab in itertools.combinations(medio, 2):
            m3 = tuple(sorted([(0, 1), ab]))
            for x in itertools.permutations((0, 1)):
                for y in itertools.permutations(medio):
                    for orden in (x + y + (c - 3,), (c - 3,) + y + x):
                        cadena = un_lado.prefijos([(l,) for l in orden])
                        res.add(((), tuple(sorted(m2)), m3, mascaras(cadena)))
    return res


def main():
    t0 = time.time()
    tope = int(sys.argv[2]) if len(sys.argv) > 2 else 99
    por_c = collections.defaultdict(set)
    for linea in open(sys.argv[1]):
        if not linea.startswith("c="):
            continue
        partes = linea.split("|")
        c = int(partes[0].split()[0][2:])
        m1 = lee_emp(partes[0].split("m1:")[1])
        m2 = lee_emp(partes[1].split("m2:")[1])
        m3 = lee_emp(partes[2].split("m3:")[1])
        cadena = tuple(int(x, 16) for x in partes[3].split(":")[1].split())
        por_c[c].add((m1, m2, m3, cadena))
    print("Control de la forma de las fallas de dos pasos y del lema de tres pasos. Ningún humano revisó este archivo.")
    fallas_control = 0
    for c in sorted(por_c):
        if c > tope:
            continue
        lista = por_c[c]
        f = familia(c)
        formula = 8 * math.comb(c - 5, 2) * math.factorial(c - 5)
        igual = lista == f and len(lista) == formula
        print("Parte 1. c = %d: %d fallas en el archivo; la familia F tiene %d; la fórmula da %d; coinciden: %s."
              % (c, len(lista), len(f), formula, igual))
        fallas_control += not igual
        g = c - 1
        grupos = collections.defaultdict(set)
        for m1, m2, m3, cadena in lista:
            grupos[(m1, m2, m3)].add(cadena)
        casos = fallas3 = 0
        for (m1, m2, m3), malas in sorted(grupos.items()):
            t1 = [(a, b, g - 1) for a, b in m1]
            t2 = [(a, b, g) for a, b in m2]
            t3 = [(a, b, g + 1) for a, b in m3]
            b1 = bloques(range(g - 1), m1)
            b2 = bloques(range(g), m2)
            viva = {}
            for m0 in emparejamientos(range(g - 2)):
                t0_ = [(a, b, g - 2) for a, b in m0]
                if not compatibles(t0_ + t1 + t2 + t3):
                    continue
                b0 = bloques(range(g - 2), m0)
                for perm in itertools.permutations(b0):
                    c0 = tuple(un_lado.prefijos(perm))
                    vivas = []
                    for cc in un_lado.extensiones(c0, b1, g - 2, "uno"):
                        if cc not in viva:
                            viva[cc] = any(True for _ in un_lado.extensiones(cc, b2, g - 1, "uno"))
                        if viva[cc]:
                            vivas.append(mascaras(cc))
                    if not vivas:
                        continue
                    casos += 1
                    if all(v in malas for v in vivas):
                        fallas3 += 1
                        print("   FALLA de tres pasos: m0=%s m2=%s m3=%s C0=%s" % (m0, m2, m3, perm))
        print("Parte 2. c = %d: %d ternas de palabras con fallas de dos pasos; %d casos (emparejamiento de W_%d, C0 con continuación viva); fallas de tres pasos: %d."
              % (c, len(grupos), casos, c - 3, fallas3))
        fallas_control += fallas3
    print("Fallas: %d." % fallas_control)
    print("Tiempo: %.0f s" % (time.time() - t0))


if __name__ == "__main__":
    main()
