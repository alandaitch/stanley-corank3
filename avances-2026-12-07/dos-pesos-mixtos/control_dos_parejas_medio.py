#!/usr/bin/env python3
"""Control de DOS_PAREJAS_EN_EL_MEDIO.md.

Ningún humano revisó este archivo. Comprueba casos finitos.
La reducción a núcleos está probada a mano en la nota (§2 y §3). Este control recorre las bases.

Uso: python3 -B control_dos_parejas_medio.py [m_directo]
  m_directo: cantidad máxima de letras de W_{c-1} en la parte 5. Por defecto 8.
La parte 7 lee dos_pasos_fallas.txt y dos_pasos_fallas_c10.txt, de esta carpeta.

Modelo: una palabra es una lista de bloques. Un bloque es una máscara de bits.
La letra z es el bit z. El rótulo es el rango de peso.
"""

import itertools
import sys
import time
from collections import Counter


# ---------------------------------------------------------------- modelo

def leq(x, y):
    """Orden de Gale: para todo umbral, x tiene a lo sumo tantas letras sobre el umbral como y."""
    for t in range(max(x.bit_length(), y.bit_length())):
        if (x >> t).bit_count() > (y >> t).bit_count():
            return False
    return True


def sirve(p, v, g):
    """El prefijo nuevo v sirve al prefijo viejo p. g es la letra nueva."""
    kp, kv = p.bit_count(), v.bit_count()
    if kv == kp:
        return leq(p, v)
    if kv == kp + 1:
        return leq(v, p | (1 << g))
    return False


def prefijos(disp):
    """Prefijos propios y no vacíos de una disposición."""
    res, acc = [], 0
    for b in disp[:-1]:
        acc |= b
        res.append(acc)
    return res


def transicion(D, E, g):
    """Definición literal: cada prefijo de D tiene un servidor entre los prefijos de E."""
    pe = prefijos(E)
    return all(any(sirve(p, v, g) for v in pe) for p in prefijos(D))


def continuacion(D, bl, g):
    """Devuelve una disposición E de los bloques bl con D -> E, o None."""
    return next(continuaciones(D, bl, g), None)


def continuaciones(D, bl, g):
    """Genera las disposiciones E de los bloques bl con D -> E. Búsqueda en profundidad."""
    viejos = prefijos(D)
    tv = [p.bit_count() for p in viejos]
    nv, nb = len(viejos), len(bl)
    tam = [b.bit_count() for b in bl]
    usado = [False] * nb
    orden = []

    def rec(acc, s, q, puestos):
        # q: primer prefijo viejo sin servir. Los viejos están en orden de tamaño.
        if puestos == nb:
            if q == nv:
                yield list(orden)
            return
        for j in range(nb):
            if usado[j]:
                continue
            v = acc | bl[j]
            s2 = s + tam[j]
            q2, bien = q, True
            while q2 < nv and tv[q2] < s2:      # solo v, por (ii), puede servirlos todavía
                if tv[q2] == s2 - 1 and leq(v, viejos[q2] | (1 << g)):
                    q2 += 1
                else:
                    bien = False
                    break
            if not bien:
                continue
            if q2 < nv and tv[q2] == s2 and puestos + 1 < nb and leq(viejos[q2], v):
                q2 += 1
            usado[j] = True
            orden.append(bl[j])
            yield from rec(v, s2, q2, puestos + 1)
            orden.pop()
            usado[j] = False

    yield from rec(0, 0, 0, 0)


def viva_literal(B, blE, g):
    """Fuerza bruta: prueba todo orden de los bloques de E con la definición literal."""
    return any(transicion(B, list(E), g) for E in itertools.permutations(blE))


def emparejamientos(letras, t=None):
    """Emparejamientos parciales de una lista de letras. Con t, solo los de t parejas."""
    letras = list(letras)
    if t == 0 or not letras:
        if t in (None, 0):
            yield ()
        return
    a, resto = letras[0], letras[1:]
    yield from emparejamientos(resto, t)
    for i, b in enumerate(resto):
        for m in emparejamientos(resto[:i] + resto[i + 1:], None if t is None else t - 1):
            yield ((a, b),) + m


