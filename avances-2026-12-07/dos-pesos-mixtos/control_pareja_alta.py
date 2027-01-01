#!/usr/bin/env python3
"""Control de DOS_PASOS_PAREJA_ALTA.md: Lema I, Lema E, Proposición K y Teorema A.
Ningún humano revisó este archivo. Comprueba casos. Las pruebas están en la nota.

Uso: python3 -B control_pareja_alta.py [c_máximo] [c_máximo de la parte 2]     (por defecto 7 y 8)
Pide Python 3.10 o posterior. No importa otros controles.

Modelo: orden por peso puro y pila de un lado. La palabra W_m tiene las letras 0..m-1 y un
emparejamiento parcial. Una disposición es un orden de sus bloques. Los conjuntos son máscaras de bits.
C es una disposición de W_{c-2}, B una de W_{c-1} y E una de W_c. Letras nuevas: n = c-2 y g = c-1.
W_c tiene exactamente dos parejas separadas: {u, v} liviana y {x, y} pesada, con u, v < x < y.
Caso G: y = g. Caso L: y <= n. Hipótesis (H): en el caso G, x es suelta en W_{c-1}; en el caso L,
{x, y} no es pareja de W_{c-1}. «B viva» = B tiene continuación en W_c. «B muerta» = no la tiene.

Parte 0. La búsqueda de continuaciones da lo mismo que la definición literal de transición.
Parte 1. Lema I. Recorre toda transición C -> B, con todo emparejamiento en las dos palabras.
   Aplica cada intercambio que el lema permite, en los dos sentidos, y comprueba C -> B'.
Parte 2. Lema E. Recorre toda B en la excepción del Lema P, con toda cima que cumple (H).
   Comprueba: hay construcción si y solo si B no cumple E1, E2 y E3. Arma la E de cada
   construcción y comprueba B -> E con la definición literal. Cuenta las B con la estructura.
Parte 3. Proposición K y Teorema A. Recorre toda C, toda continuación B muerta y toda cima con (H).
   Si una letra del intervalo está antes o después de todas las pesadas, corre el proceso de la
   prueba: cada paso tiene que ser un intercambio permitido, dar una continuación de C y
   terminar en una B viva. Con y >= c-3 eso tiene que pasar siempre. Cuenta además las B
   «rodeadas» y las fallas de dos pasos (C con continuación y sin continuación viva).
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
    """Prefijos propios y no vacíos de una disposición (lista de bloques)."""
    res, acc = [], 0
    for b in disp[:-1]:
        acc |= b
        res.append(acc)
    return res


def transicion(D, E, g):
    """Definición literal: cada prefijo de D tiene un servidor entre los prefijos de E."""
    pe = prefijos(E)
    return all(any(sirve(p, v, g) for v in pe) for p in prefijos(D))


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


def tiene_continuacion(D, bl, g):
    return any(True for _ in continuaciones(D, bl, g))


def emparejamientos(letras):
    """Todos los emparejamientos parciales de una lista de letras."""
    letras = list(letras)
    if not letras:
        yield ()
        return
    a, resto = letras[0], letras[1:]
    for m in emparejamientos(resto):
        yield m
    for i, b in enumerate(resto):
        for m in emparejamientos(resto[:i] + resto[i + 1:]):
            yield ((a, b),) + m


def bloques(m, pares):
    """Bloques de la palabra con letras 0..m-1 y esas parejas."""
    en = set()
    res = []
    for a, b in pares:
        res.append((1 << a) | (1 << b))
        en.update((a, b))
    return res + [1 << z for z in range(m) if z not in en]


def letras(mascara):
    return [z for z in range(mascara.bit_length()) if mascara >> z & 1]


def texto(disp):
    out = []
    for b in disp:
        ls = [str(z) for z in letras(b)]
        out.append(ls[0] if len(ls) == 1 else "[" + " ".join(ls) + "]")
    return " ".join(out)


def lugares(B):
    pos = {}
    for k, bl in enumerate(B):
        for z in letras(bl):
            pos[z] = k
    return pos


def comparten_dos(t1, t2):
    return len(set(t1) & set(t2)) >= 2


def ternas(pares, centro):
    return [(a, b, centro) for a, b in pares]


# ---------------------------------------------------------------- Lema I

def intercambios(B, n):
    """Disposiciones B' que da el Lema I desde B, en los dos sentidos.
    Sentido directo: b suelta, el bloque de n no está antes de b, b pesa más que toda letra anterior,
    y la letra más pesada anterior, a, es suelta. B' cambia de lugar a y b.
    La condición sobre n sale de la condición sobre b (revisión, objeción 1). Acá solo corta el recorrido."""
    res = []
    N = 1 << n
    for sentido in (0, 1):
        L = B if sentido == 0 else B[::-1]
        kn = next(k for k, bl in enumerate(L) if bl & N)
        acc = 0
        for k in range(kn + 1):
            bl = L[k]
            if bl.bit_count() == 1 and acc and bl > acc:
                a = 1 << (acc.bit_length() - 1)
                if a in L:
                    j = L.index(a)
                    L2 = list(L)
                    L2[k], L2[j] = L2[j], L2[k]
                    res.append(L2 if sentido == 0 else L2[::-1])
            acc |= bl
    return res


# ---------------------------------------------------------------- Lema E

def socio(B, pos, z):
    bl = B[pos[z]]
    if bl.bit_count() == 1:
        return None
    return [w for w in letras(bl) if w != z][0]


def arma(B, cambio):
    """Arma E desde B. cambio: letra -> lista de bloques que ocupan su lugar.
    Las letras sin cambio quedan en su lugar, como bloques de una letra."""
    E = []
    for bl in B:
        for z in letras(bl):
            if z in cambio:
                E.extend(cambio[z])
            else:
                E.append(1 << z)
    return E


def intenta_G(B, pos, u, v, x, g):
    """Construcciones G6, G7 y G8, sin invertir. Devuelve (nombre, E) o None."""
    l1, l2 = (u, v) if pos[u] < pos[v] else (v, u)
    UV = (1 << u) | (1 << v)
    XG = (1 << x) | (1 << g)
    w = socio(B, pos, l1)
    if w is not None:
        return "G6", arma(B, {l1: [XG], w: [], x: [1 << w], l2: [UV]})
    for k, bl in enumerate(B):
        if bl.bit_count() != 2:
            continue
        a, b = letras(bl)
        if l2 in (a, b):
            continue
        if k < pos[l1]:
            return "G8", arma(B, {a: [XG], b: [], l1: [1 << b], x: [1 << a], l2: [UV]})
        if pos[x] < k < pos[l2] and b > l2:
            return "G7", arma(B, {l1: [UV], x: [1 << a], a: [XG], b: [], l2: [1 << b]})
    return None


def intenta_L(B, pos, u, v, x, y, g):
    """Construcciones L6 a L9, sin invertir. Devuelve (nombre, E) o None."""
    l1, l2 = (u, v) if pos[u] < pos[v] else (v, u)
    h1, h2 = (x, y) if pos[x] < pos[y] else (y, x)
    UV = (1 << u) | (1 << v)
    XY = (1 << x) | (1 << y)
    G = 1 << g
    q = socio(B, pos, h2)
    if q is not None:
        return "L6a", arma(B, {l1: [UV], h1: [1 << q], h2: [XY], q: [], l2: [G]})
    if socio(B, pos, h1) is None:
        for z in range(x + 1, y):
            q = socio(B, pos, z)
            if q is None:
                continue
            k = pos[z]
            if k > pos[h2]:
                return "L6b", arma(B, {l1: [UV], h1: [1 << q], h2: [1 << z], z: [XY], q: [], l2: [G]})
            if pos[h1] < k < pos[h2]:
                return "L6c", arma(B, {l1: [UV], h1: [1 << q], z: [XY], q: [], h2: [1 << z], l2: [G]})
    w = socio(B, pos, l1)
    if w is not None and w < x:
        return "L7", arma(B, {l1: [XY], w: [], h1: [1 << w], h2: [G], l2: [UV]})
    for k, bl in enumerate(B):
        if bl.bit_count() != 2:
            continue
        a, b = letras(bl)
        if b >= x or a in (u, v) or b in (u, v):
            continue
        if k < pos[l1]:
            return "L8", arma(B, {a: [XY], b: [], l1: [1 << b], h1: [1 << a], h2: [G], l2: [UV]})
        if pos[h2] < k < pos[l2] and b > l2:
            return "L9a", arma(B, {l1: [UV], h1: [1 << a], h2: [G], a: [XY], b: [], l2: [1 << b]})
        if pos[h1] < k < pos[h2] and b > l2:
            return "L9b", arma(B, {l1: [UV], h1: [1 << a], a: [XY], b: [], h2: [G], l2: [1 << b]})
    return None


def construccion(B, cima, g):
    """Prueba las construcciones en B y en su inversión. Devuelve (nombre, E) o None."""
    u, v, x, y = cima
    for sentido in (0, 1):
        L = B if sentido == 0 else B[::-1]
        pos = lugares(L)
        r = intenta_G(L, pos, u, v, x, g) if y == g else intenta_L(L, pos, u, v, x, y, g)
        if r is not None:
            return (r[0], r[1]) if sentido == 0 else (r[0] + " inv", r[1][::-1])
    return None


def excepcion(B, pos, cima, n):
    """E0: u y v en bloques distintos y toda letra del intervalo en la zona."""
    u, v, x, y = cima
    lo, hi = min(pos[u], pos[v]), max(pos[u], pos[v])
    return all(lo < pos[z] < hi for z in range(x, min(y, n) + 1))


def estructura(B, pos, cima, n):
    """E1, E2 y E3, escritas de forma directa. Supone E0."""
    u, v, x, y = cima
    l1, l2 = (u, v) if pos[u] < pos[v] else (v, u)
    for z in range(x, min(y, n) + 1):                       # E1
        if B[pos[z]].bit_count() != 1:
            return False
    if y <= n:
        j1, j2 = min(pos[x], pos[y]), max(pos[x], pos[y])
    else:
        j1 = j2 = pos[x]
    for k, bl in enumerate(B):
        if bl.bit_count() != 2:
            continue
        a, b = letras(bl)
        if b > y:                                           # pareja con una letra pesada
            continue
        if not (pos[l1] < k < pos[l2]):                     # E2
            return False
        tope = l1 if k < j1 else (l2 if k > j2 else min(l1, l2))
        if b > tope:                                        # E3
            return False
    return True


def cimas_con_H(c, pares1):
    """Cimas (u, v, x, y) separadas que cumplen (H) con la palabra W_{c-1} de parejas pares1."""
    g, n = c - 1, c - 2
    en = set(z for p in pares1 for z in p)
    conj = set(frozenset(p) for p in pares1)
    res = []
    for u, v, x, y in itertools.combinations(range(c), 4):
        if y == g:
            if x in en:
                continue
        elif frozenset((x, y)) in conj:
            continue
        res.append((u, v, x, y))
    return res


# ---------------------------------------------------------------- Proposición K

def lado(L, cima, n):
    """Letra b de la Proposición K en la lista L: la más pesada antes de todo bloque con letra
    pesada. Devuelve b si b está en el intervalo, y None si no."""
    u, v, x, y = cima
    acc = 0
    for bl in L:
        if bl >> (y + 1):
            break
        acc |= bl
    if not acc:
        return None
    b = acc.bit_length() - 1
    return b if b >= x else None


# ---------------------------------------------------------------- partes

def parte_0(cmax):
    print("Parte 0. Búsqueda de continuaciones contra la definición literal.")
    for c in range(3, cmax + 1):
        n = c - 2
        casos = dif = 0
        for m2 in emparejamientos(range(c - 2)):
            b2 = bloques(c - 2, m2)
            for m1 in emparejamientos(range(c - 1)):
                b1 = bloques(c - 1, m1)
                for C in itertools.permutations(b2):
                    C = list(C)
                    halladas = set(tuple(B) for B in continuaciones(C, b1, n))
                    literales = set(B for B in itertools.permutations(b1) if transicion(C, list(B), n))
                    casos += 1
                    if halladas != literales:
                        dif += 1
        print("   c=%d: %d pares (C, palabra de B). Diferencias: %d." % (c, casos, dif))
        sys.stdout.flush()
        if dif:
            return False
    return True


def parte_1(cmax):
    print("Parte 1. Lema I: intercambios en toda transición C -> B.")
    bien = True
    for c in range(3, cmax + 1):
        n = c - 2
        trans = total = fallas = 0
        for m2 in emparejamientos(range(c - 2)):
            b2 = bloques(c - 2, m2)
            for m1 in emparejamientos(range(c - 1)):
                b1 = bloques(c - 1, m1)
                for C in itertools.permutations(b2):
                    C = list(C)
                    for B in continuaciones(C, b1, n):
                        trans += 1
                        for B2 in intercambios(B, n):
                            total += 1
                            if not transicion(C, B2, n):
                                fallas += 1
                                if fallas <= 3:
                                    print("   FALLA: C = %s, B = %s, B' = %s" % (texto(C), texto(B), texto(B2)))
        print("   c=%d: %d transiciones, %d intercambios. Fallas: %d." % (c, trans, total, fallas))
        sys.stdout.flush()
        bien = bien and fallas == 0
    return bien


def parte_2(cmax, c_busca):
    print("Parte 2. Lema E: construcciones y estructura en toda B de la excepción.")
    bien = True
    for c in range(4, cmax + 1):
        g, n = c - 1, c - 2
        for caso in ("G", "L"):
            cuenta = Counter()
            exc = estr = estr_vivas = dif = fallas = 0
            for m1 in emparejamientos(range(c - 1)):
                b1 = bloques(c - 1, m1)
                cimas = [ci for ci in cimas_con_H(c, m1) if (ci[3] == g) == (caso == "G")]
                if not cimas:
                    continue
                for B in itertools.permutations(b1):
                    B = list(B)
                    pos = lugares(B)
                    for cima in cimas:
                        if not excepcion(B, pos, cima, n):
                            continue
                        exc += 1
                        r = construccion(B, cima, g)
                        e = estructura(B, pos, cima, n)
                        if (r is None) != e:
                            dif += 1
                            if dif <= 3:
                                print("   DIFERENCIA: B = %s, cima %s" % (texto(B), cima))
                        if r is None:
                            estr += 1
                            if c <= c_busca:
                                b3 = bloques(c, [cima[:2], cima[2:]])
                                if tiene_continuacion(B, b3, g):
                                    estr_vivas += 1
                            continue
                        nombre, E = r
                        cuenta[nombre] += 1
                        esperado = sorted(bloques(c, [cima[:2], cima[2:]]))
                        if sorted(E) != esperado or not transicion(B, E, g):
                            fallas += 1
                            if fallas <= 3:
                                print("   FALLA %s: B = %s, cima %s, E = %s" % (nombre, texto(B), cima, texto(E)))
            vivas = (" (%d vivas)" % estr_vivas) if c <= c_busca else ""
            print("   c=%d caso %s: %d en la excepción; %d con construcción; %d con la estructura%s. Diferencias: %d. Fallas: %d."
                  % (c, caso, exc, exc - estr, estr, vivas, dif, fallas))
            print(("      por construcción: %s" % ", ".join("%s %d" % kv for kv in sorted(cuenta.items()))).rstrip())
            sys.stdout.flush()
            bien = bien and dif == 0 and fallas == 0
    return bien


def parte_3(cmax):
    print("Parte 3. Proposición K y Teorema A: de cada B muerta a una viva por intercambios.")
    bien = True
    for c in range(4, cmax + 1):
        g, n = c - 1, c - 2
        N = 1 << n
        pasos = {"G": Counter(), "L": Counter()}
        muertas = Counter()
        rodeadas = Counter()
        fallas = 0
        fallas_dos = Counter()       # fallas de dos pasos por valor de y
        fallas_dos_comp = Counter()  # lo mismo, con las tres palabras de un sistema de ternas
        vivasC = 0
        palabras2 = list(emparejamientos(range(c - 2)))
        for m1 in emparejamientos(range(c - 1)):
            b1 = bloques(c - 1, m1)
            cimas = cimas_con_H(c, m1)
            if not cimas:
                continue
            memo = {}

            def viva(B, cima):
                clave = (tuple(B), cima)
                if clave not in memo:
                    memo[clave] = tiene_continuacion(list(B), bloques(c, [cima[:2], cima[2:]]), g)
                return memo[clave]

            t1 = ternas(m1, c - 1)
            for m2 in palabras2:
                b2 = bloques(c - 2, m2)
                t2 = ternas(m2, c - 2)
                comp12 = not any(comparten_dos(s, t) for s in t1 for t in t2)
                for C in itertools.permutations(b2):
                    C = list(C)
                    Bs = list(continuaciones(C, b1, n))
                    if not Bs:
                        continue
                    vivasC += 1
                    for cima in cimas:
                        u, v, x, y = cima
                        caso = "G" if y == g else "L"
                        alguna_viva = False
                        for B in Bs:
                            if viva(B, cima):
                                alguna_viva = True
                                continue
                            muertas[y] += 1
                            # la B muerta tiene que cumplir E0 a E3
                            pos = lugares(B)
                            if not (excepcion(B, pos, cima, n) and estructura(B, pos, cima, n)):
                                fallas += 1
                                if fallas <= 3:
                                    print("   FALLA de estructura: B = %s, cima %s" % (texto(B), cima))
                                continue
                            hecho = False
                            for sentido in (0, 1):
                                L = B if sentido == 0 else B[::-1]
                                b = lado(L, cima, n)
                                if b is None:
                                    continue
                                hecho = True
                                k = 0
                                while True:
                                    Bact = L if sentido == 0 else L[::-1]
                                    if viva(Bact, cima):
                                        break
                                    kb = L.index(1 << b)
                                    acc = 0
                                    for bl in L[:kb]:
                                        acc |= bl
                                    a = 1 << (acc.bit_length() - 1) if acc else 0
                                    permitido = False
                                    if a and a in L:
                                        L2 = list(L)
                                        ka = L2.index(a)
                                        L2[kb], L2[ka] = L2[ka], L2[kb]
                                        B2 = L2 if sentido == 0 else L2[::-1]
                                        permitido = any(B2 == X for X in intercambios(Bact, n))
                                    if not permitido or not transicion(C, B2, n):
                                        fallas += 1
                                        if fallas <= 3:
                                            print("   FALLA del proceso: C = %s, B = %s, cima %s" % (texto(C), texto(Bact), cima))
                                        break
                                    L = L2
                                    k += 1
                                pasos[caso][k] += 1
                            if not hecho:
                                rodeadas[y] += 1
                                if y >= c - 3:
                                    fallas += 1
                                    if fallas <= 3:
                                        print("   FALLA: B rodeada con y >= c-3: B = %s, cima %s" % (texto(B), cima))
                        if not alguna_viva:
                            fallas_dos[y] += 1
                            t3 = ternas([cima[:2], cima[2:]], c)
                            if comp12 and not any(comparten_dos(s, t) for s in t3 for t in t1 + t2):
                                fallas_dos_comp[y] += 1
                            if y >= c - 3:
                                fallas += 1
                                if fallas <= 3:
                                    print("   FALLA de dos pasos con y >= c-3: C = %s, cima %s" % (texto(C), cima))
        print("   c=%d: %d pares (C, palabra de B) con continuación." % (c, vivasC))
        print("      B muertas por valor de y: %s" % (dict(sorted(muertas.items())) or "ninguna"))
        for caso in ("G", "L"):
            print("      caso %s, procesos por cantidad de intercambios: %s" % (caso, dict(sorted(pasos[caso].items())) or "ninguno"))
        print("      B muertas rodeadas, por valor de y: %s" % (dict(sorted(rodeadas.items())) or "ninguna"))
        print("      fallas de dos pasos, por valor de y: %s; en sistemas de ternas: %s"
              % (dict(sorted(fallas_dos.items())) or "ninguna", dict(sorted(fallas_dos_comp.items())) or "ninguna"))
        print("      Fallas del control: %d." % fallas)
        sys.stdout.flush()
        bien = bien and fallas == 0
    return bien


def main():
    cmax = int(sys.argv[1]) if len(sys.argv) > 1 else 7
    cmax2 = int(sys.argv[2]) if len(sys.argv) > 2 else max(cmax, 8)
    t0 = time.time()
    bien = parte_0(min(cmax, 6))
    bien = parte_1(cmax) and bien
    bien = parte_2(cmax2, min(cmax2, 7)) and bien
    bien = parte_3(cmax) and bien
    print("Tiempo total: %.0f s." % (time.time() - t0))
    print("RESULTADO: %s" % ("sin fallas" if bien else "HAY FALLAS"))
    return 0 if bien else 1


if __name__ == "__main__":
    sys.exit(main())
