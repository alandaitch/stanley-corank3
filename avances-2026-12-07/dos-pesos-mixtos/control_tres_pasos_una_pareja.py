#!/usr/bin/env python3
"""Control de TRES_PASOS_UNA_PAREJA.md. Segundo programa: repite en Python las cuentas chicas.

Ningún humano revisó este archivo. Comprueba casos finitos.
La base completa del Teorema T″ está en control_tres_pasos_una_pareja.cpp.

Uso: python3 -B control_tres_pasos_una_pareja.py
Importa control_dos_parejas_medio.py, de esta carpeta: usa su modelo y su búsqueda de continuaciones.

Marco: W_{c-2} tiene una sola pareja, {p, q}, con p < q <= c-3.
Lista ordenada L_S, con S un subconjunto de {0..p-1}: S en orden creciente, el bloque [p q],
y las demás letras de W_{c-2} en orden creciente.
Caso: c, p, q, W_{c-1} y W_c, con a lo sumo dos parejas cada una. Excluido: {p, q} es pareja de W_c.
Letra genérica: z <= c-4, distinta de p y de q, suelta en W_{c-1} y en W_c. Irreducible: sin genéricas.
"""

import itertools
import sys
import time
from collections import Counter

import control_dos_parejas_medio as k

# Cuentas del programa en C++: casos no excluidos y listas ordenadas.
IRREDUCIBLES = {4: (32, 32), 5: (596, 784), 6: (6540, 11708), 7: (40896, 101748),
                8: (148815, 523593), 9: (326205, 1646001)}
TODOS = {4: (32, 32), 5: (660, 880), 6: (8424, 15444), 7: (70760, 183976)}


def lista(S, p, q, c):
    """La lista ordenada L_S."""
    rho = [z for z in range(c - 2) if z not in (p, q) and z not in S]
    return [1 << z for z in sorted(S)] + [(1 << p) | (1 << q)] + [1 << z for z in rho]


def conjunto_de(D, p):
    """S(D): las letras de los bloques de D anteriores al primer bloque con una letra >= p."""
    S = []
    for b in D:
        ls = k.letras_de(b)
        if max(ls) >= p:
            break
        S.extend(ls)
    return tuple(sorted(S))


def palabras(letras, tmax=2):
    return [W for W in k.emparejamientos(letras) if len(W) <= tmax]


def cadena(L, bl1, blE, n, g, cache):
    """Busca B y E con L -> B -> E. Devuelve (B, E) o None."""
    for B in k.continuaciones(L, bl1, n):
        clave = tuple(B)
        if clave not in cache:
            cache[clave] = k.continuacion(B, blE, g)
        if cache[clave] is not None:
            return B, cache[clave]
    return None


def parte_1(ct, cmax=9):
    print("Parte 1. Proposición U′: toda D de W_{c-3} continúa en su lista ordenada. Definición literal.")
    for c in range(4, cmax + 1):
        nD = 0
        for W3 in k.emparejamientos(range(c - 3)):
            for D in itertools.permutations(k.bloques(range(c - 3), W3)):
                D = list(D)
                for p in range(c - 3):
                    S = conjunto_de(D, p)
                    for q in range(p + 1, c - 2):
                        nD += 1
                        L = lista(S, p, q, c)
                        ct.exige(sorted(L) == sorted(k.bloques(range(c - 2), ((p, q),))), "U′: no es disposición")
                        ct.exige(k.transicion(D, L, c - 3), f"U′: c={c} p={p} q={q} D={k.texto(D)} L={k.texto(L)}")
        print(f"   c={c}: {nD} ternas (D, p, q). Toda D continúa en su lista.")
        sys.stdout.flush()


def parte_2(ct, cmax=10):
    print("Parte 2. Proposición Q: quitar una letra de una lista ordenada da una lista ordenada del caso menor.")
    n = 0
    for c in range(5, cmax + 1):
        for p in range(c - 3):
            for q in range(p + 1, c - 2):
                for z in range(c - 3):
                    if z in (p, q):
                        continue
                    p2, q2 = p - (z < p), q - (z < q)
                    for r in range(p + 1):
                        for S in itertools.combinations(range(p), r):
                            n += 1
                            S2 = tuple(s - (z < s) for s in S if s != z)
                            ct.exige(k.renombra(lista(S, p, q, c), z) == lista(S2, p2, q2, c - 1),
                                     f"Q: c={c} p={p} q={q} z={z} S={S}")
    print(f"   {n} ternas (lista, letra), hasta c={cmax}. Ninguna falla.")


