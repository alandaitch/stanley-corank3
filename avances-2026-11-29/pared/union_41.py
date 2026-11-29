"""Teorema M completo en el perfil de 41 puntos de la seccion 9: todos los cortes y ordenes al azar.

Uso: python3 union_41.py SEGUNDOS
"""
import pickle
import sys
from random import Random

import union_m_completo as C
import union_m_ordenes as O


def main():
    tope = int(sys.argv[1])
    m, R, p = pickle.load(open("registros/caso_abierto.pkl", "rb"))
    R = [tuple(L) for L in R]
    res, vistos, completo = C.m_completo(m, R, p, tope)
    print("41 puntos | M con todos los cortes y dos ordenes: %s | cortes vistos %d, completo %s" % (res, vistos, completo), flush=True)
    res, vistos = O.buscar(m, R, p, tope, Random(5))
    print("41 puntos | M con ordenes al azar y A de hasta dos rayos: %s | ordenes vistos %d" % (res, vistos))


if __name__ == "__main__":
    main()