def bloques(letras, pares):
    """Bloques de la palabra con esas letras y esas parejas."""
    en = {z for p in pares for z in p}
    return [(1 << a) | (1 << b) for a, b in pares] + [1 << z for z in letras if z not in en]


def letras_de(mascara):
    return [z for z in range(mascara.bit_length()) if mascara >> z & 1]


def texto(disp):
    out = []
    for b in disp:
        ls = [str(z) for z in letras_de(b)]
        out.append(ls[0] if len(ls) == 1 else "[" + " ".join(ls) + "]")
    return " ".join(out)


def lugares(B):
    return {z: k for k, bl in enumerate(B) for z in letras_de(bl)}


def rodeada(B, x, y, m):
    """Una letra pesada antes de toda letra de I y otra después. I: letras de x a y. Pesada: mayor que y."""
    pos = lugares(B)
    lug_I = [pos[z] for z in range(x, y + 1)]
    lug_H = [pos[z] for z in range(y + 1, m)]
    return any(h < min(lug_I) for h in lug_H) and any(h > max(lug_I) for h in lug_H)


def renombra(B, z):
    """Quita la letra suelta z de B y baja un rótulo las letras mayores."""
    def baja(mask):
        return (mask & ((1 << z) - 1)) | ((mask >> (z + 1)) << z)
    return [baja(b) for b in B if b != 1 << z]


def inserta(B, z, lugar):
    """Sube un rótulo las letras mayores o iguales que z y pone el bloque z en ese lugar."""
    def sube(mask):
        return (mask & ((1 << z) - 1)) | ((mask >> z) << (z + 1))
    B2 = [sube(b) for b in B]
    return B2[:lugar] + [1 << z] + B2[lugar:]


def cimas(m):
    """Cimas separadas con las cuatro letras en B: u < v < x < y <= m-1."""
    return itertools.combinations(range(m), 4)


class Cuenta:
    def __init__(self):
        self.fallas = 0

    def exige(self, cond, mensaje):
        if not cond:
            self.fallas += 1
            if self.fallas <= 10:
                print("      FALLA:", mensaje)


# ---------------------------------------------------------------- partes

def parte_0(ct, mmax=5):
    """La búsqueda coincide con la fuerza bruta de la definición literal."""
    print("Parte 0. Búsqueda contra fuerza bruta con la definición literal.")
    for m in range(2, mmax + 1):
        n = 0
        g = m
        for W in emparejamientos(range(m)):
            blB = bloques(range(m), W)
            for WE in emparejamientos(range(m + 1), 2):
                blE = bloques(range(m + 1), WE)
                for B in itertools.permutations(blB):
                    B = list(B)
                    E = continuacion(B, blE, g)
                    n += 1
                    ct.exige((E is not None) == viva_literal(B, blE, g), f"m={m} {texto(B)} {WE}")
                    if E is not None:
                        ct.exige(transicion(B, E, g), f"cadena inválida m={m} {texto(B)}")
        print(f"   {m} letras en B: {n} pares de B y palabra nueva con dos parejas.")


