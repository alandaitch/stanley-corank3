"""Experimento E3: que rango de primer centro sirve siempre, en el modelo de dominancia.

Para cada orden de rangos y cada rango r, decide si el primer centro de rango r tiene pila por dominancia.
Tambien mide roles: tercer punto de h1 h2, h1, h2, el mas liviano.
Modo cat: todo el catalogo de m puntos, todos los ordenes. Modo azar: muestras.
Uso: python3 regla_rango.py cat m parte partes | python3 regla_rango.py azar familia pruebas semilla
"""
import itertools
import json
import os
import random
import sys
import time

from dominio import AQUI, Limite, orden_r1_rangos, pila_dom, pisos_de_orden, tabla_rectas
from vivos import geometrias
sys.path.insert(0, os.path.join(AQUI, "..", "estrategia"))
from geom import catalogo  # noqa: E402
from nucleo import rango3  # noqa: E402


def evaluar(m, R, rango, r):
    otros = tabla_rectas(m, R)
    pr = sorted(range(m), key=lambda x: rango[x])
    sirve = []
    for p1 in pr:
        try:
            ok = pila_dom(pisos_de_orden(m, R, orden_r1_rangos(m, R, rango, p1)), rango, 200000) is not None
        except Limite:
            ok = None
        sirve.append(ok)
    r["ordenes"] += 1
    for k, ok in enumerate(sirve):
        if ok:
            r["por_rango"][k] += 1
        elif ok is None:
            r["limite_por_rango"][k] += 1
    t = otros[pr[0]][pr[1]]
    roles = {"tercero": rango[t[0]] if t else None, "h1": 0, "h2": 1, "liviano": m - 1}
    for nom, k in roles.items():
        if k is None:
            continue
        r["roles"].setdefault(nom, [0, 0])
        r["roles"][nom][0 if sirve[k] else 1] += 1
    if not any(sirve):
        r["ninguno"].append({"rectas": R, "rango": rango})


def main():
    modo = sys.argv[1]
    t0 = time.time()
    if modo == "cat":
        m, parte, partes = map(int, sys.argv[2:5])
        geos = [[tuple(L) for L in b] for b in catalogo(m) if all(len(L) <= 3 for L in b) and rango3(m, b)]
        r = {"modo": modo, "m": m, "ordenes": 0, "por_rango": [0] * m, "limite_por_rango": [0] * m,
             "roles": {}, "ninguno": []}
        nombre = os.path.join(AQUI, "registros", "regla_cat_%d_%d_%d.json" % (m, parte, partes))
        for gi, R in enumerate(geos):
            if gi % partes != parte:
                continue
            for perm in itertools.permutations(range(m)):
                evaluar(m, R, list(perm), r)
            r["seg"] = round(time.time() - t0, 1)
            json.dump(r, open(nombre, "w"))
    else:
        fam, n, sem = sys.argv[2], int(sys.argv[3]), int(sys.argv[4])
        rng = random.Random(sem)
        r = {"modo": modo, "familia": fam, "ordenes": 0, "por_m": {}}
        nombre = os.path.join(AQUI, "registros", "regla_azar_%s_%d.json" % (fam, sem))
        for i in range(n):
            m, R = geometrias(fam, rng)
            rr = r["por_m"].setdefault(str(m), {"ordenes": 0, "por_rango": [0] * m, "limite_por_rango": [0] * m,
                                                 "roles": {}, "ninguno": []})
            rango = list(range(m))
            rng.shuffle(rango)
            evaluar(m, R, rango, rr)
            r["ordenes"] += 1
            r["seg"] = round(time.time() - t0, 1)
            if i % 20 == 19:
                json.dump(r, open(nombre, "w"))
    json.dump(r, open(nombre, "w"), indent=1)
    print(json.dumps(r)[:1500])


if __name__ == "__main__":
    main()
