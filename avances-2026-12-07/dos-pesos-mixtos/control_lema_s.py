#!/usr/bin/env python3
"""Control de ONCE_PUNTOS_POR_CAPAS.md, §7: Lema S (dos parejas arriba, palabra del medio sin parejas).
Ningún humano revisó este archivo. Comprueba casos. La prueba del lema está en la nota.

Uso: python3 -B control_lema_s.py [c_máximo]        (por defecto 7; con 9 pide varios GB de memoria)

Modelo: orden por peso puro y pila de un lado. Tres palabras seguidas:
   W_{c-2}, con las letras 0..c-3 y cualquier emparejamiento;
   W_{c-1}, con las letras 0..c-2 y SIN parejas;
   W_c, con las letras 0..c-1 y exactamente dos parejas.
Las ternas de las tres palabras comparten de a dos a lo sumo un punto.

Para toda disposición C de W_{c-2} y toda forma de partirla en una lista de letras, arma la
disposición B de la prueba:
   - con parejas no separadas, o con la letra x fuera del tramo entre u y v: la lista y después c-2;
   - con x = c-2: la lista y después x;
   - con x estrictamente entre u y v: la primera de u y v sale de su lugar, la letra c-2 ocupa
     ese lugar, y la letra que salió va justo después de x.
Acá {u, v} es la pareja liviana y {x, y} la pesada, con x < y.
Parte 1. Comprueba tres cosas con las funciones de control_dominancia_un_lado.py:
   1. C -> B es una transición;
   2. con parejas separadas, x no queda estrictamente entre u y v en B;
   3. B tiene alguna continuación E en W_c (búsqueda exhaustiva).
Parte 2. Límite de la hipótesis, por búsqueda exhaustiva de la cadena C -> B -> E, con c = 6 y 7.
   Con UNA pareja en W_{c-1} y TRES parejas en W_c cuenta las disposiciones C sin cadena.
   La cuenta esperada es 92 con c = 6 y 1620 con c = 7. Imprime un ejemplo de cada c.
   Con una pareja en W_{c-1} y DOS parejas en W_c cuenta lo mismo: se espera 0.
"""
import itertools
import sys
import time

import control_dominancia_un_lado as un_lado
from control_dos_parejas import bloques, emparejamientos, partidas, separadas


def pares_de_parejas_arriba(c, m1):
    """Pares de parejas de W_c compatibles con las ternas {a, b, c-2} del emparejamiento m1 de W_{c-2}."""
    abajo = {tuple(sorted(p)) for p in m1}
    en_pareja = {z for p in m1 for z in p}
    for p1 in itertools.combinations(range(c), 2):
        for p2 in itertools.combinations(range(c), 2):
            if p1 >= p2 or set(p1) & set(p2):
                continue
            if p1 in abajo or p2 in abajo:
                continue
            # {z, c-2, c} y {z, w, c-2} compartirían z y c-2
            if any(c - 2 in p and (p[0] if p[1] == c - 2 else p[1]) in en_pareja for p in (p1, p2)):
                continue
            yield p1, p2


def arma_b(lista, p1, p2, c):
    """La disposición B de la prueba, como lista de letras. Devuelve (B, x) con x = None si no hay separación."""
    nueva = c - 2
    if not separadas(p1, p2):
        return lista + [nueva], None
    liviana, pesada = (p1, p2) if max(p1) < min(p2) else (p2, p1)
    x = min(pesada)
    if x == nueva:
        return lista + [nueva], x
    pos = {z: i for i, z in enumerate(lista)}
    lo, hi = sorted(pos[z] for z in liviana)
    if not lo < pos[x] < hi:
        return lista + [nueva], x
    w = lista[lo]
    b = []
    for i, z in enumerate(lista):
        b.append(nueva if i == lo else z)
        if z == x:
            b.append(w)
    return b, x


def hay_cadena(c, disp, m2, m3):
    """¿Hay cadena C -> B -> E? disp: disposición de W_{c-2}. m2, m3: parejas de W_{c-1} y de W_c."""
    viejos = un_lado.prefijos(disp)
    b2 = bloques(range(c - 1), m2)
    b3 = bloques(range(c), m3)
    for pb in un_lado.extensiones(viejos, b2, c - 2, "uno"):
        if any(True for _ in un_lado.extensiones(list(pb), b3, c - 1, "uno")):
            return True
    return False


