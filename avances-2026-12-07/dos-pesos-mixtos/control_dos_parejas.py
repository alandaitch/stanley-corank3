#!/usr/bin/env python3
"""Control de ONCE_PUNTOS_POR_CAPAS.md, §7: Lema P (dos parejas en la palabra de arriba, un paso).
Ningún humano revisó este archivo. Comprueba casos. La prueba del lema está en la nota.

Uso: python3 -B control_dos_parejas.py [m_máximo]        (por defecto 6)

Modelo: orden por peso puro y pila de un lado. La palabra de abajo tiene las letras 0..m-1.
La palabra de arriba tiene además la letra g = m, y exactamente dos parejas.
Dos parejas están «separadas» si las dos letras de una son más livianas que las dos de la otra.

Parte 1. Arma la disposición E de la prueba del Lema P y comprueba la transición con las
   funciones de control_dominancia_un_lado.py. Recorre toda disposición B de toda palabra de
   abajo (todo emparejamiento), todo par de parejas compatible y toda forma de partir B.
   Con parejas no separadas la construcción tiene que existir siempre.
Parte 2. Con parejas separadas y B sin parejas, busca E de forma exhaustiva donde la prueba no
   construye. Sea {x, y} la pareja pesada. Comprueba el punto 2 del lema: si alguna letra z de B
   con x <= z <= y no está estrictamente entre las dos letras de la pareja liviana, hay E.
   Cuenta además los casos con E donde todas esas letras están entre las dos: la recíproca es falsa.
Parte 3. Lo mismo con B con parejas, solo como cuenta de las B sin ninguna E.
Parte 4. Consecuencias 1 y 4 en sistemas de ternas: todos los de 5 a 7 puntos y una muestra al azar
   de 8 y 9 puntos. Para cada punto f en exactamente dos ternas, de parejas no separadas: el orden
   por peso con último punto f admite pila si y solo si el orden puro de los demás puntos la admite.
   Con f = el punto más pesado es la consecuencia 1.
"""
import random
import itertools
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


def separadas(p, q):
    return max(p) < min(q) or max(q) < min(p)


def arma(partida, poner, quitar):
    """partida: letras de B, una por lugar. poner: lista de (lugar, bloque). Devuelve la lista de bloques de E."""
    res = []
    for i, z in enumerate(partida):
        if z not in quitar:
            res.append((z,))
        for lugar, bloque in poner:
            if lugar == i:
                res.append(bloque)
    return res


def construye_extra(partida, p1, p2, g):
    """Casos G5 y L5: parejas separadas, la pesada entre las letras de la liviana, y una letra
    suelta z con peso entre x e y puesta después de la pareja liviana. None si no hay tal z."""
    pos = {z: i for i, z in enumerate(partida)}
    liviana, pesada = (p1, p2) if max(p1) < min(p2) else (p2, p1)
    u, v = sorted(liviana, key=lambda z: pos[z])
    x, y = min(pesada), max(pesada)
    for z in partida:
        if z in p1 or z in p2 or not (x < z < y) or pos[z] < pos[v]:
            continue
        if y == g:                                    # G5: orden u, x, v, z
            poner = [(pos[u], (u, v)), (pos[x], (z,)), (pos[z], (x, g))]
            return arma(partida, poner, {u, v, x, z})
        h1, h2 = sorted(pesada, key=lambda w: pos[w])  # L5: orden u, h1, h2, v, z
        poner = [(pos[u], (u, v)), (pos[h1], (z,)), (pos[h2], (g,)), (pos[z], (x, y))]
        return arma(partida, poner, {u, v, x, y, z})
    return None


def construye(partida, p1, p2, g):
    """La disposición E de la prueba del Lema P, o None en el caso sin construcción."""
    e = construye_base(partida, p1, p2, g)
    if e is None and separadas(p1, p2):
        e = construye_extra(partida, p1, p2, g)
        if e is None:                                 # z antes de la pareja liviana: se invierte todo
            e = construye_extra(partida[::-1], p1, p2, g)
            if e is not None:
                e = e[::-1]
    return e


