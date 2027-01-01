"""Comprobación auxiliar de CATOZ1. Ejecutar con aserciones."""
from itertools import combinations_with_replacement, combinations


def pares(k):
    return {(c, b) for b in range(7, k+2) for c in range(6, b)
            if c+b <= k+2}


def acepta(c, tres):
    limites = {6: 10, 7: 9, 8: 9}
    excepcion = {6: 8, 7: 9}.get(c)
    return any(c < x <= y <= limites[c] and
               (x != y or x != excepcion or tres.count(x) >= 3)
               for x, y in combinations(tres, 2))


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Activar aserciones.')
    assert pares(15)-pares(14) == {(6, 11), (7, 10), (8, 9)}
    for c, b in sorted(pares(14) | {(8, 9)}):
        casos = list(combinations_with_replacement(range(c+1, b+1), 3))
        assert all(acepta(c, tres) for tres in casos)
        print('peso', c, 'maximo', b, 'ternas', len(casos))
    print('Sin diferencias.')
