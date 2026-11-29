"""Caza de pares (N, p) fuera de la union de criterios de `pared` y de `rayos`.

Uso: python3 caza_union.py SEMILLA CANTIDAD [MODO [ORDENES]]
ORDENES es una lista de ordenes de plano separados por comas. Por omision 5,7,8,9.
Los pares fuera de la union se guardan en registros/caza_union_SEMILLA_fuera.json.
Genera subconjuntos de PG(2, q) con rectas enteras que evitan p (modo "ext") o mezcla de rectas enteras (modo "mix").
El modo "tres" conserva tres o cuatro rectas por p, dos o tres rectas que evitan p y pocos puntos mas.
Etapa 1, en la carpeta `rayos`: perfil y criterios probados de esa carpeta.
Etapa 2, aqui: teoremas de esta carpeta para los perfiles que la etapa 1 no cubre.
"""
import json
import os
import subprocess
import sys
import tempfile
import time
from collections import Counter

AQUI = os.path.dirname(os.path.abspath(__file__))
RAYOS = os.path.normpath(os.path.join(AQUI, "..", "rayos"))

ETAPA1 = r'''
import json, sys
from random import Random
import grandes as G
import hueco_td as HT
import rayos as RR
qs = tuple(int(x) for x in sys.argv[4].split(","))
rng = Random(int(sys.argv[1]))
n = int(sys.argv[2])
modo = sys.argv[3]
vistos = set()
cubiertos = 0
primero = {}
fuera = []
for it in range(n):
    q = rng.choice(qs)
    m, rectas = G.plano_proyectivo(q)
    ext = [L for L in rectas if 0 not in L]
    ray = [L for L in rectas if 0 in L]
    puntos = set([0])
    for L in rng.sample(ext, rng.randint(2, 3) if modo == "tres" else rng.randint(1, 3)):
        puntos |= set(L)
    if modo in ("mix", "tres"):
        for L in rng.sample(ray, rng.randint(3, 4) if modo == "tres" else rng.randint(1, 3)):
            puntos |= set(L)
    resto = [x for x in range(m) if x not in puntos]
    puntos |= set(rng.sample(resto, rng.randint(0, min(len(resto), (2 if modo == "tres" else 4) * q))))
    orden = sorted(puntos)
    m2, r2 = G.restringir(rectas, orden)
    p = orden.index(0)
    if not G.no_colineal(m2, r2):
        continue
    rayos = tuple(sorted((len(L) - 1 for L in r2 if p in L), reverse=True))
    exts = tuple(sorted((len(L) for L in r2 if p not in L), reverse=True))
    if (rayos, exts) in vistos or len(rayos) < 2:
        continue
    vistos.add((rayos, exts))
    if max([x for x in rayos if x >= 2] + list(exts)) == sum(rayos):
        continue
    cr = HT.criterios(rayos, exts)
    if cr:
        cubiertos += 1
        primero[cr[0].split()[0]] = primero.get(cr[0].split()[0], 0) + 1
    else:
        fuera.append({"m": m2, "R": [list(L) for L in r2], "p": p, "q": q,
                      "T": RR.tablero_rayos(rayos[0], rayos[1:], exts) is not None})
print("RESULTADO " + json.dumps({"perfiles": len(vistos), "cubiertos": cubiertos, "primero": primero, "fuera": fuera}))
'''


def main():
    semilla, cantidad = sys.argv[1], sys.argv[2]
    modo = sys.argv[3] if len(sys.argv) > 3 else "ext"
    ordenes = sys.argv[4] if len(sys.argv) > 4 else "5,7,8,9"
    t0 = time.time()
    res = subprocess.run([sys.executable, "-c", ETAPA1, semilla, cantidad, modo, ordenes], cwd=RAYOS, capture_output=True, text=True)
    dato = None
    for linea in res.stdout.splitlines():
        if linea.startswith("RESULTADO "):
            dato = json.loads(linea[len("RESULTADO "):])
    if dato is None:
        print("la etapa 1 fallo:", res.stderr[-400:])
        return
    print("semilla %s modo %s | perfiles %d | cubiertos por rayos %d %s | fuera de rayos %d | seg %.0f" % (
        semilla, modo, dato["perfiles"], dato["cubiertos"], dato["primero"], len(dato["fuera"]), time.time() - t0), flush=True)
    sys.path.insert(0, AQUI)
    import base as B
    import cobertura_total as CT
    sin = 0
    guardar = []
    for d in sorted(dato["fuera"], key=lambda d: d["m"]):
        R = [tuple(L) for L in d["R"]]
        rayos, ext = B.perfil_completo(d["m"], R, d["p"])
        ts = sorted(CT.teoremas(d["m"], R, d["p"]))
        if not ts:
            sin += 1
            guardar.append(d)
        print("   %d puntos en PG(2,%d) | rayos %s | exteriores %s | pared: %s | algoritmo T termina: %s" % (
            d["m"], d["q"], dict(sorted(Counter(rayos).items(), reverse=True)), dict(sorted(Counter(ext).items(), reverse=True)),
            ",".join(ts) if ts else "NINGUNO", d["T"]), flush=True)
    if guardar:
        with open(os.path.join(AQUI, "registros", "caza_union_%s_fuera.json" % semilla), "w") as f:
            json.dump(guardar, f)
    print("fuera de la union: %d | seg %.0f" % (sin, time.time() - t0))


if __name__ == "__main__":
    main()
