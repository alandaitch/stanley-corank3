"""Exploración de todos los primeros pasos con pesos no constantes."""

from collections import Counter
from revisar_maximos import MIEMBROS, RECTAS, prefijos


def comprobar(pesos):
    assert max(pesos) < 2 * min(pesos)
    masa = [sum(pesos[i] for i in J) for J in MIEMBROS]
    corte = Counter()
    for L in RECTAS:
        P = (L-1) & L
        while P:
            historial, _ = prefijos(L, P, masa)
            corte.update(historial)
            P = (P-1) & L
    assert corte[1] == 182
    print('pesos', pesos)
    print('prefijos por nivel', sorted(corte.items()))


if __name__ == '__main__':
    assert __debug__
    comprobar(tuple(101 + (i*37 % 101) for i in range(13)))
    comprobar((100, 199, 100, 199, 100, 199, 100, 199, 100, 199, 100, 199, 100))