def recorre(ct, c, solo_irreducibles, arreglos=False):
    """Recorre los casos. Devuelve las cuentas de casos, listas y listas sin cadena."""
    n, g = c - 2, c - 1
    tot = Counter()
    ej = {}
    W0s = palabras(range(c))
    for W1 in palabras(range(c - 1)):
        en1 = {z for pr in W1 for z in pr}
        if solo_irreducibles and sum(1 for z in range(c - 3) if z not in en1) > 6:
            continue
        bl1 = k.bloques(range(c - 1), W1)
        for W0 in W0s:
            en = en1 | {z for pr in W0 for z in pr}
            faltan = [z for z in range(c - 3) if z not in en]
            if solo_irreducibles and len(faltan) > 2:
                continue
            blE = k.bloques(range(c), W0)
            cache = {}
            for p in range(c - 3):
                for q in range(p + 1, c - 2):
                    if solo_irreducibles and any(z not in (p, q) for z in faltan):
                        continue
                    exc = "excluidos" if (p, q) in W0 else "casos"
                    tot[exc] += 1
                    for r in range(p + 1):
                        for S in (itertools.permutations(range(p), r) if arreglos
                                  else itertools.combinations(range(p), r)):
                            if arreglos:
                                rho = [z for z in range(c - 2) if z not in (p, q) and z not in S]
                                L = [1 << z for z in S] + [(1 << p) | (1 << q)] + [1 << z for z in rho]
                            else:
                                L = lista(S, p, q, c)
                            tot["listas de " + exc] += 1
                            res = cadena(L, bl1, blE, n, g, cache)
                            if res is None:
                                tot["sin cadena en " + exc] += 1
                                tot[("sin cadena", exc, p, len(S))] += 1
                                ej.setdefault(exc, (W1, W0, p, q, k.texto(L)))
                            else:
                                B, E = res
                                ct.exige(k.transicion(L, B, n) and k.transicion(B, E, g),
                                         f"cadena inválida: {k.texto(L)}")
    return tot, ej


def parte_3(ct):
    print("Parte 3. Base del Teorema T″ hasta c=9, con la búsqueda en Python. Compara con el programa en C++.")
    for c in sorted(IRREDUCIBLES):
        t0 = time.time()
        tot, _ = recorre(ct, c, True)
        print(f"   c={c}, casos irreducibles: {tot['casos']} casos y {tot['listas de casos']} listas ordenadas; "
              f"sin cadena: {tot['sin cadena en casos']}; {time.time() - t0:.0f} s")
        ct.exige((tot["casos"], tot["listas de casos"]) == IRREDUCIBLES[c], f"c={c}: cuentas distintas de las de C++")
        ct.exige(tot["sin cadena en casos"] == 0, f"c={c}: hay listas sin cadena")
        sys.stdout.flush()
    for c in sorted(TODOS):
        t0 = time.time()
        tot, _ = recorre(ct, c, False)
        print(f"   c={c}, todos los casos: {tot['casos']} casos y {tot['listas de casos']} listas ordenadas; "
              f"sin cadena: {tot['sin cadena en casos']}; {time.time() - t0:.0f} s")
        ct.exige((tot["casos"], tot["listas de casos"]) == TODOS[c], f"c={c}: cuentas distintas de las de C++")
        ct.exige(tot["sin cadena en casos"] == 0, f"c={c}: hay listas sin cadena")
        sys.stdout.flush()


def tiene_tres_pasos(D, bl2, bl1, blE, c, cacheC, cacheB):
    for C in k.continuaciones(D, bl2, c - 3):
        clave = tuple(C)
        if clave not in cacheC:
            cacheC[clave] = cadena(C, bl1, blE, c - 2, c - 1, cacheB) is not None
        if cacheC[clave]:
            return True
    return False


