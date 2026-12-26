# Uso: python3 -B siete_puntos.py [n]
#   Recorre todos los sistemas de ternas rotulados de hasta n puntos (por omisión 7).
#   Un sistema es un conjunto de ternas de {0..n-1}; dos ternas comparten a lo sumo un punto.
#   Orden puro: el centro c tiene la palabra W_c con las parejas {x,y} de las ternas {x,y,c}.
#   Un sistema es bueno si tiene una pila D_1 -> D_2 -> ... -> D_{n-1}. Es malo mínimo si es malo
#   y su prefijo sin el punto más pesado es bueno.
#   Revisa en los malos mínimos lo que dicen las Consecuencias 9 y 10 de la nota
#   y la frase «los seis sistemas malos mínimos de 7 puntos».
# Programa propio del revisor. Solo usa la biblioteca estándar.

import sys
from itertools import combinations
from collections import Counter

from definiciones import iter_continuaciones, transicion, lista_universal


def sistemas(n):
    """Todos los conjuntos de ternas de 0..n-1 que comparten de a dos a lo sumo un punto."""
    ternas = list(combinations(range(n), 3))
    pares_de = [frozenset(combinations(t, 2)) for t in ternas]
    out = []

    def rec(i, usados, actual):
        if i == len(ternas):
            out.append(tuple(actual))
            return
        rec(i + 1, usados, actual)
        if not (pares_de[i] & usados):
            actual.append(ternas[i])
            rec(i + 1, usados | pares_de[i], actual)
            actual.pop()

    rec(0, frozenset(), [])
    return out


def palabra(sistema, c):
    """Parejas de W_c: las ternas {x,y,c} con x,y < c."""
    return tuple(sorted((t[0], t[1]) for t in sistema if t[2] == c))


def tiene_pila(sistema, n):
    """Busca una pila D_1 -> ... -> D_{n-1}. Devuelve la pila o None. Memoriza las disposiciones muertas."""
    if n <= 2:
        return [[(0,)]] if n == 2 else []
    muertas = set()
    palabras = {c: palabra(sistema, c) for c in range(1, n)}

    def rec(c, D, pila):
        if c == n - 1:
            return pila
        clave = (c, tuple(D))
        if clave in muertas:
            return None
        for E in iter_continuaciones(D, c + 1, palabras[c + 1]):
            r = rec(c + 1, E, pila + [E])
            if r is not None:
                return r
        muertas.add(clave)
        return None

    return rec(1, [(0,)], [[(0,)]])


def main():
    nmax = int(sys.argv[1]) if len(sys.argv) > 1 else 7
    malos_por_n = {}
    for n in range(3, nmax + 1):
        todos = sistemas(n)
        malos = []
        revisadas = 0
        for s in todos:
            pila = tiene_pila(s, n)
            if pila is None:
                malos.append(s)
            elif revisadas < 2000:
                # revisión literal de la pila hallada (en los primeros sistemas)
                for c in range(1, n - 1):
                    assert transicion(pila[c - 1], pila[c], c)
                revisadas += 1
        malos_por_n[n] = set(malos)
        minimos = []
        for s in malos:
            prefijo = tuple(t for t in s if t[2] < n - 1)
            if prefijo not in malos_por_n.get(n - 1, set()):
                minimos.append(s)
        print("n=%d puntos: %d sistemas, %d malos, %d malos mínimos" % (n, len(todos), len(malos), len(minimos)))
        for s in minimos:
            c = n - 1
            wc = palabra(s, c)
            w1 = palabra(s, c - 1)
            w2 = palabra(s, c - 2)
            texto = " ".join("".join(str(x) for x in t) for t in s)
            print("   %s | cima en %d ternas | el punto %d cierra %d | el punto %d cierra %d | W_%d=%s W_%d=%s"
                  % (texto, len(wc), c - 1, len(w1), c - 2, len(w2), c - 1, list(w1), c, list(wc)))
            # Consecuencia 9: cima en exactamente dos ternas
            if len(wc) == 2:
                assert len(w1) >= 3 or (len(w1) == 2 and len(w2) >= 1), "falla la Consecuencia 9"
            # Consecuencia 10: cima en exactamente tres ternas
            if len(wc) == 3:
                assert len(w1) >= 2 or len(w2) >= 1, "falla la Consecuencia 10"
        if minimos:
            print("   las Consecuencias 9 y 10 valen en los %d malos mínimos de %d puntos" % (len(minimos), n))
            cimas = Counter(len(palabra(s, n - 1)) for s in minimos)
            print("   ternas por la cima:", dict(cimas))


if __name__ == "__main__":
    main()
