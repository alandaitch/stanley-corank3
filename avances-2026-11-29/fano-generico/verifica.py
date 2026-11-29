"""Verifica arreglos hallados: Hilbert por general_check (coordinador) contra h de Fano por nucleo.hvec
(actividad externa, realizar/nucleo.py) y por el numerador (rapido.hvec_num). Imprime la estructura.

Uso: python3 verifica.py ARCHIVO.jsonl[,ARCHIVO2.jsonl]
"""
import json
import os
import sys

import rapido
from control import gc

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, '..', 'realizar'))
import nucleo  # noqa: E402


def estructura(arr):
    cs = [(x, y) for x, y, _ in arr]
    for k, a in enumerate(arr):
        print("  recta", k, tuple(a))
    for i in range(len(cs)):
        for j in range(i + 1, len(cs)):
            a, b = cs[i], cs[j]
            tag = "abajo (x igual)" if a[0] == b[0] else "izquierda (y igual)" if a[1] == b[1] else \
                "diagonal (x-y igual)" if a[0] - a[1] == b[0] - b[1] else None
            if tag:
                print("  rayos superpuestos", i, j, tag, "masa", arr[i][2] + arr[j][2])
    for q in rapido.candidatos(cs):
        por = []
        for k, (x, y, w) in enumerate(arr):
            f = (int(q[0]) - x, int(q[1]) - y, 0)
            mx = max(f)
            if sum(1 for v in f if v == mx) >= 2:
                por.append(k)
        if len(por) >= 3:
            print("  punto", tuple(int(v) for v in q), "rectas", por, "masa", sum(arr[k][2] for k in por))


for f in sys.argv[1].split(','):
    for line in open(os.path.join(AQUI, f)):
        r = json.loads(line)
        if not r.get("hallado"):
            continue
        arr, w = r["hallado"], r["pesos"]
        g = gc([(x, y, 0) for x, y, _ in arr], [a[2] for a in arr])
        h1 = tuple(nucleo.hvec(7, rapido.FANO, w))
        h2 = rapido.hvec_num(7, rapido.FANO, w)
        print("pesos", w, "semilla", r["semilla"], "general_check == nucleo.hvec:", g is not None and tuple(g[0]) == h1,
              "| nucleo.hvec == numerador:", h1 == h2, "| puro:", g and g[1])
        print("  h =", h1)
        estructura(arr)