def parte_1(ct, mmax=6):
    """Hechos 1 y 2: partir una pareja y quitar una letra suelta conservan «muerta»."""
    print("Parte 1. Partir una pareja y quitar una letra suelta conservan «muerta».")
    for m in range(4, mmax + 1):
        g = m
        muertas = partidas = quitadas = 0
        for WE in emparejamientos(range(m + 1), 2):
            blE = bloques(range(m + 1), WE)
            en_cima = {z for p in WE for z in p}
            cache = {}

            def muerta(B, blE_=blE, g_=g, cache_=cache):
                clave = tuple(B)
                if clave not in cache_:
                    cache_[clave] = continuacion(list(B), blE_, g_) is None
                return cache_[clave]

            for W in emparejamientos(range(m)):
                blB = bloques(range(m), W)
                for B in itertools.permutations(blB):
                    B = list(B)
                    if not muerta(B):
                        continue
                    muertas += 1
                    for k, bl in enumerate(B):
                        ls = letras_de(bl)
                        if len(ls) == 2:
                            for a, b in (ls, ls[::-1]):
                                partidas += 1
                                ct.exige(muerta(B[:k] + [1 << a, 1 << b] + B[k + 1:]),
                                         f"partir: m={m} {texto(B)} {WE}")
                        elif ls[0] not in en_cima:
                            z = ls[0]
                            quitadas += 1
                            B2 = renombra(B, z)
                            WE2 = tuple(tuple(w - (w > z) for w in p) for p in WE)
                            vive = continuacion(B2, bloques(range(m), WE2), g - 1) is not None
                            ct.exige(not vive, f"quitar: m={m} {texto(B)} {WE} z={z}")
        print(f"   {m} letras en B: {muertas} pares muertos; {partidas} partidas; {quitadas} letras quitadas.")


def base(ct, nombre, t, condicion, pide_rodeada, pesadas_sueltas, mmin, mmax):
    """Recorre los núcleos de una familia. Toda B del núcleo tiene que ser viva."""
    casos = Counter()
    disp = Counter()
    tot_casos = tot_disp = 0
    for m in range(mmin, mmax + 1):
        g = m
        for cima in cimas(m):
            u, v, x, y = cima
            blE = bloques(range(m + 1), ((u, v), (x, y)))
            for W in emparejamientos(range(m), t):
                en = {z for p in W for z in p}
                sueltas = [z for z in range(m) if z not in en and z not in cima]
                if any(z < y for z in sueltas):
                    continue                      # una letra suelta no pesada fuera de la cima se quita
                if len(sueltas) != pesadas_sueltas:
                    continue
                if not all(condicion(p, cima) for p in W):
                    continue
                casos[m] += 1
                blB = bloques(range(m), W)
                for B in itertools.permutations(blB):
                    B = list(B)
                    if pide_rodeada and not rodeada(B, x, y, m):
                        continue
                    disp[m] += 1
                    E = continuacion(B, blE, g)
                    ct.exige(E is not None, f"{nombre}: muerta m={m} cima={cima} W={W} B={texto(B)}")
                    if E is not None:
                        ct.exige(transicion(B, E, g), f"{nombre}: cadena inválida {texto(B)} -> {texto(E)}")
    for m in sorted(casos):
        print(f"   {m} letras en B: {casos[m]} núcleos; {disp[m]} disposiciones. Todas vivas.")
        tot_casos += casos[m]
        tot_disp += disp[m]
    print(f"   Total: {tot_casos} núcleos y {tot_disp} disposiciones.")


def liviana(p, cima):
    return max(p) < cima[2]


def con_pesada(p, cima):
    return max(p) > cima[3]


def parte_2(ct):
    print("Parte 2. Base de la Proposición L: una pareja liviana y dos letras pesadas sueltas. B rodeada.")
    base(ct, "L", 1, liviana, True, 2, 6, 8)


def cualquiera(p, cima):
    return True


def parte_3(ct):
    print("Parte 3. Base de la Proposición M: tres parejas cualesquiera, caso L. Toda B.")
    base(ct, "M", 3, cualquiera, False, 0, 6, 10)


def fuera_de_las_puntas(B, u, y):
    """Alguna letra suelta z con u <= z <= y está antes del primer bloque pareja o después del último."""
    lp = [i for i, b in enumerate(B) if b.bit_count() == 2]
    return any(u <= b.bit_length() - 1 <= y
               for i, b in enumerate(B) if i < lp[0] or i > lp[-1])


def nucleo_de(B, cima):
    """Quita de B toda letra suelta que no es de la cima. No cambia los rótulos."""
    return [b for b in B if b.bit_count() == 2 or (b.bit_length() - 1) in cima]


