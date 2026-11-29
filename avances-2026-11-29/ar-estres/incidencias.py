"""Imprime las concurrencias (puntos con 3+ rectas) y los pares de rayos superpuestos de un arreglo hallado.

Uso: python3 incidencias.py ARCHIVO.jsonl
"""
import json
import sys

import rapido

for line in open(sys.argv[1]):
    r = json.loads(line)
    if not r.get("arreglo"):
        continue
    arr = [tuple(a) for a in r["arreglo"]]
    print(r["nombre"], "pesos objetivo", r["pesos"])
    for k, a in enumerate(arr):
        print("  recta", k, a)
    cs = [(x, y) for x, y, _ in arr]
    for i in range(len(cs)):
        for j in range(i + 1, len(cs)):
            a, b = cs[i], cs[j]
            tag = "y" if a[1] == b[1] else "x" if a[0] == b[0] else "x-y" if a[0] - a[1] == b[0] - b[1] else None
            if tag:
                print("  superpuestas", i, j, "misma", tag)
    for q in rapido.candidatos(cs):
        por = []
        for k, (x, y, w) in enumerate(arr):
            f = (int(q[0]) - x, int(q[1]) - y, 0)
            mx = max(f)
            if sum(1 for v in f if v == mx) >= 2:
                por.append(k)
        if len(por) >= 3:
            print("  punto", tuple(int(v) for v in q), "rectas", por, "masa", sum(arr[k][2] for k in por))
