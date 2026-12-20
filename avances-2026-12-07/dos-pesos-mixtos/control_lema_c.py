#!/usr/bin/env python3
"""Control del Lema C de ONCE_PUNTOS_POR_CAPAS.md, §5, y del ejemplo del §7. Ningún humano revisó este archivo.

Comprueba casos. No prueba ningún enunciado general.

Uso: python3 -B control_lema_c.py [casos]

Usa la búsqueda de pilas de control_dominancia_un_lado.py, con la pila de un lado.
Las ternas van en hexadecimal.

Parte 1. El lema no vale para ternas que no pasan por el punto más pesado.
         S4 es malo mínimo, de 9 puntos. S4 con la terna 456 es bueno.
Parte 2. El enunciado del lema en sistemas al azar de 8, 9 y 10 puntos. Si S es bueno,
         S sin cada subconjunto no vacío de sus ternas por el punto más pesado es bueno.
Parte 3. El sistema 046 156 017 237 del §7 es bueno. El control lista sus pilas y cuenta las
         disposiciones de la palabra W_5 que aparecen. Las 8 disposiciones del §7 no aparecen.
"""
import itertools
import random
import sys
import time

import control_dominancia_un_lado as un_lado

S4 = "013 235 026 047 157 367 058 168 278 348"
S5 = "046 156 017 237"


def lee(texto):
    return [tuple(sorted(int(ch, 16) for ch in t)) for t in texto.split()]


def bueno(rectas, n):
    return un_lado.admite(list(range(n)), list(rectas), "uno")


def sistema_azar(n, rng):
    """Ternas al azar sin dos puntos comunes. Fuerza varias ternas por el punto más pesado."""
    pares = set()
    rectas = []
    arriba = [c for c in itertools.combinations(range(n), 3) if c[2] == n - 1]
    abajo = [c for c in itertools.combinations(range(n), 3) if c[2] < n - 1]
    rng.shuffle(arriba)
    rng.shuffle(abajo)
    for c in arriba + abajo:
        ps = list(itertools.combinations(c, 2))
        if any(p in pares for p in ps) or rng.random() < 0.25:
            continue
        rectas.append(c)
        pares.update(ps)
    return rectas


def main():
    casos = int(sys.argv[1]) if len(sys.argv) > 1 else 300
    t0 = time.time()
    fallas = 0
    print("Control del Lema C de ONCE_PUNTOS_POR_CAPAS.md. Ningún humano revisó este archivo.")
    s4 = lee(S4)
    a = not bueno(s4, 9)
    b = bueno([t for t in s4 if max(t) < 8], 8)
    c = bueno(s4 + [(4, 5, 6)], 9)
    print("Parte 1. S4 = %s" % S4)
    print("   orden puro sin pila: %s. Prefijo de 8 puntos con pila: %s. S4 con la terna 456, con pila: %s." % (a, b, c))
    fallas += not (a and b and c)
    rng = random.Random(20261220)
    buenos = malos = quitas = 0
    por_n = {}
    for i in range(casos):
        n = 8 + i % 3
        s = sistema_azar(n, rng)
        if not bueno(s, n):
            malos += 1
            continue
        buenos += 1
        cima = [t for t in s if max(t) == n - 1]
        resto = [t for t in s if max(t) < n - 1]
        for k in range(len(cima)):
            for queda in itertools.combinations(cima, k):
                quitas += 1
                por_n[n] = por_n.get(n, 0) + 1
                if not bueno(resto + list(queda), n):
                    fallas += 1
                    print("   FALLA: %s sin parte de la cima" % un_lado.texto(s))
    print("Parte 2. Sistemas al azar: %d. Buenos: %d. Malos: %d. Sistemas menores probados: %d (por cantidad de puntos: %s)."
          % (casos, buenos, malos, quitas, sorted(por_n.items())))
    s5 = lee(S5)
    pilas = un_lado.admite(list(range(8)), s5, "uno", todas=True)
    w5 = set(p[4] for p in pilas)
    # las 8 disposiciones del §7: letras 0 y 1, después 2 y 3, después 4; o al revés
    prohibidas = set()
    for x in itertools.permutations((0, 1)):
        for y in itertools.permutations((2, 3)):
            for orden in (x + y + (4,), (4,) + y + x):
                prohibidas.add(tuple(un_lado.prefijos([(l,) for l in orden])))
    print("Parte 3. S5 = %s. Pilas: %d. Disposiciones distintas de W_5 en esas pilas: %d de 120. De las 8 del §7 aparecen: %d."
          % (S5, len(pilas), len(w5), len(w5 & prohibidas)))
    fallas += not (len(pilas) > 0 and len(w5) == 112 and not (w5 & prohibidas) and len(prohibidas) == 8)
    print("Fallas: %d." % fallas)
    print("Tiempo: %.0f s" % (time.time() - t0))


if __name__ == "__main__":
    main()