def forma_muerta(B, cima):
    """Puntos 2, 3 y 4 de la Proposición N, más «las parejas en las puntas», en un núcleo.

    B tiene exactamente dos parejas, cada una con una letra pesada. Toda letra suelta es de la cima.
    """
    u, v, x, y = cima
    if B[0].bit_count() != 2 or B[-1].bit_count() != 2:
        return False                                   # las parejas son el primer bloque y el último
    pos = lugares(B)
    ult = len(B) - 1
    if pos[x] in (0, ult) or pos[y] in (0, ult):
        return False                                   # x e y son sueltas
    if abs(pos[x] - pos[y]) != 1:
        return False                                   # punto 2: x e y son vecinas
    xy = min(pos[x], pos[y])
    if (pos[u] < xy) == (pos[v] < xy):
        return False                                   # punto 3: u y v en lados distintos
    for i in (0, ult):
        for w in letras_de(B[i]):
            if w > y or w in (u, v):
                continue
            if w > x:
                return False                           # punto 4: ninguna letra entre x e y
            if ((pos[u] < xy) == (i == 0)) and u < w < v:
                return False                           # punto 4: la pareja del lado de u
    return True


def parte_4(ct):
    """Base de la Proposición N."""
    print("Parte 4. Base de la Proposición N: dos parejas con letra pesada.")
    # (i) Núcleos: toda letra suelta es de la cima. Una disposición es muerta si y solo si tiene la forma.
    nn = nd = nm = 0
    for m in range(6, 9):
        g = m
        for cima in cimas(m):
            u, v, x, y = cima
            blE = bloques(range(m + 1), ((u, v), (x, y)))
            for W in emparejamientos(range(m), 2):
                en = {z for p in W for z in p}
                if not all(con_pesada(p, cima) for p in W):
                    continue
                if any(z not in en and z not in cima for z in range(m)):
                    continue
                nn += 1
                for B in itertools.permutations(bloques(range(m), W)):
                    B = list(B)
                    nd += 1
                    E = continuacion(B, blE, g)
                    nm += E is None
                    ct.exige((E is None) == forma_muerta(B, cima),
                             f"N: la forma no coincide: m={m} cima={cima} B={texto(B)}")
                    if E is not None:
                        ct.exige(transicion(B, E, g), f"N: cadena inválida {texto(B)} -> {texto(E)}")
    print(f"   (i) Núcleos: {nn}; disposiciones: {nd}; muertas: {nm}. "
          "Una disposición es muerta si y solo si tiene la forma de los puntos 2, 3 y 4.")
    print("   (ii) Núcleos con a lo sumo una letra suelta más, entre u e y. "
          "B con una letra suelta de u a y fuera de las puntas.")
    casos = Counter()
    disp = Counter()
    for m in range(6, 10):
        g = m
        for cima in cimas(m):
            u, v, x, y = cima
            blE = bloques(range(m + 1), ((u, v), (x, y)))
            for W in emparejamientos(range(m), 2):
                en = {z for p in W for z in p}
                if not all(con_pesada(p, cima) for p in W):
                    continue
                sueltas = [z for z in range(m) if z not in en and z not in cima]
                if len(sueltas) > 1 or any(not (u < z < y) for z in sueltas):
                    continue
                casos[m] += 1
                for B in itertools.permutations(bloques(range(m), W)):
                    B = list(B)
                    if not fuera_de_las_puntas(B, u, y):
                        continue
                    disp[m] += 1
                    E = continuacion(B, blE, g)
                    ct.exige(E is not None, f"N: muerta m={m} cima={cima} W={W} B={texto(B)}")
                    if E is not None:
                        ct.exige(transicion(B, E, g), f"N: cadena inválida {texto(B)} -> {texto(E)}")
    for m in sorted(casos):
        print(f"       {m} letras en B: {casos[m]} casos; {disp[m]} disposiciones. Todas vivas.")
    print(f"       Total: {sum(casos.values())} casos y {sum(disp.values())} disposiciones.")


