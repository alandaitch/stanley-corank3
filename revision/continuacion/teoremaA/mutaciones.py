#!/usr/bin/env python3
"""Pruebas de mutacion: los chequeos del revisor detectan algoritmos y construcciones rotas.

Cada mutacion cambia una regla. Los instrumentos deben marcarla.
Uso: python3 mutaciones.py
"""
import os
import random
import sys
import types
from math import comb

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)

import dprima as D      # noqa: E402
import gamma as G       # noqa: E402
from numerico import multiconjuntos  # noqa: E402

FUENTE = open(os.path.join(AQUI, 'dprima.py')).read()


def mutante(viejo, nuevo, veces=None):
    assert viejo in FUENTE
    src = FUENTE.replace(viejo, nuevo) if veces is None else FUENTE.replace(viejo, nuevo, veces)
    mod = types.ModuleType('mut')
    exec(compile(src, 'mutante', 'exec'), mod.__dict__)
    return mod


def barrido(mod, amax=70):
    """Devuelve (datos con (1) y (2), violaciones mecanicas, corridas no ok, cadenas invalidas)."""
    tot = viol = mal = inval = 0
    for k in range(2, amax):
        for K in range(3, amax):
            A = K * k + comb(k, 2)
            if A > amax:
                continue
            for big in multiconjuntos(min(K - 1, k), A):
                h = D.hipotesis(K, k, big)
                if not (h['c1'] and h['c2']):
                    continue
                tot += 1
                try:
                    r = mod.corre(K, k, big)
                except mod.Violacion:
                    viol += 1
                    continue
                if r['estado'] != 'ok':
                    mal += 1
                elif D.verifica_cadenas(K, k, big, r['cadenas']):
                    inval += 1
    return tot, viol, mal, inval


if __name__ == "__main__":
    print("motor sin mutar:", barrido(D))
    # 1. la salida toma la mayor fila suficiente, no la menor
    m1 = mutante("                w = libres[j]\n                for t in range(v, w):",
                 "                j = 0\n                w = libres[j]\n                for t in range(v, w):")
    print("mutacion 1 (salida con la mayor fila):", barrido(m1))
    # 2. ofertas corridas una unidad hacia arriba
    m2 = mutante("        u = [min(k, fp + p - i) for i in range(p + 1)]\n        for i in range(p + 1):",
                 "        u = [min(k, fp + p - i + 1) for i in range(p + 1)]\n        for i in range(p + 1):")
    print("mutacion 2 (ofertas + 1):", barrido(m2))
    # 3. ofertas del D original (paga f_i) con la contabilidad de D'
    m3 = mutante("        u = [min(k, fp + p - i) for i in range(p + 1)]\n        for i in range(p + 1):",
                 "        u = [libres[i] for i in range(p + 1)]\n        for i in range(p + 1):")
    print("mutacion 3 (paga f_i como D):", barrido(m3, 120))
    # 4. el retiro regular deja f_0 y saca f_1..f_(q+1)
    m4 = mutante("            del libres[:q + 1]\n        # salidas",
                 "            del libres[1:q + 2]\n        # salidas")
    print("mutacion 4 (retiro regular corrido):", barrido(m4))
    # 5. verificador de cadenas: perturbaciones
    rng = random.Random(3)
    detect = tot = 0
    for _ in range(3000):
        K, k, big = rng.choice([(4, 9, [3] * 12), (6, 25, [5] * 30), (12, 33, [11] * 3 + [3] * 121),
                                (5, 10, [4] * 5), (8, 20, [6, 6, 5, 5, 4, 3, 3, 2])])
        if not D.hipotesis(K, k, big)['F1']:
            continue
        r = D.corre(K, k, big)
        cad = [[list(x) for x in c] for c in r['cadenas']]
        a = rng.randrange(len(cad))
        b = rng.randrange(len(cad[a]))
        tipo = rng.randrange(4)
        if tipo == 0:
            cad[a][b][1] += rng.choice([-1, 1])            # cambia una etiqueta
        elif tipo == 1 and len(cad[a]) >= 2:
            cad[a][0][1], cad[a][-1][1] = cad[a][-1][1], cad[a][0][1]   # desordena
            if cad[a][0][1] == cad[a][-1][1]:
                continue
        elif tipo == 2:
            cad[a][b][2] = tuple(f - cad[a][b][1] for f in cad[a][b][2])  # fila insuficiente
        else:
            cad[a][b][2] = cad[a][b][2] + cad[a][b][2]     # fila repetida
        tot += 1
        if D.verifica_cadenas(K, k, big, [[tuple(x) for x in c] for c in cad]):
            detect += 1
    print("mutacion 5 (cadenas perturbadas): %d de %d detectadas" % (detect, tot))
    # 6. seccion 4: el primer afectado, no el ultimo, pierde sin desprender
    src = open(os.path.join(AQUI, 'gamma.py')).read()
    assert "ult = afect[-1]" in src
    gm = types.ModuleType('gmut')
    exec(compile(src.replace("ult = afect[-1]", "ult = afect[0]"), 'gmut', 'exec'), gm.__dict__)
    malos = buenos = 0
    for k in range(2, 60):
        for K in range(3, 60):
            A = K * k + comb(k, 2)
            if A > 90:
                continue
            for big in multiconjuntos(min(K - 1, k), A):
                h = D.hipotesis(K, k, big)
                if not (h['c1'] and h['c2']):
                    continue
                est, cad = D.dprima_simple(K, k, big)
                cads = D.etiquetas(cad)
                n = K + k
                tams = [K] + [m + 1 for m in big] + [2] * (A - sum(comb(m + 1, 2) for m in big))
                hs = G.h_por_tamanos(n, tams)
                try:
                    pisos = gm.arma_pisos(n, k, cads)
                    G.chequea_pisos(n, k, cads, pisos)
                    G.chequea_gamma(n, G.arma_gamma(n, k, pisos), hs)
                    buenos += 1
                except G.FallaGamma:
                    malos += 1
    print("mutacion 6 (transicion con el primer afectado): %d fallas detectadas, %d sin efecto" % (malos, buenos))
    # 7. vector h con un tamano cambiado
    malos = tot = 0
    for _ in range(300):
        K, k, big = rng.choice([(4, 9, [3] * 12), (5, 10, [4] * 5), (8, 20, [6, 6, 5, 5, 4, 3, 3, 2])])
        n = K + k
        A = K * k + comb(k, 2)
        est, cad = D.dprima_simple(K, k, big)
        cads = D.etiquetas(cad)
        tams = [K] + [m + 1 for m in big] + [2] * (A - sum(comb(m + 1, 2) for m in big))
        a = rng.randrange(len(tams))
        tams[a] += 1
        tot += 1
        pisos = G.arma_pisos(n, k, cads)
        try:
            G.chequea_gamma(n, G.arma_gamma(n, k, pisos), G.h_por_tamanos(n, tams))
        except G.FallaGamma:
            malos += 1
    print("mutacion 7 (un tamano de recta cambiado): %d de %d detectadas" % (malos, tot))
