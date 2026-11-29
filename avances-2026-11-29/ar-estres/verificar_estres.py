"""Verifica los arreglos hallados con general_check (coordinador) y nucleo.hvec (autor).

Uso: python3 verificar_estres.py ARCHIVO.jsonl [...]
Imprime tambien la estructura: rectas, pesos, superposiciones de rayos y vertices de masa >= 3.
"""
import os
import sys

import control_rapido_base as base  # noqa: F401
from control_rapido_base import gc, nucleo
import estres
import rapido
import json


def estructura(arr):
    cs = [(x, y) for x, y, _ in arr]
    sup = 0
    for i in range(len(cs)):
        for j in range(i + 1, len(cs)):
            a, b = cs[i], cs[j]
            if a[0] == b[0] or a[1] == b[1] or a[0] - a[1] == b[0] - b[1]:
                sup += 1
    P = rapido.candidatos(cs)
    # rectas por cada candidato: q en L_c si el maximo de q - c se alcanza dos veces
    conc = []
    for q in P:
        por = []
        for k, (x, y, w) in enumerate(arr):
            f = (int(q[0]) - x, int(q[1]) - y, 0)
            mx = max(f)
            if sum(1 for v in f if v == mx) >= 2:
                por.append(k)
        if len(por) >= 3:
            conc.append(len(por))
    return {"rectas": len(arr), "pesos": sorted([w for _, _, w in arr], reverse=True),
            "pares_alineados": sup, "puntos_con_3+_rectas": len(conc), "max_rectas_por_punto": max(conc or [0])}


ok = mal = 0
for fn in sys.argv[1:]:
    for line in open(fn):
        r = json.loads(line)
        if not r.get("arreglo"):
            continue
        arr = [tuple(a) for a in r["arreglo"]]
        m, big, w = estres.OBJETIVOS[r["nombre"]]
        h = nucleo.hvec(m, big, w) if sum(w) <= 60 else rapido.hvec_num(m, big, w)
        g = gc([(x, y, 0) for x, y, _ in arr], [a for _, _, a in arr])
        bien = g is not None and tuple(g[0]) == tuple(h) and g[1] and sum(a for _, _, a in arr) == sum(w)
        ok += bien
        mal += not bien
        print(r["nombre"], "OK" if bien else "FALLA", "puro" if g and g[1] else "-", estructura(arr), arr, flush=True)
print("verificados", ok, "fallas", mal)
