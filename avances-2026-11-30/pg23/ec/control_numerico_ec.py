# Control numérico de los árboles del Lema EC con pesos concretos.
# No usa los certificados λ ni μ. Usa solo el árbol, los tipos de las hojas y la geometría.
#
# Para cada árbol:
#  1. Sorteá pesos enteros a >= 1 con el orden del árbol (d >= 0, d_{N-1} >= 1).
#  2. Bajá por el árbol con h·d. Si h·d = 0, seguí las dos ramas.
#  3. En cada hoja alcanzada, controlá la pila con esos pesos:
#     - estructura: centro en Q, clases = rectas del centro en Q, resto final colineal;
#     - Lema 4 directo: cada corte nuevo l' tiene un corte l anterior con l' <= l <= l' + a(j');
#     - con pesos chicos (suma <= 80), contención explícita de las escaleras como conjuntos de celdas.
# Uso: python3 control_numerico_ec.py N certificados.jsonl arboles pesos_por_arbol semilla
import json
import os
import random
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import verificar_ec as V


def escalera(w):
    # Celdas (u, v) de la escalera de los pesos w en ese orden.
    W = sum(w)
    celdas = set()
    l = 0
    for wi in w[:-1]:
        l += wi
        for u in range(W - l):
            for v in range(l):
                celdas.add((u, v))
    return celdas


def controlar(tipo, a, rectas, N, explicita):
    mascara = lambda m: frozenset(i for i in range(N) if m >> i & 1)
    Q = frozenset(range(N))
    previo = None
    for centro, ms in tipo:
        cl = [mascara(m) for m in ms]
        if centro not in Q or V.colineal(Q, rectas) or set(cl) != V.clases_en(centro, Q, rectas):
            return 'estructura'
        w = [sum(a[x] for x in C) for C in cl]
        cortes = []
        acc = 0
        for wi in w[:-1]:
            acc += wi
            cortes.append(acc)
        if previo is not None:
            w0, cortes0 = previo
            for lp in cortes:
                if not any(lp <= l <= lp + a[centro] for l in cortes0):
                    return 'lema4'
            if explicita and not escalera(w) <= escalera(w0):
                return 'escalera'
        previo = (w, cortes)
        Q = Q - {centro}
    if not V.colineal(Q, rectas):
        return 'resto'
    return None


def hojas_en(nodo, d):
    if 'tipo' in nodo:
        yield nodo
        return
    s = sum(x * y for x, y in zip(nodo['h'], d))
    if s >= 0:
        yield from hojas_en(nodo['mayor'], d)
    if s <= 0:
        yield from hojas_en(nodo['menor'], d)


def main():
    N = int(sys.argv[1])
    ruta = sys.argv[2]
    n_arb, n_pesos, semilla = int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5])
    random.seed(semilla)
    rectas = V.geometria(N)
    certs = [json.loads(l) for l in open(ruta)]
    elegidos = random.sample(certs, min(n_arb, len(certs)))
    pesos = hojas_vistas = fallas = empates = explicitas = 0
    for c in elegidos:
        orden = c['orden']
        for t in range(n_pesos):
            chico = t % 2 == 0
            if chico:
                d = [random.choice([0, 0, 0, 1]) for _ in range(N)]
                d[N - 1] = 1
            else:
                d = [0 if random.random() < 0.5 else random.randint(1, 40) for _ in range(N)]
                d[N - 1] = random.randint(1, 40)
            a = {}
            acc = 0
            for k in range(N - 1, -1, -1):
                acc += d[k]
                a[orden[k]] = acc
            hs = list(hojas_en(c['arbol'], d))
            pesos += 1
            if len(hs) > 1:
                empates += 1
            for h in hs:
                hojas_vistas += 1
                explicita = chico and sum(a.values()) <= 80
                explicitas += explicita
                r = controlar(h['tipo'], a, rectas, N, explicita)
                if r is not None:
                    fallas += 1
                    print('FALLA', orden, d, r)
    print('archivo', ruta.split('/')[-1], 'árboles', len(elegidos), 'pesos', pesos, 'hojas controladas', hojas_vistas,
          'con empate en algún corte', empates, 'escaleras explícitas', explicitas, 'fallas', fallas)


if __name__ == '__main__':
    main()