def construye_base(partida, p1, p2, g):
    """Casos G1 a G4 y L1 a L4."""
    pos = {z: i for i, z in enumerate(partida)}
    for p, q in ((p1, p2), (p2, p1)):
        if g in q:                                    # caso G: la pareja {x, g}
            x = q[0] if q[1] == g else q[1]
            u, v = sorted(p, key=lambda z: pos[z])
            if pos[x] < pos[u]:                       # G1
                poner = [(pos[x], (x, g)), (pos[v], (u, v))]
            elif pos[x] > pos[v]:                     # G2
                poner = [(pos[u], (u, v)), (pos[x], (x, g))]
            elif x < v:                               # G3
                poner = [(pos[u], (u, v)), (pos[v], (x, g))]
            elif x < u:                               # G4
                poner = [(pos[u], (x, g)), (pos[v], (u, v))]
            else:
                return None
            return arma(partida, poner, {x, u, v})
    cuatro = sorted(p1 + p2, key=lambda z: pos[z])    # caso L: g suelta
    u = cuatro[0]
    primera, segunda = (p1, p2) if u in p1 else (p2, p1)
    v = primera[0] if primera[1] == u else primera[1]
    u2, v2 = sorted(segunda, key=lambda z: pos[z])
    if pos[v] < pos[u2]:                              # L1: separadas en B
        poner = [(pos[u], (u, v)), (pos[u2], (u2, v2)), (pos[v2], (g,))]
    elif pos[v] < pos[v2]:                            # L2: cruzadas en B
        poner = [(pos[u], (u, v)), (pos[v2], (u2, v2)), (pos[v] if u2 < v else pos[u2], (g,))]
    elif min(u2, v2) < u:                             # L3: encajadas en B
        poner = [(pos[u], (u2, v2)), (pos[v], (u, v)), (pos[v2] if u < v2 else pos[u2], (g,))]
    elif min(u2, v2) < v:                             # L4: encajadas en B
        poner = [(pos[u], (u, v)), (pos[v], (u2, v2)), (pos[v2] if u2 < v else pos[u2], (g,))]
    else:
        return None
    return arma(partida, poner, set(p1 + p2))


def partidas(disposicion):
    """Todas las formas de partir una disposición: cada pareja en sus dos órdenes."""
    opciones = [[b] if len(b) == 1 else [b, b[::-1]] for b in disposicion]
    for eleccion in itertools.product(*opciones):
        yield [z for b in eleccion for z in b]


def pares_de_parejas(m, m2):
    """Pares de parejas de la palabra de arriba (letras 0..m), compatibles con el emparejamiento m2 de abajo."""
    g = m
    en_pareja = {z for p in m2 for z in p}
    abajo = {tuple(sorted(p)) for p in m2}
    for p1 in itertools.combinations(range(m + 1), 2):
        for p2 in itertools.combinations(range(m + 1), 2):
            if p1 >= p2 or set(p1) & set(p2):
                continue
            if p1 in abajo or p2 in abajo:
                continue
            if any(g in p and (p[0] if p[1] == g else p[1]) in en_pareja for p in (p1, p2)):
                continue
            yield p1, p2


def todas_entre(disposicion, p1, p2, g):
    """Parejas separadas. ¿Toda letra z de B con x <= z <= y cae en un bloque estrictamente
    entre los bloques de las dos letras de la pareja liviana?"""
    liviana, pesada = (p1, p2) if max(p1) < min(p2) else (p2, p1)
    lugar = {z: i for i, b in enumerate(disposicion) for z in b}
    lo, hi = sorted(lugar[z] for z in liviana)
    return all(lo < lugar[z] < hi for z in range(min(pesada), max(pesada) + 1) if z != g)


