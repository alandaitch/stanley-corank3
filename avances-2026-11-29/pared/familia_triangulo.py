"""Familia explicita fuera de la union: tres rectas por p y tres rectas que evitan p, en PG(2, q).

Uso: python3 familia_triangulo.py SEGUNDOS Q [Q ...]
Configuracion "triangulo": las tres rectas que evitan p forman un triangulo con un vertice en cada recta por p.
Configuracion "haz": las tres rectas que evitan p pasan por un punto de una recta por p.
N es la union de las seis rectas. Tiene 6q - 5 puntos. Rayos: tres de q puntos y q - 2 de tres puntos.
Etapa 1, en la carpeta `rayos`: geometria, perfil, criterios de `rayos` y algoritmo T.
Etapa 2, aqui: teoremas de esta carpeta, teorema M con todos los cortes y con ordenes al azar.
"""
import json
import os
import subprocess
import sys
import time
from collections import Counter
from random import Random

AQUI = os.path.dirname(os.path.abspath(__file__))
RAYOS = os.path.normpath(os.path.join(AQUI, "..", "rayos"))

ETAPA1 = r'''
import json, sys
import grandes as G
import hueco_td as HT
import rayos as RR
out = []
for q in [int(x) for x in sys.argv[1:]]:
    m, rectas = G.plano_proyectivo(q)
    rectas = [tuple(L) for L in rectas]
    def recta(x, y):
        return next(L for L in rectas if x in L and y in L)
    ray = [L for L in rectas if 0 in L][:3]
    a = [next(x for x in L if x != 0) for L in ray]
    if len({recta(a[0], a[1]), recta(a[1], a[2]), recta(a[0], a[2])}) < 3:
        a[2] = [x for x in ray[2] if x != 0][1]
    conf = {"triangulo": [recta(a[0], a[1]), recta(a[1], a[2]), recta(a[0], a[2])],
            "haz": [recta(a[0], x) for x in [y for y in ray[1] if y != 0][:3]]}
    for nombre, lados in conf.items():
        assert len(set(lados)) == 3 and all(0 not in L for L in lados)
        puntos = set([0])
        for L in ray + lados:
            puntos |= set(L)
        orden = sorted(puntos)
        m2, r2 = G.restringir(rectas, orden)
        p = orden.index(0)
        rayos = tuple(sorted((len(L) - 1 for L in r2 if p in L), reverse=True))
        exts = tuple(sorted((len(L) for L in r2 if p not in L), reverse=True))
        out.append({"q": q, "conf": nombre, "m": m2, "R": [list(L) for L in r2], "p": p,
                    "rayos": HT.criterios(rayos, exts), "T": RR.tablero_rayos(rayos[0], rayos[1:], exts) is not None})
print("RESULTADO " + json.dumps(out))
'''


def main():
    tope = int(sys.argv[1])
    res = subprocess.run([sys.executable, "-c", ETAPA1] + sys.argv[2:], cwd=RAYOS, capture_output=True, text=True)
    dato = None
    for linea in res.stdout.splitlines():
        if linea.startswith("RESULTADO "):
            dato = json.loads(linea[len("RESULTADO "):])
    if dato is None:
        print("la etapa 1 fallo:", res.stderr[-600:])
        return
    sys.path.insert(0, AQUI)
    import base as B
    import cobertura_total as CT
    import union_m_completo as C
    import union_m_ordenes as O
    guardar = []
    for d in dato:
        m, R, p = d["m"], [tuple(L) for L in d["R"]], d["p"]
        rayos, ext = B.perfil_completo(m, R, p)
        t0 = time.time()
        corta = sorted(CT.teoremas(m, R, p))
        mc = az = None
        if not corta and not d["rayos"]:
            mc, vistos, completo = C.m_completo(m, R, p, tope)
            if mc is None:
                az, vistos2 = O.buscar(m, R, p, min(tope, 30), Random(3))
        fuera = not d["rayos"] and not corta and mc is None and az is None
        if fuera:
            guardar.append(d)
        print("q=%d %s | %d puntos | rayos %s | exteriores %s | rayos: %s | T termina: %s | pared: %s | M completo: %s | M al azar: %s | FUERA DE LA UNION: %s | seg %.0f" % (
            d["q"], d["conf"], m, dict(sorted(Counter(rayos).items(), reverse=True)), dict(sorted(Counter(ext).items(), reverse=True)),
            d["rayos"] or "ninguno", d["T"], ",".join(corta) or "ninguno",
            "-" if (corta or d["rayos"]) else (mc is not None), "-" if (corta or d["rayos"] or mc is not None) else (az is not None),
            fuera, time.time() - t0), flush=True)
    with open(os.path.join(AQUI, "registros", "familia_triangulo_fuera_%s.json" % "_".join(sys.argv[2:])), "w") as f:
        json.dump(guardar, f)


if __name__ == "__main__":
    main()
