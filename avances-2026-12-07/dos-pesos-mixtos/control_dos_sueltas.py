"""Control de DOS_SUELTAS.md. Ningún humano revisó este archivo.

Uso: python3 -B control_dos_sueltas.py. No prueba el caso general.
"""
import itertools
import random
import control_regimen_lexicografico as lex
import control_dominancia_un_lado as un


def disposiciones(n):
    for m in lex.emparejamientos(range(n)):
        yield from itertools.permutations(lex.bloques(range(n), m))


def probar(g, b, a):
    v = g + 2
    d = [(x,) for x in range(g, -1, -1)]
    e = [(x,) for bloque in a for x in bloque if x != v]
    assert sorted(e) == [(x,) for x in range(v)]
    pb, pd, pe, pa = map(un.prefijos, (b, d, e, a))
    assert un.transicion(pb, pd, g, "uno")
    assert un.transicion(pd, pe, g + 1, "uno")
    assert un.transicion(pe, pa, v, "dos")
    # Sin D se parte de otra palabra de g+1 letras, que puede tener parejas.
    anterior = list(b) + [(g,)]
    assert un.criterio_parejas(anterior, e)
    assert un.criterio_parejas(e, a)


def main():
    if not __debug__:
        raise RuntimeError("Ejecutar sin -O")
    print("Dos palabras libres. Ningún humano revisó este archivo.")
    for g in range(1, 4):
        total = 0
        for b, a in itertools.product(disposiciones(g), disposiciones(g+3)):
            probar(g, b, a)
            total += 1
        print("Todas las disposiciones con", g+4, "puntos:", total)
    azar = random.Random(191226)
    for _ in range(5000):
        g = azar.randrange(4, 9)
        def sortear(n):
            m = lex.emparejamiento_al_azar(range(n), azar)
            return lex.al_azar(lex.bloques(range(n), m), azar)
        probar(g, sortear(g), sortear(g+3))
    print("Muestra de 8 a 12 puntos: 5000 casos.")
    print("RESULTADO: todas las transiciones cumplen las condiciones.")


if __name__ == "__main__":
    main()
