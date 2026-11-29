"""Pares que resisten a la union completa: criterios de esta carpeta y teorema M de `pared` con todos los cortes.

Lee `pared/registros/caza_union_52_resisten.json` (pares hallados por `pared`).
Para cada par muestra el perfil, la estructura, los criterios de esta carpeta y el algoritmo T.
Verifica contra h el ideal que da el algoritmo T, para a = 1 y a = 2.
Uso: python3 ver_resisten.py
"""
import json
import os
import sys
from collections import Counter
from math import comb

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import rayos as R
import hueco_td as HT

PARED = os.path.normpath(os.path.join(AQUI, "..", "pared"))

for d in json.load(open(os.path.join(PARED, "registros", "caza_union_52_resisten.json"))):
    m, p, q, rectas = d["m"], d["p"], d["q"], [tuple(L) for L in d["R"]]
    assert sum(comb(len(L), 2) for L in rectas) == comb(m, 2)
    rayos_L = sorted((L for L in rectas if p in L), key=len, reverse=True)
    rayos = tuple(len(L) - 1 for L in rayos_L)
    exts = tuple(sorted((len(L) for L in rectas if p not in L), reverse=True))
    print("puntos %d en PG(2,%d) | rayos %s | exteriores %s" % (m, q, rayos, dict(sorted(Counter(exts).items(), reverse=True))))
    enteras_p = [L for L in rectas if p in L and len(L) == q + 1]
    enteras_e = [L for L in rectas if p not in L and len(L) == q + 1]
    u = set(x for L in enteras_p + enteras_e for x in L)
    print("   rectas enteras por p: %d | rectas enteras que evitan p: %d | puntos de su union: %d de %d" % (
        len(enteras_p), len(enteras_e), len(u), m))
    k = sum(rayos[1:]); J = max(exts) - 2; g2 = rayos[1]; e = len(exts)
    q1, W1, ok = R.primera_ronda(rayos[0], rayos[1:], exts)
    print("   e = %d | k = %d | J = %d | (B) pide %d | q1 = %d, W1 = %d, (B') pide %d" % (
        e, k, J, k // 2 + comb(J, 2) + J * g2, q1, W1, k // 2 + comb(q1, 2) + q1 * (g2 + J - q1) + W1))
    print("   criterios de esta carpeta que valen: %s" % (HT.criterios(rayos, exts) or "ninguno"))
    est = {}
    res = R.tablero_rayos(rayos[0], rayos[1:], exts, "comprimido", est)
    print("   algoritmo T termina: %s | desperdicio %d de e = %d" % (
        res is not None, est["desp_u0"] + est["desp_reg"] + est["desp_sal"], e), flush=True)
    if res is None:
        continue
    chs, js, H = res
    for a in (1, 2):
        pisos = R.pisos_de_cadenas(chs, js, rayos[0], a)
        assert R.ventanas_ok(pisos)
        pes = [1] * m
        pes[p] = a
        bien, motivo = R.verificar_ideal(R.ideal_de_pisos(pisos), R.hvec(pes, rectas))
        print("   a = %d: ideal del tablero contra h: %s" % (a, motivo), flush=True)