def parte_5(ct, mmax):
    """Las tres proposiciones sin reducción: toda palabra, con letras quitables y con otras parejas."""
    print(f"Parte 5. Comprobación directa, sin reducción, hasta {mmax} letras en B.")
    for m in range(6, mmax + 1):
        g = m
        nL = nM = nN = nF = nFm = 0
        for cima in cimas(m):
            u, v, x, y = cima
            blE = bloques(range(m + 1), ((u, v), (x, y)))
            for W in emparejamientos(range(m)):
                if not W:
                    continue
                hay_liviana = any(liviana(p, cima) for p in W)
                tres = len(W) >= 3
                dos_pesadas = len(W) == 2 and all(con_pesada(p, cima) for p in W)
                if not hay_liviana and not tres and not dos_pesadas:
                    continue
                blB = bloques(range(m), W)
                for B in itertools.permutations(blB):
                    B = list(B)
                    if tres:
                        nM += 1
                    elif dos_pesadas:
                        if not fuera_de_las_puntas(B, u, y):
                            # puntos 2, 3 y 4: si B es muerta, su núcleo tiene la forma
                            nF += 1
                            if continuacion(B, blE, g) is None:
                                nFm += 1
                                ct.exige(forma_muerta(nucleo_de(B, cima), cima),
                                         f"directa: muerta sin la forma m={m} cima={cima} B={texto(B)}")
                            continue
                        nN += 1
                    elif rodeada(B, x, y, m):
                        nL += 1
                    else:
                        continue
                    E = continuacion(B, blE, g)
                    ct.exige(E is not None, f"directa: muerta m={m} cima={cima} W={W} B={texto(B)}")
                    if E is not None:
                        ct.exige(transicion(B, E, g), f"directa: cadena inválida {texto(B)}")
        print(f"   {m} letras en B: {nM} disposiciones con tres parejas o más; "
              f"{nL} rodeadas con una pareja liviana; {nN} con dos parejas con letra pesada "
              f"y una letra de u a y fuera de las puntas. Todas vivas.")
        print(f"       Otras {nF} con dos parejas con letra pesada: {nFm} muertas, todas con la forma.")
        sys.stdout.flush()


