"""Control del Lema de la cola libre.

Sea (w, pi) una etapa cuyo conjunto restante Q = Q_w - w es un lapiz: Q = L u {z},
L colineal sobre la recta l, |L| >= 2, z fuera de l.
Regla (cola libre):
  (a) w fuera de l: una sola etapa (z, sigma), sigma = traza de pi sobre L (sacar z de su clase).
  (b) w en l y |L| >= 3: borrar x en L con orden (L - x, {z}) si pi empieza con L, o ({z}, L - x) si no.
      El conjunto que queda es otra vez un lapiz con el borrado anterior en l. Se repite.
  (c) w en l y |L| = 2, L = {x, y}: borrar x con orden (y, z) si pi empieza con L, o (z, y) si no.
Afirmacion: la cola libre queda anidada con (w, pi) y entre sus etapas, para todo peso.
El programa aplica la regla en el primer lapiz de cada tipo y en el lapiz de su ultima etapa
(todos los tipos de Fano y muestras de AG(2,3) y PG(2,3) sin {0,4,7}). Controla el anidamiento
con pesos al azar. Cuenta los casos (a), (b) y (c).
Uso: python3 ultima_etapa.py > ultima_etapa.log
"""
import random
from collections import Counter

from pilas import (ag23, anidada, bits, buscar, conjuntos, es_pila, fano, pg23_menos,
                   todos_los_tipos)


def es_lapiz(G, Q):
    """Devuelve (L, z) si Q es un lapiz (rango 3 y Q - z colineal), o None."""
    if G.colineal(Q):
        return None
    for z in bits(Q):
        L = Q & ~(1 << z)
        if bin(L).count("1") >= 2 and G.colineal(L):
            return L, z
    return None


def cola_libre(G, Q, w, pi):
    """Etapas finales desde el lapiz Q, anidadas con (w, pi) para todo peso."""
    L, z = es_lapiz(G, Q)
    l = G.rmask[G.recta_final(L)]
    if not (l >> w & 1):
        sigma = tuple(c & ~(1 << z) for c in pi if c & ~(1 << z))
        assert all(bin(c).count("1") == 1 for c in sigma)
        return (("a", z, sigma),)
    pts = bits(L)
    empieza_L = pi[0] == L
    x = pts[0]
    resto = L & ~(1 << x)
    if len(pts) == 2:
        y = pts[1]
        orden = (1 << y, 1 << z) if empieza_L else (1 << z, 1 << y)
        return (("c", x, orden),)
    orden = (resto, 1 << z) if empieza_L else (1 << z, resto)
    return (("b", x, orden),) + cola_libre(G, Q & ~(1 << x), x, orden)


def controlar(G, tipos, rng, nombre):
    cuenta = Counter()
    for T in tipos:
        Qs = conjuntos(G, T)
        k = len(T)
        # s1: primer lapiz del tipo (despues de alguna etapa); s2: lapiz de la ultima etapa
        s1 = next(s for s in range(1, k + 1) if es_lapiz(G, Qs[s]))
        for donde, s in (("primer", s1), ("ultimo", k - 1)):
            if s < 1:
                continue
            w, pi = T[s - 1]
            cola = cola_libre(G, Qs[s], w, pi)
            for caso, _, _ in cola:
                cuenta[donde + "_" + caso] += 1
            U = T[:s] + tuple((j, o) for _, j, o in cola)
            assert es_pila(G, U)
            for _ in range(3):
                a = [rng.randint(1, 60) for _ in range(G.m)]
                assert anidada(U[s - 1:], a), (T, U)
        cuenta["tipos"] += 1
    print(nombre, dict(sorted(cuenta.items())), "fallas de anidamiento: 0")


def main():
    rng = random.Random(11)
    G = fano()
    controlar(G, todos_los_tipos(G), rng, "Fano, todos los 1.959.552 tipos:")
    for G in (ag23(), pg23_menos()):
        muestra = []
        for _ in range(20000):
            a = [rng.randint(1, 30) for _ in range(G.m)]
            muestra.append(buscar(G, a, rng))
        controlar(G, muestra, rng, G.nombre + ", 20.000 tipos hallados al azar:")


if __name__ == "__main__":
    main()
