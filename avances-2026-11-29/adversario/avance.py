"""Decide una palabra por avance en anchura: conjunto de todos los certificados alcanzables por prefijo.

Uso: python3 avance.py <segundos> '<json con m, R, palabra>'
Si el conjunto queda vacío, la palabra no tiene pila tropical (búsqueda completa).
"""
import json
import sys
import time

from trop import Buscador, Geometria, Limite


def main():
    seg = float(sys.argv[1])
    d = json.loads(sys.argv[2])
    g = Geometria(d["m"], d["R"])
    B = Buscador(g, segundos=seg)
    w = d["palabra"]
    cuenta = [0] * g.m
    for p in w[:3]:
        cuenta[p] += 1
    nivel = {frozenset([(0, 0, 0)])}
    try:
        for k in range(3, len(w)):
            nuevo = set()
            for T in nivel:
                nuevo.update(B.pasos(T, cuenta, w[k]))
            cuenta[w[k]] += 1
            nivel = nuevo
            print("posicion", k, "alcanzables", len(nivel), flush=True)
            if not nivel:
                print("NO: sin pila tropical en la posicion", k, flush=True)
                return
    except Limite:
        print("LIMITE", flush=True)
        return
    print("SI: alcanzables al final", len(nivel), flush=True)


if __name__ == "__main__":
    main()