def parte_2(c, parejas_arriba):
    """Una pareja en W_{c-1} y parejas_arriba parejas en W_c. Devuelve (casos, sin cadena, ejemplo)."""
    casos = sin_cadena = 0
    ejemplo = None
    arriba = [m for m in emparejamientos(range(c)) if len(m) == parejas_arriba]
    for m1 in emparejamientos(range(c - 2)):
        bl1 = bloques(range(c - 2), m1)
        t1 = [tuple(sorted(p + (c - 2,))) for p in m1]
        for m2 in emparejamientos(range(c - 1)):
            if len(m2) != 1:
                continue
            t2 = [tuple(sorted(p + (c - 1,))) for p in m2]
            for m3 in arriba:
                ternas = t1 + t2 + [tuple(sorted(p + (c,))) for p in m3]
                if any(len(set(a) & set(b)) > 1 for a, b in itertools.combinations(ternas, 2)):
                    continue
                for disp in itertools.permutations(bl1):
                    casos += 1
                    if not hay_cadena(c, disp, m2, m3):
                        sin_cadena += 1
                        if ejemplo is None and not m1:
                            ejemplo = (m2, m3, disp)
    return casos, sin_cadena, ejemplo


ESPERADO_2 = {(6, 3): 92, (7, 3): 1620, (6, 2): 0, (7, 2): 0}


def main():
    t0 = time.time()
    tope = int(sys.argv[1]) if len(sys.argv) > 1 else 7
    print("Control del Lema S (dos parejas arriba, palabra del medio sin parejas). Ningún humano revisó este archivo.")
    fallas = 0
    for c in range(4, tope + 1):
        casos = movidos = malas_trans = malas_lugar = sin_e = 0
        con_e = {}
        for m1 in emparejamientos(range(c - 2)):
            bl = bloques(range(c - 2), m1)
            tipos = list(pares_de_parejas_arriba(c, m1))
            for disp in itertools.permutations(bl):
                viejos = un_lado.prefijos(disp)
                for lista in partidas(disp):
                    for p1, p2 in tipos:
                        casos += 1
                        b, x = arma_b(lista, p1, p2, c)
                        movidos += b[-1] != c - 2
                        pb = un_lado.prefijos([(z,) for z in b])
                        if not un_lado.transicion(viejos, pb, c - 2, "uno"):
                            malas_trans += 1
                        if x is not None:
                            liviana = p1 if max(p1) < min(p2) else p2
                            lo, hi = sorted(b.index(z) for z in liviana)
                            if lo < b.index(x) < hi:
                                malas_lugar += 1
                        clave = (tuple(b), p1, p2)
                        if clave not in con_e:
                            be = bloques(range(c), [p1, p2])
                            con_e[clave] = any(True for _ in un_lado.extensiones(pb, be, c - 1, "uno"))
                        sin_e += not con_e[clave]
        fallas += malas_trans + malas_lugar + sin_e
        print("c = %d: %d casos (emparejamiento de W_%d, disposición C, partida, dos parejas de W_%d); con una letra movida: %d; "
              "transiciones C -> B que fallan: %d; x entre u y v en B: %d; B sin continuación: %d."
              % (c, casos, c - 2, c, movidos, malas_trans, malas_lugar, sin_e))
    print("Parte 2. Una pareja en W_{c-1}: disposiciones C sin cadena C -> B -> E (búsqueda exhaustiva).")
    for parejas_arriba in (2, 3):
        for c in (6, 7):
            casos, sin_cadena, ejemplo = parte_2(c, parejas_arriba)
            bien = sin_cadena == ESPERADO_2[(c, parejas_arriba)]
            fallas += not bien
            print("c = %d, %d parejas en W_%d: %d casos; sin cadena: %d (esperado: %d)%s"
                  % (c, parejas_arriba, c, casos, sin_cadena, ESPERADO_2[(c, parejas_arriba)], "" if bien else "  DISTINTO"))
            if ejemplo is not None:
                m2, m3, disp = ejemplo
                print("   ejemplo: W_%d sin parejas; W_%d con %s; W_%d con %s; C = %s"
                      % (c - 2, c - 1, " ".join("{%d,%d}" % p for p in m2), c, " ".join("{%d,%d}" % p for p in m3),
                         " ".join(str(b[0]) for b in disp)))
    print("Fallas: %d." % fallas)
    print("Tiempo: %.0f s" % (time.time() - t0))


if __name__ == "__main__":
    main()
