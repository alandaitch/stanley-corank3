"""Tabla de corridas: archivo, semilla, parametros, evaluaciones, resultado."""
import json
import os
import sys

AQUI = os.path.dirname(os.path.abspath(__file__))
for f in sys.argv[1:]:
    tot = 0
    for line in open(os.path.join(AQUI, f)):
        r = json.loads(line)
        tot += r["evaluados"]
        print(f, r["semilla"], "rectas %s-%s B=%s T=%s SIN=%s" % (r.get("MMIN", 8), r.get("MMAX"), r.get("B"), r.get("T", 1.5), r.get("SIN", 800)),
              r["evaluados"], "HALLADO" if r["hallado"] else "d=%d" % r["mejor_dist"], r["segundos"],
              sorted(a[2] for a in r["mejor_arreglo"]))
    print(f, "total evaluaciones", tot)
