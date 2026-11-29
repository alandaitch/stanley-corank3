"""Verifica hallados con general_check (arreglos/control_coordinador2.py) contra K_N de evaluador2.
Uso: python3 verifica_gc.py ARCHIVO.jsonl [FANO|NOFANO]"""
import json
import os
import sys

import evaluador2 as e

AQUI = os.path.dirname(os.path.abspath(__file__))
ARR = os.path.join(AQUI, '..', 'arreglos')
cwd = os.getcwd()
os.chdir(ARR)
src = open('control_coordinador2.py').read().split("random.seed(int(sys.argv[1]))")[0]
ns = {'__name__': 'cc2'}
exec(src, ns)
os.chdir(cwd)
gc = ns['general_check']
obj = sys.argv[2] if len(sys.argv) > 2 else "FANO"
big = e.FANO if obj == "FANO" else e.FANO[:-1]
for line in open(os.path.join(AQUI, sys.argv[1])):
    r = json.loads(line)
    if not r.get("hallado"):
        continue
    arr, w = r["hallado"], r["pesos"]
    g = gc([(x, y, 0) for x, y, _ in arr], [a[2] for a in arr])
    hk = e.KN(w, big)
    # Hilbert de general_check frente a la serie de K_N/(1-y)^3
    c = hk[:]
    for _ in range(3):
        acc = 0
        for i in range(len(c)):
            acc += c[i]
            c[i] = acc
    while c and c[-1] == 0:
        c.pop()
    print(obj, "pesos", w, "semilla", r["semilla"], "general_check == K_N:", g is not None and list(g[0]) == c,
          "| puro:", g and g[1], flush=True)
