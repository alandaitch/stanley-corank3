#!/usr/bin/env python3
# Exploración, sin revisión. Ningún humano revisó este programa.
#
# Paso abstracto S -> Y en el modelo de un lado.
#   S: disposición sin parejas de las letras 0..N-1.
#   Y: disposición de las letras 0..N, con las parejas {a,b} y {e,f}, a < b < e < f.
#      La letra N es la letra nueva.
#   Y continúa a S si todo prefijo propio de S tiene un prefijo propio de Y que lo sirve.
#   V sirve a P si |V| = |P| y P ⪯ V, o si |V| = |P| + 1 y V ⪯ P ∪ {N}.
# El programa recorre toda S de la excepción con a anterior a b:
#   toda letra de peso entre e y f está entre a y b en S.
# Cuenta las S con continuación y lista las mínimas:
#   S tiene continuación y deja de tenerla al quitar cualquier letra fuera de a, b, e y f.
#
# Uso: python3 explora_paso_sin_parejas.py N        (N de 5 a 8; con N = 8 tarda unos minutos)
import itertools
import sys


def leq(P, V):
    """Orden de Gale entre dos conjuntos del mismo tamaño."""
    return all(x <= y for x, y in zip(sorted(P), sorted(V)))


def sirve(P, V, g):
    if len(V) == len(P):
        return leq(P, V)
    if len(V) == len(P) + 1:
        return leq(V, list(P) + [g])
    return False


def tiene_continuacion(S, a, b, e, f):
    """S: tupla de letras 0..N-1, sin parejas. Búsqueda en profundidad sobre los bloques de Y."""
    N = len(S)
    g = N
    bloques = [(a, b), (e, f)] + [(z,) for z in range(N + 1) if z not in (a, b, e, f)]
    nb = len(bloques)
    pref = [None] + [S[:m] for m in range(1, N)]       # pref[m]: prefijo propio de tamaño m

    def baja(usados, V, servido_hasta):
        # V: prefijo actual de Y. servido_hasta: todo prefijo de S de tamaño <= servido_hasta está servido.
        if servido_hasta >= N - 1:
            return True
        for q in range(nb):
            if usados >> q & 1:
                continue
            W = V + bloques[q]
            v = len(W)
            if v == N + 1:
                continue                                 # Y entera no es un prefijo propio
            hasta = servido_hasta
            ok = True
            for m in range(servido_hasta + 1, min(v, N - 1) + 1):
                if m < v - 1:
                    ok = False                           # ya nadie puede servir a ese prefijo
                    break
                if sirve(pref[m], W, g):
                    if m == hasta + 1:
                        hasta = m
                elif m == v - 1:
                    ok = False
                    break
            if ok and baja(usados | (1 << q), W, hasta):
                return True
        return False

    return baja(0, (), 0)


def literal(S, a, b, e, f):
    """La misma pregunta por la definición literal: recorre toda Y."""
    N = len(S)
    g = N
    bloques = [(a, b), (e, f)] + [(z,) for z in range(N + 1) if z not in (a, b, e, f)]
    prefS = [S[:m] for m in range(1, N)]
    for orden in itertools.permutations(bloques):
        prefY = []
        acc = ()
        for blk in orden[:-1]:
            acc = acc + blk
            prefY.append(acc)
        if all(any(sirve(P, V, g) for V in prefY) for P in prefS):
            return True
    return False


def quita(S, z):
    return tuple(w - (w > z) for w in S if w != z)


def main():
    N = int(sys.argv[1])
    vivas = muertas = distintas = 0
    minimas = []
    for esp in itertools.combinations(range(N), 4):
        a, b, e, f = esp
        otras = [z for z in range(N) if z not in esp]
        for S in itertools.permutations(range(N)):
            pos = {z: i for i, z in enumerate(S)}
            if not all(pos[a] < pos[z] < pos[b] for z in range(e, f + 1)):
                continue
            viva = tiene_continuacion(S, a, b, e, f)
            if N <= 7 and viva != literal(S, a, b, e, f):
                distintas += 1
            if not viva:
                muertas += 1
                continue
            vivas += 1
            es_minima = True
            for z in otras:
                esp2 = [w - (w > z) for w in esp]
                if tiene_continuacion(quita(S, z), *esp2):
                    es_minima = False
                    break
            if es_minima:
                minimas.append((esp, S))
    print('N = %d: con continuacion %d, sin continuacion %d, minimas %d' % (N, vivas, muertas, len(minimas)))
    if N <= 7:
        print('diferencias con la definicion literal: %d' % distintas)
    for esp, S in minimas:
        a, b, e, f = esp
        nombre = {a: 'a', b: 'b', e: 'e', f: 'f'}
        def clase(z):
            return 'x<a' if z < a else 'a<x<b' if z < b else 'b<x<e' if z < e else 'e<x<f' if z < f else 'x>f'
        print('  ' + ' '.join(nombre.get(z, '(' + clase(z) + ')') for z in S))


if __name__ == '__main__':
    main()
