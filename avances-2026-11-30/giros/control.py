"""Controles independientes de pilas.py.

1. anidada() contra la inclusion explicita de escaleras (celdas), en Fano, AG(2,3) y PG(2,3) sin un triangulo.
2. Pilas halladas por buscar(): h-vector del multicomplejo contra la forma cerrada (nested_check.verify).
3. todas() contra fuerza bruta sobre los 1.959.552 tipos de Fano.
4. salida(): T vale en [t0, t*] y no vale en (t*, t* + delta) (muestreo exacto con fracciones).
5. ventana_minima(): contra la distancia por ventanas calculada sobre todo V+ (Fano).
Uso: python3 control.py > control.log
"""
import random
import sys
from fractions import Fraction

from pilas import (BASE, ag23, anidada, anidada_por_celdas, bits, buscar, es_pila, fano,
                   peso_lex, pg23_menos, punto_segmento, salida, tabla, todas,
                   todos_los_tipos, ventana_minima)

sys.path.insert(0, BASE)
from nested_check import verify  # noqa: E402


def distancia_ventana(T, U):
    k, k2 = len(T), len(U)
    s = 0
    while s < min(k, k2) and T[s] == U[s]:
        s += 1
    if s == k and k == k2:
        return 0
    mejor = k - s  # ventana final
    if k == k2:
        e = 0
        while e < k - s and T[k - 1 - e] == U[k - 1 - e]:
            e += 1
        if e >= 1:
            mejor = min(mejor, k - e - s)
    return mejor


def main():
    rng = random.Random(7)
    geos = [fano(), ag23(), pg23_menos()]
    # 1
    for G in geos:
        dis = 0
        nval = 0
        for it in range(400):
            a = [rng.randint(1, 4) for _ in range(G.m)]
            T = buscar(G, a, rng)
            # perturbar el tipo: reordenar una etapa al azar
            s = rng.randrange(len(T))
            j, pi = T[s]
            pi2 = list(pi)
            rng.shuffle(pi2)
            T2 = T[:s] + ((j, tuple(pi2)),) + T[s + 1:]
            for U in (T, T2):
                x = anidada(U, a)
                nval += x
                if x != anidada_por_celdas(U, a):
                    dis += 1
        print("[1]", G.nombre, "comparaciones 800, validas", nval, "discrepancias", dis)
        assert dis == 0
    # 2
    for G in geos:
        for it in range(30):
            a = [rng.randint(1, 5) for _ in range(G.m)]
            T = buscar(G, a, rng)
            assert es_pila(G, T) and anidada(T, a)
            verify(G.m, G.rectas, a, [(j, [tuple(bits(c)) for c in pi]) for j, pi in T])
        print("[2]", G.nombre, "30 multicomplejos con h-vector correcto, ideal de orden y puros")
    # 3
    G = fano()
    tipos = list(todos_los_tipos(G))
    assert all(es_pila(G, T) for T in tipos)
    for it in range(3):
        a = [rng.randint(1, 6) for _ in range(G.m)]
        W = tabla(a)
        B = set(T for T in tipos if anidada(T, a, W))
        V = set(todas(G, a))
        print("[3] Fano a =", a, "todas:", len(V), "fuerza bruta:", len(B), "iguales:", V == B)
        assert V == B
    # 4 y 5
    nsal = 0
    nven = 0
    for it in range(300):
        a0 = [rng.randint(1, 30) for _ in range(G.m)]
        a1 = [rng.randint(1, 30) for _ in range(G.m)]
        v = [a1[p] - a0[p] for p in range(G.m)]
        if not any(v):
            continue
        T = buscar(G, peso_lex(a0, v), rng)
        ts = salida(G, T, a0, v, Fraction(0))
        fin = Fraction(1) if ts is None else ts
        for _ in range(20):
            t = fin * Fraction(rng.randint(0, 1000), 1000)
            assert anidada(T, punto_segmento(a0, v, t))
        if ts is not None:
            assert anidada(T, punto_segmento(a0, v, ts))
            for den in (10 ** 6, 10 ** 9):
                assert not anidada(T, punto_segmento(a0, v, ts + Fraction(1, den)))
            nsal += 1
            A = punto_segmento(a0, v, ts)
            wl = peso_lex(A, v)
            r, s, U = ventana_minima(G, T, wl)
            assert es_pila(G, U) and anidada(U, wl)
            assert distancia_ventana(T, U) <= r
            Vmas = todas(G, wl)
            rmin = min(distancia_ventana(T, X) for X in Vmas)
            assert rmin == r, (rmin, r)
            nven += 1
    print("[4] salidas verificadas:", nsal)
    print("[5] ventanas minimas verificadas contra todo V+ en Fano:", nven)
    print("controles OK")


if __name__ == "__main__":
    main()
