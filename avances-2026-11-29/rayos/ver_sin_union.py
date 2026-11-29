"""Datos del menor espacio hallado fuera de la union de criterios (esta carpeta y `pared`).

Lee registros/sin_union_plano2_42_48puntos.json. Muestra el perfil, los criterios de esta carpeta
y verifica contra h el ideal que da el algoritmo T, para a = 1 y a = 2.
Uso: python3 ver_sin_union.py
"""
import json
import os
from collections import Counter
from math import comb

import rayos as R
import mixto as M
import hueco_td as HT

AQUI = os.path.dirname(os.path.abspath(__file__))
d = json.load(open(os.path.join(AQUI, "registros", "sin_union_plano2_42_48puntos.json")))
m, p, rectas = d["m"], d["p"], [tuple(L) for L in d["rectas"]]
rayos_L = sorted((L for L in rectas if p in L), key=len, reverse=True)
rayos = tuple(len(L) - 1 for L in rayos_L)
exts = tuple(sorted((len(L) for L in rectas if p not in L), reverse=True))
print("puntos %d | rayos %s | exteriores %s" % (m, rayos, dict(sorted(Counter(exts).items(), reverse=True))))
k = sum(rayos[1:]); J = max(exts) - 2; g2 = rayos[1]; e = len(exts)
q1, W1, ok = R.primera_ronda(rayos[0], rayos[1:], exts)
print("e = %d | k = %d | J = %d | (B) pide %d | q1 = %d, W1 = %d, (B') pide %d" % (
    e, k, J, k // 2 + comb(J, 2) + J * g2, q1, W1, k // 2 + comb(q1, 2) + q1 * (g2 + J - q1) + W1))
print("criterios de esta carpeta que valen: %s" % (HT.criterios(rayos, exts) or "ninguno"))
est = {}
res = R.tablero_rayos(rayos[0], rayos[1:], exts, "comprimido", est)
print("algoritmo T termina: %s | desperdicio %d de e = %d" % (res is not None, est["desp_u0"] + est["desp_reg"] + est["desp_sal"], e))
chs, js, H = res
for a in (1, 2):
    pisos = R.pisos_de_cadenas(chs, js, rayos[0], a)
    assert R.ventanas_ok(pisos)
    pes = [1] * m
    pes[p] = a
    bien, motivo = R.verificar_ideal(R.ideal_de_pisos(pisos), R.hvec(pes, rectas))
    print("a = %d: ideal del tablero contra h: %s" % (a, motivo))
