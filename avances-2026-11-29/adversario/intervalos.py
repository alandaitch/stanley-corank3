"""Prueba la Proposición 3.3 del autor en una palabra uniforme: tipos de intervalos como pila tropical.

Para un orden pi de los puntos, el tipo de intervalos de un prefijo tiene una cara por corte de pi
(restringido a los puntos presentes) en tres tramos no vacíos: (masa1 - 1, masa3 - 1, masa2 - 1),
con x el primer tramo, z el del medio, y el último. Cada paso se valida con trop.Buscador.pasos.
Uso: python3 intervalos.py '<json con m, palabra>' <cantidad de órdenes pi> <segundos>
"""
import itertools
import json
import random
import sys
import time

from trop import Buscador, Geometria


def tipo(pi, cuenta):
    pts = [p for p in pi if cuenta[p] > 0]
    T = set()
    for i in range(1, len(pts) - 1):
        for j in range(i + 1, len(pts)):
            a = sum(cuenta[p] for p in pts[:i])
            b = sum(cuenta[p] for p in pts[i:j])
            c = sum(cuenta[p] for p in pts[j:])
            T.add((a - 1, c - 1, b - 1))
    return frozenset(T)


def main():
    d = json.loads(sys.argv[1])
    k_pi, seg = int(sys.argv[2]), float(sys.argv[3])
    m, w = d["m"], d["palabra"]
    g = Geometria(m, [])
    B = Buscador(g)
    fin = time.time() + seg
    perms = list(itertools.permutations(range(m)))
    random.Random(0).shuffle(perms)
    buenas = probadas = 0
    for pi in perms[:k_pi]:
        if time.time() > fin:
            break
        probadas += 1
        cuenta = [0] * m
        for p in w[:3]:
            cuenta[p] += 1
        T = tipo(pi, cuenta)
        ok = T == frozenset([(0, 0, 0)])
        for k in range(3, len(w)):
            if not ok:
                break
            c2 = list(cuenta)
            c2[w[k]] += 1
            T2 = tipo(pi, c2)
            ok = T2 in set(B.pasos(T, cuenta, w[k]))
            T, cuenta = T2, c2
        buenas += ok
        if ok:
            print("PILA por intervalos con pi =", pi, flush=True)
            break
    print("ordenes probados", probadas, "con pila", buenas, flush=True)


if __name__ == "__main__":
    main()
