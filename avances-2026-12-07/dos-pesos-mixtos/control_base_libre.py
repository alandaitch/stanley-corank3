#!/usr/bin/env python3
"""Ejemplos de BASE_LIBRE.md. Ningún humano revisó este archivo.

Reutiliza la construcción de L para a_g < 2 a_r. Comprueba la ventana
con los pesos dados, sin usar el criterio lexicográfico de L.
Uso: python3 -B control_base_libre.py
"""
from itertools import combinations, combinations_with_replacement
from random import Random
from collections import Counter
import control_regimen_lexicografico as lex


def minimo(a):
    i = len(a)
    j = (i + 1) // 2
    return sum(a[i-j:]) - sum(a[:j-1]) if i else 1


def condicion(a):
    return all(x >= minimo(a[:i]) for i, x in enumerate(a))


def literal(a):
    for j in range(1, len(a)):
        conjuntos = sorted(combinations(range(len(a)), j), key=lambda X: sum(1 << i for i in X))
        masas = [sum(a[i] for i in X) for X in conjuntos]
        if masas != sorted(masas):
            return False
    return True


def construir(n, ternas, a, cuenta):
    m = {i: lex.parejas_del_centro(i, ternas) for i in range(1, n)}
    pila = {1: [(0,)]}
    i = 1
    while i < n-1:
        r = i-1
        invertida = r not in pila[i][-1]
        vieja = pila[i][::-1] if invertida else pila[i]
        assert r in vieja[-1]
        if i+2 < n and (i, i+1) in m[i+2]:
            nuevas = [p for p in m[i+2] if p != (i, i+1)]
            if a[i+1] >= 2*a[r]:
                cuenta["igual" if a[i+1] == 2*a[r] else "mayor"] += 1
                v = lex.regla_de_proteccion(vieja, m[i+1], r, i)
                vp = lex.bloques(range(i), nuevas) + [(i, i+1)]
            else:
                cuenta["menor"] += 1
                v, vp = lex.dos_pasos(range(i), m[i+1], nuevas, r, i, i+1)
            pasos = [v, vp]
        elif (r, i) in m[i+1]:
            assert i == 1
            pasos = [[(0, 1)]]
        else:
            pasos = [lex.regla_de_proteccion(vieja, m[i+1], r, i)]
        for paso in pasos:
            i += 1
            pila[i] = paso[::-1] if invertida else paso
    return pila


def verificar(n, ternas, a, cuenta):
    assert len(a) == n-1 and condicion(a)
    d = construir(n, ternas, a, cuenta)
    for i in range(1, n):
        assert sorted(x for bloque in d[i] for x in bloque) == list(range(i))
        assert all(1 <= len(b) <= 2 for b in d[i])
        assert {frozenset((*b, i)) for b in d[i] if len(b) == 2} == {T for T in ternas if max(T) == i}
        if i == 1:
            continue
        destinos = [0]
        for b in d[i]:
            destinos.append(destinos[-1] + sum(a[x] for x in b))
        c = 0
        for b in d[i-1]:
            c += sum(a[x] for x in b)
            assert any(c <= t <= c+a[i-1] for t in destinos), (i, a, d, c)


def principal():
    if not __debug__:
        raise RuntimeError("Ejecutar sin -O")
    print("Base libre. Control de ejemplos. Ningún humano revisó este archivo.")
    vectores = 0
    for m in range(1, 9):
        for a in combinations_with_replacement(range(1, 10), m):
            assert condicion(a) == literal(a)
            vectores += 1
    print("Vectores con contraste de (1) y el test central:", vectores)
    cuenta = Counter()
    for n in range(3, 8):
        familias = [[b+x for x in (0, 1, 2, 4, 8, 16)[:n-1]] for b in (1, 2, 3, 4, 8, 13, 35)]
        familias += [[1]*(n-1), [1, 2, 3, 4, 6, 10][:n-1]]
        total = 0
        for ternas in lex.todos_los_sistemas(n):
            for a in familias:
                verificar(n, ternas, a, cuenta)
            total += 1
        print(n, "puntos.", total, "sistemas rotulados.", total*len(familias), "pilas.")
    azar = Random(19122026)
    for _ in range(5000):
        n = azar.randrange(8, 13)
        a = [azar.randrange(1, 81)]
        for _ in range(n-2):
            a.append(minimo(a) + azar.randrange(5))
        verificar(n, lex.sistema_al_azar(n, azar, azar.choice([0.15, 0.5, 1])), a, cuenta)
    print("Otras 5000 pilas al azar de 8 a 12 puntos.")
    print("Pasos dobles por comparación de a_g con 2 a_r:", dict(cuenta))
    print("Casos de la construcción previa:", dict(lex.CASOS))
    assert len(cuenta) == 3 and len(lex.CASOS) == 8
    # Ejemplo que requiere adaptar el caso C.
    ternas = [frozenset((0, 1, 3)), frozenset((2, 3, 4))]
    assert lex.parejas_del_centro(2, ternas) == []
    assert lex.parejas_del_centro(3, ternas) == [(0, 1)]
    assert lex.parejas_del_centro(4, ternas) == [(2, 3)]
    verificar(5, ternas, [1, 2, 4, 8], Counter())
    vieja = [(0,), (1,)]
    v, vp = lex.dos_pasos([0, 1], [(0, 1)], [], 1, 2, 3)
    assert not lex.compatible(v, vp, [1, 2, 4, 8], 3)
    assert lex.compatible(vieja, v, [1, 2, 4, 8], 2)
    print("El ejemplo del caso C falla con la regla previa, como se esperaba.")
    print("RESULTADO: todo coincide.")


if __name__ == "__main__":
    principal()
