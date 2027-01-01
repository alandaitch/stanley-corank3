"""Verifique recortes por esquinas máximas sobre recubrimientos exactos."""
from collections import Counter
from control_rectangulos_por_rectas import masas, tablero, verificar
from control_sumidero_tablero import espacios, arboles, product, palabras, separadas, cuadro, combinations


def recortar(lista, w, m):
    resto = [(m[x], m[y], m[x]+m[p], m[y]+m[q]) for x, y, p, q in lista]
    frente = [(0, sum(w))]+list(tablero(w))+[(sum(w), 0)]
    paso = False
    while resto:
        alto = max(x+y for x, y in frente[1:-1])
        posibles = []
        for j in range(1, len(frente)-1):
            u, v = frente[j]
            if u+v != alto:
                continue
            pieza, = [r for r in resto if r[2:] == (u, v)]
            x, y = pieza[:2]
            if x >= frente[j-1][0] and y >= frente[j+1][1]:
                posibles.append((pieza, j))
        if not posibles:
            return False, paso
        paso |= len(posibles) > 1
        (x, y, u, v), j = posibles[0]
        resto.remove((x, y, u, v))
        nuevos = []
        if x > frente[j-1][0]:
            nuevos.append((x, v))
        if y > frente[j+1][1]:
            nuevos.append((u, y))
        frente[j:j+1] = nuevos
    assert len(frente) == 2
    return True, paso


def listas(n):
    for geo in espacios(n):
        for partes in product(*(arboles(l, True) for l in geo)):
            piezas = sum(partes, ())
            for (x, a), (y, b) in product(palabras(n, piezas, 0), palabras(n, piezas, 1)):
                r = [(x[k], y[k], p, q) for k, (p, q) in enumerate(piezas)]
                if separadas(r) and not any(cuadro(a, b, *t) for t in combinations(range(n), 4)):
                    yield r


def programa(n):
    c = Counter()
    pesos = [tuple(128-2**i for i in range(n)), (1,)*n, tuple(3**i for i in range(n))]
    datos = [(w, masas(w)) for w in pesos]
    for r in listas(n):
        for w, m in datos:
            c['pruebas'] += 1
            ok, varias = recortar(r, w, m)
            assert ok == verificar(r, m, w)
            c['completos'] += ok
            c['completos con elección'] += ok and varias
    print(n, dict(c))


if __name__ == '__main__':
    for n in (3, 4, 5):
        programa(n)
