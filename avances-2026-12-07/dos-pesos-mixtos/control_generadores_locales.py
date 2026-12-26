"""Reconocimiento local de conjuntos generadores. Use Python 3.12."""
from itertools import combinations, product
from collections import Counter


def soportes(s, r):
    for z in product(range(r+1), repeat=s):
        if any(i not in z for i in range(1, r+1)):
            continue
        if sorted(range(1, r+1), key=z.index) != list(range(1, r+1)):
            continue
        yield tuple(sum(1 << i for i, x in enumerate(z) if x == j)
                    for j in range(1, r+1))


def valores(t, s):
    fuera = (1 << s)-1-sum(t)
    return sum(1 << w for w in range(1 << s)
               if not (w & fuera) and all(w & a for a in t))


def espacios(s, r):
    e = (1 << s)-1
    if r != 3:
        yield [w for w in range(e+1) if w.bit_count() >= r]
        return
    largos = [x for x in range(1, e) if x.bit_count() >= 3]

    def rec(inicio, lineas):
        yield [w for w in range(e+1) if w.bit_count() >= 3
               and all(w & x != w for x in lineas)]
        for i in range(inicio, len(largos)):
            a = largos[i]
            if all((a & x).bit_count() <= 1 for x in lineas):
                yield from rec(i+1, lineas+[a])
    yield from rec(0, [])


def contar(s, r, corte, uniforme=False):
    datos = list(soportes(s, r))
    vals = [valores(t, s) for t in datos]
    mascara = sum(1 << w for w in range(1 << s) if w.bit_count() <= corte)
    tot = correctas = casos = 0
    fallas = Counter()
    for gens in espacios(s, r):
        casos += 1
        global_ = sum(1 << w for w in gens)
        objetivo = global_ & mascara
        candidatos = [v for v in vals if v & mascara & ~objetivo == 0]
        filas = {w: [v for v in candidatos if v & (1 << w)]
                 for w in gens if w.bit_count() <= corte}

        def visitar(libres, vistos, dobles):
            nonlocal tot, correctas
            if not libres:
                tot += 1
                fallo = (vistos ^ global_) | dobles
                if not fallo:
                    correctas += 1
                else:
                    k = min(w.bit_count() for w in range(1 << s) if fallo & (1 << w))
                    assert k == 5 and r == 3 and corte == 4
                    fallas[k] += 1
                return
            w = libres.bit_length()-1
            for v in filas[w]:
                if v & mascara & ~libres == 0:
                    visitar(libres ^ (v & mascara), vistos | v, dobles | (v & vistos))

        visitar(objetivo, 0, 0)
        if uniforme:
            break
    print('rango, puntos, límite, matroides, listas, correctas, fallos por tamaño',
          r, s, corte, casos, tot, correctas, dict(fallas))


if __name__ == '__main__':
    contar(5, 3, 4)
    contar(6, 3, 4, True)
    contar(6, 3, 5)
    contar(6, 2, 3)