def parte_4(n, sistemas):
    """Devuelve (puntos f mirados, con pila, discrepancias)."""
    mirados = con_pila = mal = 0
    for rectas in sistemas:
        for f in range(n):
            por_f = [r for r in rectas if f in r]
            if len(por_f) != 2:
                continue
            p1, p2 = (tuple(x for x in r if x != f) for r in por_f)
            if separadas(p1, p2):
                continue
            resto = [r for r in rectas if f not in r]
            abajo = un_lado.admite([x for x in range(n) if x != f], resto, "uno")
            todo = un_lado.admite(un_lado.con_ultimo(n, f), rectas, "uno")
            mirados += 1
            con_pila += todo
            mal += (abajo != todo)
    return mirados, con_pila, mal


def main():
    t0 = time.time()
    tope = int(sys.argv[1]) if len(sys.argv) > 1 else 6
    print("Control del Lema P (dos parejas arriba, un paso). Ningún humano revisó este archivo.")
    fallas = 0
    for m in range(3, tope + 1):
        g = m
        n_no_sep = n_sep = n_sep_con = n_sep_sin = 0
        malas_const = fuera_sin_e = entre_con_e = 0
        sin_e_sueltas = sin_e_bloques = casos_sueltas = casos_bloques = 0
        for m2 in emparejamientos(range(m)):
            bl = bloques(range(m), m2)
            tipos = list(pares_de_parejas(m, m2))
            for disp in itertools.permutations(bl):
                viejos = un_lado.prefijos(disp)
                for p1, p2 in tipos:
                    sep = separadas(p1, p2)
                    alguna = False
                    for partida in partidas(disp):
                        e = construye(partida, p1, p2, g)
                        if e is None:
                            if not sep:
                                malas_const += 1      # la prueba dice que no pasa
                            continue
                        alguna = True
                        if not un_lado.transicion(viejos, un_lado.prefijos(e), g, "uno"):
                            malas_const += 1
                    if not sep:
                        n_no_sep += 1
                        continue
                    n_sep += 1
                    if alguna:
                        n_sep_con += 1
                        continue
                    n_sep_sin += 1
                    # partes 2 y 3: búsqueda exhaustiva donde la prueba no construye
                    be = bloques(range(m + 1), [p1, p2])
                    hay = any(True for _ in un_lado.extensiones(viejos, be, g, "uno"))
                    if m2:
                        casos_bloques += 1
                        sin_e_bloques += not hay
                    else:
                        entre = todas_entre(disp, p1, p2, g)
                        casos_sueltas += 1
                        sin_e_sueltas += not hay
                        fuera_sin_e += (not entre) and (not hay)
                        entre_con_e += entre and hay
        print("m = %d (palabra de arriba con %d letras)." % (m, m + 1))
        print("  Parte 1. Parejas no separadas: %d casos (B, parejas); construcciones que fallan: %d." % (n_no_sep, malas_const))
        print("  Parte 1. Parejas separadas: %d casos; la prueba construye E en %d; no construye en %d." % (n_sep, n_sep_con, n_sep_sin))
        print("  Parte 2. B sin parejas, donde la prueba no construye: %d casos; sin ninguna E: %d." % (casos_sueltas, sin_e_sueltas))
        print("           Con una letra de [x, y] fuera y sin E: %d. Con todas entre y con E: %d." % (fuera_sin_e, entre_con_e))
        print("  Parte 3. B con parejas, donde la prueba no construye: %d casos; sin ninguna E: %d." % (casos_bloques, sin_e_bloques))
        fallas += malas_const + fuera_sin_e
    rng = random.Random(20261220)
    for n in range(5, 10):
        if n <= 7:
            sistemas = list(un_lado.todos_los_sistemas(n))
            texto = "todos los sistemas"
        else:
            sistemas = [un_lado.espacio_azar(n, rng, 3) for _ in range(1500)]
            texto = "muestra al azar"
        mirados, con_pila, mal = parte_4(n, sistemas)
        print("Parte 4. %d puntos, %s (%d): %d pares (sistema, f) con f en dos ternas no separadas; con pila: %d; discrepancias: %d."
              % (n, texto, len(sistemas), mirados, con_pila, mal))
        fallas += mal
    print("Fallas (partes 1, 2 y 4): %d." % fallas)
    print("Tiempo: %.0f s" % (time.time() - t0))


if __name__ == "__main__":
    main()
