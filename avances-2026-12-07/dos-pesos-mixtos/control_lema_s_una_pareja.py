#!/usr/bin/env python3
"""Control de ONCE_PUNTOS_POR_CAPAS.md, §7: Lema S, caso de UNA pareja en la palabra del medio.
Ningún humano revisó este archivo. Comprueba casos. La prueba del lema está en la nota.

Uso: python3 -B control_lema_s_una_pareja.py [c_máximo]        (por defecto 7; con 8 tarda 4 minutos)

Modelo: orden por peso puro y pila de un lado. Tres palabras seguidas:
   W_{c-2}, con las letras 0..c-3 y cualquier emparejamiento;
   W_{c-1}, con las letras 0..c-2 y exactamente UNA pareja {a, b};
   W_c, con las letras 0..c-1 y exactamente dos parejas.
Las ternas de las tres palabras comparten de a dos a lo sumo un punto.

Para toda disposición C de W_{c-2} y toda forma de partirla en una lista de letras, arma la
disposición B de la prueba. La letra nueva es n = c-2. Las parejas de W_c son {u, v} y {x, y}.
   Caso II (b = n). B0: la lista, con a cambiada por el bloque {a, n}.
   Caso I (a y b en la lista; p es la primera de las dos y q la otra).
      B1: q va al bloque de p, y n va al final.
      B1': q va al bloque de p, y n va al lugar viejo de q.
      B2: p va al bloque de q, y n va al lugar viejo de p.
   Si B0 o B1 no sirve, la prueba mueve una letra z (x, o y si x está en la pareja de W_{c-1}).
Comprueba tres cosas con las funciones de control_dominancia_un_lado.py:
   1. C -> B es una transición;
   2. con parejas separadas, alguna letra z de B con x <= z <= y queda fuera del tramo
      estricto entre el bloque de u y el de v;
   3. B tiene alguna continuación E en W_c (búsqueda exhaustiva).
"""
import collections
import itertools
import sys
import time

import control_dominancia_un_lado as un_lado
from control_dos_parejas import bloques, emparejamientos, partidas, separadas


def lugar_de_bloques(b):
    return {z: i for i, bl in enumerate(b) for z in bl}


def buena(b, liviana, pesada):
    """¿Alguna letra z de B con x <= z <= y tiene su bloque fuera del tramo estricto entre los de u y v?"""
    lugar = lugar_de_bloques(b)
    lo, hi = sorted(lugar[z] for z in liviana)
    return any(not lo < lugar[z] < hi for z in lugar if min(pesada) <= z <= max(pesada))


def mueve(b, z, w, antes):
    """Saca la letra suelta z y la pone justo antes o justo después del bloque de w."""
    res = [bl for bl in b if bl != (z,)]
    assert len(res) == len(b) - 1
    i = next(i for i, bl in enumerate(res) if w in bl)
    res.insert(i if antes else i + 1, (z,))
    return res


def cambia(lista, cambios):
    """La lista como bloques sueltos, con algunas letras cambiadas por un bloque o quitadas (None)."""
    res = []
    for t in lista:
        if t in cambios:
            if cambios[t] is not None:
                res.append(cambios[t])
        else:
            res.append((t,))
    return res


def arma_b(lista, a, b, p1, p2, c):
    """La disposición B de la prueba, como lista de bloques, y el nombre del caso."""
    n = c - 2
    sep = separadas(p1, p2)
    liviana, pesada = (p1, p2) if max(p1) < min(p2) else (p2, p1)
    x, y = min(pesada), max(pesada)
    pos = {t: i for i, t in enumerate(lista)}
    if b == n:
        b0 = cambia(lista, {a: (a, n)})
        if not sep or buena(b0, liviana, pesada):
            return b0, "II, B0"
        z = x if a != x else y
        lug = lugar_de_bloques(b0)
        assert z in pos and z != a
        if pos[z] < pos[a]:
            return mueve(b0, z, min(liviana, key=lambda t: lug[t]), True), "II, z hacia antes"
        return mueve(b0, z, max(liviana, key=lambda t: lug[t]), False), "II, z hacia después"
    p, q = (a, b) if pos[a] < pos[b] else (b, a)
    b1 = cambia(lista, {p: (p, q), q: None}) + [(n,)]
    if not sep or buena(b1, liviana, pesada):
        return b1, "I, B1"
    assert y <= c - 3
    z = x if x not in (a, b) else y
    assert z in pos and z not in (a, b)
    lug = lugar_de_bloques(b1)
    w_antes = min(liviana, key=lambda t: lug[t])
    w_despues = max(liviana, key=lambda t: lug[t])
    assert lug[w_antes] < lug[z] < lug[w_despues]
    if pos[z] < pos[p]:
        return mueve(b1, z, w_antes, True), "I, z antes de la pareja"
    if pos[z] > pos[q]:
        return mueve(cambia(lista, {p: (p, q), q: (n,)}), z, w_despues, False), "I, z después de la pareja"
    b2 = cambia(lista, {p: (n,), q: (p, q)})
    if w_antes in (p, q):
        return b2, "I, z entre p y q, B2"
    return mueve(b2, z, w_antes, True), "I, z entre p y q, z hacia antes"


