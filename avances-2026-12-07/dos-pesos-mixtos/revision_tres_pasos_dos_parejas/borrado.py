# Uso: python3 -B borrado.py [m_max] [m_explora]
#   Revisa el §7 (c) de la nota: borrar una letra suelta sin hilo.
#   Parte 1: el ejemplo C = 0 2 1 3 con la palabra nueva {0,1},{2,4} y z = 3, por fuerza bruta.
#   Parte 2: cuentas con 4 y 5 letras viejas (hasta m_max, por omisión 5), con varias lecturas de «caso».
#            La nota no define «caso» en (c). El programa prueba las lecturas naturales.
#   Parte 3: la exploración citada al final del §7: palabra vieja sin parejas, palabra nueva con dos
#            parejas, disposiciones vivas sin ninguna letra genérica borrable (hasta m_explora, por omisión 6).
# Definiciones: una disposición C es viva si tiene alguna continuación en la palabra nueva.
# z es una letra suelta en C y en la palabra nueva, distinta de la letra nueva g.
# «Pasa» si C es viva y C sin z no tiene continuación en la palabra nueva sin z.
# Solo usa la biblioteca estándar.

import sys
from itertools import permutations
from collections import Counter

from definiciones import (emparejamientos, disposiciones, transicion, viva, continuaciones,
                          cubiertas)


def bajar(disp, z):
    return [tuple(x - 1 if x > z else x for x in b) for b in disp if tuple(b) != (z,)]


def quitar_de_palabra(parejas, z):
    return tuple(tuple(x - 1 if x > z else x for x in p) for p in parejas)


def compatible_un_paso(m, mu, nu):
    """Palabra vieja de m letras (centro m) y nueva de m+1 letras (centro m+1).
    Las ternas {x,y,m} y {x,y,m+1} comparten a lo sumo un punto."""
    for (a, b) in mu:
        for (x, y) in nu:
            if len({a, b, m} & {x, y}) > 1:
                return False
    return True


def parte1():
    print("== Parte 1: el ejemplo del §7 (c) ==")
    C = [(0,), (2,), (1,), (3,)]
    nu = ((0, 1), (2, 4))
    conts = [E for E in disposiciones(5, nu) if transicion(C, E, 4)]
    print("C = 0 2 1 3, palabra nueva {0,1},{2,4}: continuaciones por fuerza bruta:", conts)
    assert conts
    C0 = bajar(C, 3)
    nu0 = quitar_de_palabra(nu, 3)
    conts0 = [E for E in disposiciones(4, nu0) if transicion(C0, E, 3)]
    print("sin z = 3: C =", C0, ", palabra nueva", nu0, ": continuaciones:", conts0)
    assert not conts0
    print("el ejemplo es correcto: C es viva y C sin z no lo es")


def parte2(mmax):
    print("== Parte 2: cuentas ==")
    print("Lecturas de «caso»: una terna (C, palabra nueva, z).")
    print("  A: C viva, cualquier par de palabras     B: C viva, palabras compatibles")
    print("  C: cualquier C, cualquier par            D: cualquier C, palabras compatibles")
    print("En C y D «pasa» sigue pidiendo que C sea viva.")
    for m in range(3, mmax + 1):
        casos = Counter()
        pasa = Counter()
        ejemplos = []
        cache = {}

        def viva_c(D, n, nu):
            k = (tuple(D), n, nu)
            if k not in cache:
                cache[k] = viva(D, n, nu)
            return cache[k]

        for mu in emparejamientos(m):
            sueltas_mu = set(range(m)) - cubiertas(mu)
            for nu in emparejamientos(m + 1):
                sueltas = sorted(sueltas_mu - cubiertas(nu))     # sueltas en las dos; no incluye g = m
                if not sueltas:
                    continue
                comp = compatible_un_paso(m, mu, nu)
                for C in disposiciones(m, mu):
                    v = viva_c(C, m + 1, nu)
                    for z in sueltas:
                        C0 = bajar(C, z)
                        nu0 = quitar_de_palabra(nu, z)
                        v0 = viva_c(C0, m, nu0)
                        p = v and not v0
                        casos["C"] += 1
                        pasa["C"] += p
                        if comp:
                            casos["D"] += 1
                            pasa["D"] += p
                        if v:
                            casos["A"] += 1
                            pasa["A"] += p
                            if comp:
                                casos["B"] += 1
                                pasa["B"] += p
                        if p and len(ejemplos) < 4:
                            ejemplos.append((C, nu, z, "compatible" if comp else "no compatible"))
        print("m=%d letras viejas:" % m,
              " | ".join("%s: %d de %d" % (k, pasa[k], casos[k]) for k in "ABCD"))
        for e in ejemplos:
            print("    ejemplo:", e)


def parte3(mmax):
    print("== Parte 3: palabra vieja sin parejas, palabra nueva con dos parejas ==")
    print("Letra genérica: suelta en la palabra nueva y distinta de g. Borrable: C sin z sigue viva.")
    for m in range(4, mmax + 1):
        vivas = Counter()
        sin_borrable = Counter()
        ejemplo = {}
        for nu in emparejamientos(m + 1, 2, 2):
            gen = sorted(set(range(m)) - cubiertas(nu))
            cache = {}
            for perm in permutations(range(m)):
                C = [(x,) for x in perm]
                if not viva(C, m + 1, nu):
                    continue
                vivas[len(gen)] += 1
                if not gen:
                    continue
                alguna = False
                for z in gen:
                    C0 = tuple(bajar(C, z))
                    k = (C0, z)
                    if k not in cache:
                        cache[k] = viva(list(C0), m, quitar_de_palabra(nu, z))
                    if cache[k]:
                        alguna = True
                        break
                if not alguna:
                    sin_borrable[len(gen)] += 1
                    ejemplo.setdefault(len(gen), (perm, nu))
        print("m=%d letras viejas:" % m)
        for g in sorted(vivas):
            print("   %d letras genéricas: %d disposiciones vivas; %d sin ninguna letra genérica borrable%s"
                  % (g, vivas[g], sin_borrable[g],
                     ("; ejemplo %r" % (ejemplo[g],)) if g in ejemplo else ""))


def main():
    mmax = int(sys.argv[1]) if len(sys.argv) > 1 else 5
    mexp = int(sys.argv[2]) if len(sys.argv) > 2 else 6
    parte1()
    parte2(mmax)
    parte3(mexp)


if __name__ == "__main__":
    main()
