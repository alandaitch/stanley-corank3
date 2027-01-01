"""Compruebe el criterio de palabras y sumideros con Python 3.12."""
from itertools import permutations, product, combinations
from collections import Counter
from control_rectangulos_por_rectas import espacios, arboles, masas, verificar


def elementos(m):
    return [i for i in range(m.bit_length()) if m >> i & 1]


def palabras(n, piezas, eje):
    lista = [[] for _ in range(n)]
    for k, par in enumerate(piezas):
        for p in elementos(par[1-eje]):
            lista[p].append(k)
    resultado = []
    for eleccion in product(*(permutations(x) for x in lista)):
        posiciones = [None]*len(piezas)
        comparaciones = {}
        for i, perm in enumerate(eleccion):
            usados = 0
            for k in perm:
                if posiciones[k] is not None and posiciones[k] != usados:
                    break
                posiciones[k] = usados
                for j in elementos(piezas[k][eje]):
                    comparaciones[i, j] = usados.bit_count()
                    usados |= 1 << j
            else:
                continue
            break
        else:
            resultado.append((posiciones, comparaciones))
    return resultado


def separadas(r):
    return all((x | p).bit_length() < ((y | q) & -(y | q)).bit_length()
               for x, y, p, q in r)


def cuadro(a, b, i, j, k, l):
    cambio1 = (a[k, i] < a[k, j]) != (a[l, i] < a[l, j])
    cambio2 = (b[i, k] < b[i, l]) != (b[j, k] < b[j, l])
    return cambio1 and cambio2


def prueba(r, n):
    for corte in range(1, n):
        for a in range(1 << (corte-1), 1 << corte):
            for d in range(1, 1 << (n-corte)):
                b = d << corte
                if sum((a & (x | p)) == a and (b & (y | q)) == b
                       and bool(a & p) and bool(b & q) for x, y, p, q in r) != 1:
                    return False
    return True


def programa(n):
    c = Counter()
    w = [128-2**i for i in range(n)]
    m = masas(w)
    cuaternas = list(combinations(range(n), 4))
    for geo in espacios(n):
        for partes in product(*(arboles(l, True) for l in geo)):
            piezas = sum(partes, ())
            for (x, a), (y, b) in product(palabras(n, piezas, 0), palabras(n, piezas, 1)):
                c['acuerdos'] += 1
                r = [(x[k], y[k], p, q) for k, (p, q) in enumerate(piezas)]
                if not separadas(r):
                    continue
                c['separados'] += 1
                pasa = not any(cuadro(a, b, *t) for t in cuaternas)
                assert prueba(r, n) == pasa
                if pasa:
                    c['recubrimientos'] += 1
                    c['monótonos'] += verificar(r, m, w)
    print(n, dict(c))


if __name__ == '__main__':
    for n in range(3, 6):
        programa(n)
