# Control de extremo a extremo escrito por la sesión coordinadora.
# Para pesos concretos baja por cada árbol de la fase 2, arma el multicomplejo de la hoja
# y controla ideal de orden, pureza y función de Hilbert.
# El h-vector sale de la fórmula del numerador (punto-arriba/construye_arriba.py, hvec).
# No usa el Teorema 1 ni el Lema 4: arma el conjunto de monomios y lo recorre.
#
# Uso: python3 control_coordinador_ideales.py catalogo_10.txt fase2_certificados.jsonl.gz vectores_por_arbol
import gzip
import json
import os
import random
import sys

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
sys.path.insert(0, os.path.normpath(os.path.join(AQUI, '..', 'punto-arriba')))
import control_coordinador_fase2 as C
from construye_arriba import hvec, multicomplejo, verifica

N = 10


def bajar(nodo, d):
    while 'tipo' not in nodo:
        s = sum(x * y for x, y in zip(nodo['h'], d))
        nodo = nodo['mayor'] if s >= 0 else nodo['menor']
    return nodo


def pesos(orden, d):
    a = [0] * N
    acc = 0
    for k in range(N - 1, -1, -1):
        acc += d[k]
        a[orden[k]] = acc
    return a


def vector_d(rng):
    # Muchos ceros: empates en el borde del cono.
    d = [rng.choice([0, 0, 0, 1, 1, 2, 3]) for _ in range(N - 1)]
    d.append(rng.choice([1, 1, 2]))
    return d


def main():
    espacios = C.leer_catalogo(sys.argv[1])
    por_arbol = int(sys.argv[3])
    rng = random.Random(20261130)
    total = fallas = 0
    for linea in gzip.open(sys.argv[2], 'rt'):
        c = json.loads(linea)
        rectas = C.todas_las_rectas(espacios[c['espacio']][1])
        L = [tuple(sorted(R)) for R in rectas]
        for _ in range(por_arbol):
            d = vector_d(rng)
            a = pesos(c['orden'], d)
            hoja = bajar(c['arbol'], d)
            capas = []
            for centro, ms in hoja['tipo']:
                comp = [sum(a[x] for x in C.mascara(m)) for m in ms]
                capas.append((comp, a[centro]))
            n = sum(a)
            G = multicomplejo(capas)
            r = verifica(G, hvec(N, L, a), n)
            total += 1
            if r != 'ok':
                fallas += 1
                print('FALLA', c['espacio'], c['orden'], d, r)
    print('vectores controlados', total, 'fallas', fallas)


if __name__ == '__main__':
    main()