def parte_6(ct):
    """Límites: las hipótesis hacen falta."""
    print("Parte 6. Límites.")
    # (a) Dos parejas con letra pesada: hay muertas. Por tipo de pareja.
    tipos = Counter()
    ejemplos = {}
    for m in range(6, 9):
        g = m
        for cima in cimas(m):
            u, v, x, y = cima
            blE = bloques(range(m + 1), ((u, v), (x, y)))
            for W in emparejamientos(range(m), 2):
                en = {z for p in W for z in p}
                if not all(con_pesada(p, cima) for p in W):
                    continue
                if any(z not in en and z not in cima for z in range(m)):
                    continue
                nombres = []
                for p in W:
                    otra = min(p)
                    nombres.append("uH" if otra in (u, v) else "HH" if otra > y else
                                   "IH" if otra >= x else "wH")
                tipo = "+".join(sorted(nombres))
                for B in itertools.permutations(bloques(range(m), W)):
                    B = list(B)
                    if continuacion(B, blE, g) is None:
                        ct.exige(not viva_literal(B, blE, g) if m <= 7 else True, "muerta falsa")
                        ct.exige(B[0].bit_count() == 2 and B[-1].bit_count() == 2,
                                 f"(a) las parejas no están en las puntas: {texto(B)}")
                        tipos[tipo] += 1
                        ejemplos.setdefault(tipo, (cima, texto(B)))
    print(f"   (a) Núcleos con dos parejas con letra pesada: {sum(tipos.values())} disposiciones muertas. "
          "En todas, las dos parejas son el primer bloque y el último. Por tipo:")
    for tipo in sorted(tipos):
        cima, B = ejemplos[tipo]
        print(f"       {tipo}: {tipos[tipo]}; ejemplo: cima {{{cima[0]},{cima[1]}}} {{{cima[2]},{cima[3]}}}, B = {B}")
    ct.exige(sum(tipos.values()) > 0, "no hay muertas con dos parejas")
    # (b) Una pareja liviana sin pedir «rodeada»: hay muertas.
    n = 0
    ej = None
    for m in range(4, 8):
        g = m
        for WE in emparejamientos(range(m + 1), 2):
            (a1, b1), (a2, b2) = WE
            if not (b1 < a2):
                continue
            u, v, x, y = a1, b1, a2, b2
            blE = bloques(range(m + 1), WE)
            for W in emparejamientos(range(m), 1):
                if not liviana(W[0], (u, v, x, y)):
                    continue
                for B in itertools.permutations(bloques(range(m), W)):
                    B = list(B)
                    if continuacion(B, blE, g) is None:
                        n += 1
                        if ej is None:
                            ct.exige(not viva_literal(B, blE, g), "muerta falsa (b)")
                            ej = (WE, texto(B))
    print(f"   (b) Una pareja liviana, sin pedir «rodeada», hasta 7 letras: {n} disposiciones muertas. "
          f"Ejemplo: cima {{{ej[0][0][0]},{ej[0][0][1]}}} {{{ej[0][1][0]},{ej[0][1][1]}}}, B = {ej[1]}")
    ct.exige(n > 0, "no hay muertas con pareja liviana")
    # (c) Caso G con tres parejas: hay muertas. Núcleos con 9 letras en B e y = g.
    m = 9
    g = m
    n = 0
    ej = None
    formas = Counter()
    for u, v, x in itertools.combinations(range(m), 3):
        blE = bloques(range(m + 1), ((u, v), (x, g)))
        resto = [z for z in range(m) if z not in (u, v, x)]
        for W in emparejamientos(resto, 3):
            for B in itertools.permutations(bloques(range(m), W)):
                B = list(B)
                if continuacion(B, blE, g) is None:
                    n += 1
                    formas[all(max(p) < x for p in W)] += 1
                    if ej is None:
                        ej = ((u, v, x), B)
    print(f"   (c) Caso G, núcleos con tres parejas y 9 letras: {n} disposiciones muertas. "
          f"Con las tres parejas livianas: {formas[True]}.")
    (u, v, x), B = ej
    blE = bloques(range(m + 1), ((u, v), (x, g)))
    ct.exige(not viva_literal(B, blE, g), "(c) el ejemplo no es muerto")
    print(f"       Ejemplo: cima {{{u},{v}}} {{{x},{g}}}, B = {texto(B)}. Revisado por fuerza bruta.")
    ct.exige(n > 0, "(c) no hay muertas")
    # (d) Insertar una letra no conserva «muerta». Quitar una letra no conserva «viva».
    m = 6
    cima = (0, 1, 2, 3)
    B0 = [0b010001, 1 << 2, 1 << 3, 0b100010]            # [0 4] 2 3 [1 5]
    ct.exige(not viva_literal(B0, bloques(range(m + 1), ((0, 1), (2, 3))), m), "(d) B0 no es muerta")
    vivas = 0
    ej = None
    for z in range(m + 1):
        cima2 = tuple(w + (w >= z) for w in cima)
        blE = bloques(range(m + 2), (cima2[:2], cima2[2:]))
        for lugar in range(len(B0) + 1):
            B = inserta(B0, z, lugar)
            ct.exige(renombra(B, z) == B0, "(d) insertar y quitar no coinciden")
            E = continuacion(B, blE, m + 1)
            if E is not None:
                ct.exige(transicion(B, E, m + 1), "(d) cadena inválida")
                vivas += 1
                if ej is None:
                    ej = (cima2, texto(B), texto(E))
    print(f"   (d) B = {texto(B0)} es muerta con la cima {{0,1}} {{2,3}}. "
          f"De 35 inserciones de una letra, {vivas} dan una disposición viva.")
    if ej:
        print(f"       Ejemplo: cima {ej[0]}, B = {ej[1]} sigue en E = {ej[2]}")
    ct.exige(vivas > 0, "(d) ninguna inserción da una viva")


