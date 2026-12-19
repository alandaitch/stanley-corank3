"""Frontera del Lema de la ultima etapa: caso w en la recta final con |l'| >= 3 (PG(2,3) sin {0,4,7}).

Construye una pila que termina con (w, (l', {z})), (z, sigma), con w en la recta final l de cuatro puntos.
Elige pesos con la relacion a(z) = a(l') - max a(l') y comprueba:
- T vale en A y en A - eps v; en A + eps v solo se rompe la ultima pareja;
- ningun cambio de la ultima etapa sola sirve (la condicion a(l' - x_max) <= a(z) falla);
- informa que otros giros simples sirven.
Uso: python3 caso_a_pg10.py > caso_a_pg10.log
"""
import random

from experimento import mostrar
from pilas import (GIROS, anidada, bits, colas, conjuntos, cortes, pares_fallidos, peso_lex,
                   pg23_menos, relaciones, rellenar, tabla)


def main():
    G = pg23_menos()
    rng = random.Random(5)
    largas = [H for H in G.rectas if len(H) == 4]
    hallados = 0
    for intento in range(20000):
        H = list(rng.choice(largas))
        rng.shuffle(H)
        w = H[3]
        lp = H[:3]
        z = rng.choice([p for p in range(G.m) if p not in H])
        a = [rng.randint(1, 10 ** 6) for _ in range(G.m)]
        xmax = max(lp, key=lambda p: a[p])
        resto = [p for p in lp if p != xmax]
        a[z] = a[resto[0]] + a[resto[1]]  # relacion: a(z) = a(l') - a(xmax)
        if relaciones(a) != 1:
            continue
        v = [0] * G.m
        v[z] = -1
        v[resto[0]] = 1
        v[resto[1]] = 1  # cruzar hacia a(l' - xmax) > a(z)
        wmen, wmas = peso_lex(a, [-x for x in v]), peso_lex(a, v)
        Wmen = tabla(wmen)
        final = sum(1 << p for p in lp)
        Qk1 = final | (1 << z) | (1 << w)
        pi = (final, 1 << z)
        sigma = tuple(1 << p for p in [xmax] + resto)
        D = frozenset(p for p in range(G.m) if not (Qk1 >> p & 1))
        pref = rellenar(G, G.total, None, D, wmen, Wmen, tuple(cortes(pi, Wmen)), w)
        if pref is None:
            continue
        T = pref + ((w, pi), (z, sigma))
        if not (anidada(T, a) and anidada(T, wmen)) or anidada(T, wmas):
            continue
        k = len(T)
        if pares_fallidos(T, wmas) != [k - 2]:
            continue
        Qs = conjuntos(G, T)
        Wm = tabla(wmas)
        solo_ultima = [T[:k - 1] + X for X in colas(G, Qs[k - 1]) if anidada(T[:k - 1] + X, wmas, Wm)]
        print("A =", a, "v =", v, "relacion unica:", relaciones(a) == 1)
        print("  T =", mostrar(T))
        print("  recta final l' =", lp, "con w =", w, "en la misma recta; z =", z)
        print("  pares rotos en A+:", pares_fallidos(T, wmas), "| tipos que cambian solo la ultima etapa y sirven:",
              len(solo_ultima))
        for c in ["G1t", "G1e", "G1x", "G2", "G2x", "G3"]:
            n = sum(1 for _, U in GIROS[c](G, T) if U != T and anidada(U, wmas, Wm))
            print("  giros %-4s que sirven: %d" % (c, n))
        hallados += 1
        if hallados >= 2:
            break
    print("hallados:", hallados)


if __name__ == "__main__":
    main()
