"""Compruebe el refuerzo para exponentes máximos en tres variables."""
from itertools import combinations, product
from collections import Counter
from cruces import contar, paso
from comprobar import vectores, trasladar


def chequear(D, f, cajas, ejes):
    tope = 2*D+2
    h, inicial = contar(cajas, ejes, tope)
    C, limite = contar(cajas, ejes, tope, True)
    R = [paso(C, j) for j in range(D+1)]
    delta = D+1-f
    g, _ = contar(trasladar(cajas, ejes, delta), ejes, tope)
    funciona = all(g[i] == sum(R[max(0, i-delta+1):i+1])+
                   (h[i-delta] if i >= delta else 0) for i in range(tope+1))
    assert funciona == (limite == inicial and limite[D] == 0)
    return funciona


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Active las aserciones.')
    for D in range(1, 5):
        total = Counter()
        for f in range(1, D+1):
            disponibles = [u for u in vectores(3, f+D-1) if max(u)>=f-1]
            for k in (1, 2, 3):
                for cajas in combinations(disponibles, k):
                    opciones = [tuple(i for i, v in enumerate(u) if v==max(u)) for u in cajas]
                    for ejes in product(*opciones):
                        funciona = chequear(D, f, cajas, ejes)
                        total['orientaciones'] += 1
                        total['aciertos'] += int(funciona)
        print('D', D, dict(total))