def parte_7(ct, archivos=("dos_pasos_fallas.txt", "dos_pasos_fallas_c10.txt"), c_muerta=9):
    """Teorema B en las listas publicadas de fallas de dos pasos (sistemas de ternas)."""
    print("Parte 7. Teorema B en las fallas publicadas de Once puntos.")
    import os
    aqui = os.path.dirname(os.path.abspath(__file__))
    por_c = Counter()
    conts = Counter()
    for nombre in archivos:
        ruta = os.path.join(aqui, nombre)
        if not os.path.exists(ruta):
            print(f"   Falta {nombre}: no se revisa.")
            continue
        for linea in open(ruta, encoding="utf-8"):
            if "c=" not in linea or "C (prefijos)" not in linea:
                continue
            campos = linea[linea.index("c="):].split("|")
            c = int(campos[0].split()[0][2:])
            pares = []
            for campo in campos[:3]:
                texto_pares = campo.split(":")[1].split()
                pares.append(tuple((int(s[0], 16), int(s[1], 16)) for s in texto_pares))
            m1, m2, m3 = pares
            pref = [int(s, 16) for s in campos[3].split(":")[1].split()]
            C = [pref[0]] + [pref[i] ^ pref[i - 1] for i in range(1, len(pref))]
            n, g = c - 2, c - 1
            ct.exige(sorted(C) == sorted(bloques(range(c - 2), m1)), f"C no es de W_(c-2): {linea.strip()}")
            cima = sorted(z for p in m3 for z in p)
            u, v, x, y = cima
            ct.exige(len(m3) == 2 and {(u, v), (x, y)} == set(m3), f"cima no separada: {linea.strip()}")
            ct.exige(len(m2) <= 2 and all(max(p) > y for p in m2), f"Teorema B, puntos 1 y 2: {linea.strip()}")
            blE = bloques(range(c), m3)
            hay = False
            for B in continuaciones(C, bloques(range(c - 1), m2), n):
                hay = True
                conts[c] += 1
                ct.exige(transicion(C, B, n), f"continuación inválida: {linea.strip()}")
                ct.exige(not fuera_de_las_puntas(B, u, y), f"Teorema B, punto 3: {texto(B)}")
                ct.exige(len(m2) != 2 or forma_muerta(nucleo_de(B, tuple(cima)), tuple(cima)),
                         f"Teorema B, punto 3, forma: {texto(B)}")
                if c <= c_muerta:
                    ct.exige(continuacion(B, blE, g) is None, f"continuación viva: {texto(B)}")
            ct.exige(hay, f"C sin continuación: {linea.strip()}")
            por_c[c] += 1
    for c in sorted(por_c):
        print(f"   c={c}: {por_c[c]} fallas; {conts[c]} continuaciones. "
              f"A lo sumo dos parejas en W_(c-1), con letra pesada. Toda continuación tiene la forma."
              + (" Toda continuación es muerta." if c <= c_muerta else ""))


def main():
    m_directo = int(sys.argv[1]) if len(sys.argv) > 1 else 8
    t0 = time.time()
    ct = Cuenta()
    parte_0(ct)
    sys.stdout.flush()
    parte_1(ct)
    sys.stdout.flush()
    parte_2(ct)
    sys.stdout.flush()
    parte_3(ct)
    sys.stdout.flush()
    parte_4(ct)
    sys.stdout.flush()
    parte_5(ct, m_directo)
    parte_6(ct)
    sys.stdout.flush()
    parte_7(ct)
    print(f"Tiempo total: {time.time() - t0:.0f} s.")
    print("RESULTADO: sin fallas" if ct.fallas == 0 else f"RESULTADO: {ct.fallas} FALLAS")


if __name__ == "__main__":
    main()