def combinaciones(c, m1):
    """Parejas {a, b} de W_{c-1} y pares de parejas de W_c compatibles con m1 y entre sí."""
    t1 = [tuple(sorted(p + (c - 2,))) for p in m1]
    dos = [m for m in emparejamientos(range(c)) if len(m) == 2]
    for a, b in itertools.combinations(range(c - 1), 2):
        t2 = [(a, b, c - 1)]
        if any(len(set(s) & set(t)) > 1 for s in t1 for t in t2):
            continue
        for p1, p2 in dos:
            t3 = [tuple(sorted(p1 + (c,))), tuple(sorted(p2 + (c,)))]
            if any(len(set(s) & set(t)) > 1 for s in t1 + t2 for t in t3):
                continue
            yield a, b, p1, p2


def main():
    t0 = time.time()
    tope = int(sys.argv[1]) if len(sys.argv) > 1 else 7
    print("Control del Lema S con una pareja en la palabra del medio. Ningún humano revisó este archivo.")
    fallas = 0
    for c in range(4, tope + 1):
        casos = malas_trans = malas_lugar = sin_e = 0
        por_caso = collections.Counter()
        con_e = {}
        for m1 in emparejamientos(range(c - 2)):
            bl = bloques(range(c - 2), m1)
            tipos = list(combinaciones(c, m1))
            for disp in itertools.permutations(bl):
                viejos = un_lado.prefijos(disp)
                for lista in partidas(disp):
                    for a, b, p1, p2 in tipos:
                        casos += 1
                        nueva, nombre = arma_b(lista, a, b, p1, p2, c)
                        por_caso[nombre] += 1
                        assert sorted(z for bq in nueva for z in bq) == list(range(c - 1))
                        assert sum(len(bq) == 2 for bq in nueva) == 1 and tuple(sorted(next(bq for bq in nueva if len(bq) == 2))) == (a, b)
                        pb = un_lado.prefijos(nueva)
                        if not un_lado.transicion(viejos, pb, c - 2, "uno"):
                            malas_trans += 1
                        if separadas(p1, p2):
                            liviana, pesada = (p1, p2) if max(p1) < min(p2) else (p2, p1)
                            if not buena(nueva, liviana, pesada):
                                malas_lugar += 1
                        clave = (tuple(pb), p1, p2)
                        if clave not in con_e:
                            if len(con_e) > 300000:      # tope de memoria
                                con_e.clear()
                            be = bloques(range(c), [p1, p2])
                            con_e[clave] = any(True for _ in un_lado.extensiones(pb, be, c - 1, "uno"))
                        sin_e += not con_e[clave]
        fallas += malas_trans + malas_lugar + sin_e
        print("c = %d: %d casos (emparejamiento de W_%d, disposición C, partida, pareja de W_%d, dos parejas de W_%d); "
              "transiciones C -> B que fallan: %d; sin letra fuera del tramo: %d; B sin continuación: %d."
              % (c, casos, c - 2, c - 1, c, malas_trans, malas_lugar, sin_e))
        print("   por caso de la prueba: " + "; ".join("%s: %d" % kv for kv in sorted(por_caso.items())))
    print("Fallas: %d." % fallas)
    print("Tiempo: %.0f s" % (time.time() - t0))


if __name__ == "__main__":
    main()