def parte_4(ct):
    print("Parte 4. Límites.")
    # (a) Casos excluidos: {p, q} es pareja de W_c. Hay listas ordenadas sin cadena con c = 7.
    c = 7
    tot, ej = recorre(ct, c, False)
    print(f"   (a) c=7, casos excluidos: {tot['excluidos']} casos y {tot['listas de excluidos']} listas ordenadas; "
          f"sin cadena: {tot['sin cadena en excluidos']}.")
    ct.exige(tot["sin cadena en excluidos"] == 2, "(a) se esperaban 2 listas sin cadena")
    W1, W0, p, q, L = ej["excluidos"]
    print(f"       Ejemplo: W_5 = {{{p},{q}}}, W_6 = {k.texto(k.bloques([], W1))}, W_7 = {k.texto(k.bloques([], W0))}, "
          f"lista {L}.")
    bl2 = k.bloques(range(c - 2), ((p, q),))
    bl1, blE = k.bloques(range(c - 1), W1), k.bloques(range(c), W0)
    Lm = lista((), p, q, c)
    bruta = any(k.transicion(Lm, list(B), c - 2) and k.viva_literal(list(B), blE, c - 1)
                for B in itertools.permutations(bl1))
    ct.exige(not bruta, "(a) la fuerza bruta halla una cadena")
    nD = sin = 0
    cacheC, cacheB = {}, {}
    for W3 in k.emparejamientos(range(c - 3)):
        for D in itertools.permutations(k.bloques(range(c - 3), W3)):
            nD += 1
            sin += not tiene_tres_pasos(list(D), bl2, bl1, blE, c, cacheC, cacheB)
    print(f"       Fuerza bruta: la lista no tiene cadena. Disposiciones D de W_4: {nD}. Sin cadena de tres pasos: {sin}.")
    ct.exige(sin == 0, "(a) hay una D sin cadena de tres pasos")
    # (b) Sin ordenar: S en el orden de D. Hay listas sin cadena con c = 8.
    tot, ej = recorre(ct, 8, True, arreglos=True)
    formas = sorted((key[2], key[3]) for key in tot if isinstance(key, tuple) and key[1] == "casos")
    print(f"   (b) c=8, casos irreducibles, listas con S en cualquier orden: {tot['listas de casos']} listas; "
          f"sin cadena: {tot['sin cadena en casos']}. Pares (p, |S|) de las que fallan: {formas}.")
    W1, W0, p, q, L = ej["casos"]
    print(f"       Ejemplo: W_6 = {{{p},{q}}}, W_7 = {k.texto(k.bloques([], W1))}, "
          f"W_8 = {k.texto(k.bloques([], W0)) or 'sin parejas'}, lista {L}.")
    ct.exige(tot["sin cadena en casos"] > 0, "(b) no hay listas sin cadena")
    # (c) Dos parejas en W_{c-2}: hay disposiciones D sin continuación.
    for c in (6, 7, 8):
        nD = sin = 0
        ej = None
        for W2 in k.emparejamientos(range(c - 2), 2):
            bl2 = k.bloques(range(c - 2), W2)
            for W3 in k.emparejamientos(range(c - 3)):
                for D in itertools.permutations(k.bloques(range(c - 3), W3)):
                    nD += 1
                    if k.continuacion(list(D), bl2, c - 3) is None:
                        sin += 1
                        if ej is None:
                            ej = (W2, k.texto(list(D)), list(D), bl2)
        print(f"   (c) c={c}, W_{c - 2} con dos parejas: {nD} pares (palabra, D); sin continuación: {sin}."
              + (f" Ejemplo: W_{c - 2} = {k.texto(k.bloques([], ej[0]))}, D = {ej[1]}." if ej else ""))
        if ej and c == 6:
            bruta = any(k.transicion(ej[2], list(C), c - 3) for C in itertools.permutations(ej[3]))
            ct.exige(not bruta, "(c) la fuerza bruta halla una continuación")
        sys.stdout.flush()


def parte_5(ct):
    print("Parte 5. Las tres ternas de palabras de c = 11 con una pareja en W_9.")
    c = 11
    n, g = c - 2, c - 1
    for W2, W1, W0 in ((((0, 8),), ((1, 5), (6, 7)), ((1, 2), (3, 4))),
                       (((0, 8),), ((2, 5), (6, 7)), ((1, 2), (3, 4))),
                       (((1, 8),), ((1, 5), (6, 7)), ((1, 2), (3, 4)))):
        p, q = W2[0]
        bl1 = k.bloques(range(c - 1), W1)
        blE = k.bloques(range(c), W0)
        for r in range(p + 1):
            for S in itertools.combinations(range(p), r):
                L = lista(S, p, q, c)
                res = cadena(L, bl1, blE, n, g, {})
                ct.exige(res is not None, f"c=11: sin cadena {k.texto(L)}")
                if res is not None:
                    B, E = res
                    ct.exige(k.transicion(L, B, n) and k.transicion(B, E, g), "c=11: cadena inválida")
                    print(f"   W_9 = {k.texto(k.bloques([], W2))}, W_10 = {k.texto(k.bloques([], W1))}: "
                          f"{k.texto(L)} -> {k.texto(B)} -> {k.texto(E)}")


def main():
    t0 = time.time()
    ct = k.Cuenta()
    for parte in (parte_1, parte_2, parte_3, parte_4, parte_5):
        parte(ct)
        sys.stdout.flush()
    print(f"Tiempo total: {time.time() - t0:.0f} s.")
    print("RESULTADO: sin fallas" if ct.fallas == 0 else f"RESULTADO: {ct.fallas} FALLAS")


if __name__ == "__main__":
    main()
