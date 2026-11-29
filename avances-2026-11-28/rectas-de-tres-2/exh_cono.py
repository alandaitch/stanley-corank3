"""Experimento E8: Teorema U con arboles de subconos.

Para cada orden de rangos busca un certificado uniforme (una hoja). Si no hay, corta el cono (cono.certificar).
Guarda los arboles de los ordenes que necesitan cortes. Controla cada arbol con pesos numericos al azar.
Uso: python3 exh_cono.py cat m parte partes | python3 exh_cono.py orbitas_ag23 | python3 exh_cono.py azar m|geometria n semilla | python3 exh_cono.py orbitas_cat m [aut_minimo]
"""
import itertools
import json
import os
import random
import sys
import time

from cono import certificar, hojas, valor
from dominio import AQUI, orden_r1_rangos, pisos_de_orden, tabla_rectas
from uniforme import pila_uniforme
from vivos import geometrias
from nucleo import anidada, rango3
sys.path.insert(0, os.path.join(AQUI, "..", "estrategia"))
from geom import catalogo  # noqa: E402


def a_lista(arbol):
    if arbol[0] == "hoja":
        return ["hoja", arbol[1], [list(o) for o in arbol[2]]]
    return ["corte", sorted(arbol[1].items()), a_lista(arbol[2]), a_lista(arbol[3])]


def hoja_de(arbol, a):
    while arbol[0] == "corte":
        v = sum(c * a[x] for x, c in arbol[1].items())
        arbol = arbol[2] if v >= 0 else arbol[3]
    return arbol


def control(m, R, rango, arbol, rng, n=40):
    """Pesos al azar del cono general. Devuelve el numero de pesos sin anidamiento."""
    malos = 0
    por = sorted(range(m), key=lambda x: rango[x])
    for _ in range(n):
        forma = rng.choice(["unif", "geo", "casi"])
        if forma == "unif":
            v = sorted((rng.randint(1, 60) for _ in range(m)), reverse=True)
        elif forma == "geo":
            v = sorted((int(1.8 ** rng.uniform(0, 12)) + 1 for _ in range(m)), reverse=True)
        else:
            v = sorted((1000 + rng.randrange(60) for _ in range(m)), reverse=True)
        a = [0] * m
        for k, x in enumerate(por):
            a[x] = v[k]
        _, p1, ords = hoja_de(arbol, a)
        P = pisos_de_orden(m, R, orden_r1_rangos(m, R, rango, p1))
        pila = [(P[s][0], tuple(sum(a[z] for z in P[s][1][j]) for j in o)) for s, o in enumerate(ords)]
        malos += not anidada(pila, a)
    return malos


PROF = int(os.environ.get("PROF_ARBOL", "4"))
DESDE = int(os.environ.get("DESDE_GEO", "0"))
MAX_AUT = int(os.environ.get("MAX_AUT", "0"))
PARTE = int(os.environ.get("PARTE", "0"))
PARTES = int(os.environ.get("PARTES", "1"))
FALTAN = None
if os.environ.get("SOLO_FALTAN"):
    FALTAN = set(json.load(open(os.environ["SOLO_FALTAN"]))["faltan"])


def tratar(m, R, rango, r, rng, gi):
    pr = sorted(range(m), key=lambda x: rango[x])
    otros = tabla_rectas(m, R)
    t = otros[pr[0]][pr[1]]
    pa = [t[0]] if t else [pr[0], pr[1]]
    from dominio import Limite
    for p1 in pa + [p for p in pr[::-1] if p not in pa]:
        try:
            ok = pila_uniforme(pisos_de_orden(m, R, orden_r1_rangos(m, R, rango, p1)), rango, tope=50000) is not None
        except Limite:
            r["topes"] = r.get("topes", 0) + 1
            ok = False
        if ok:
            r["uniformes"] += 1
            return
    print("SIN HOJA", gi, rango, flush=True)
    arbol = certificar(m, R, rango, prof=PROF)
    if arbol is None:
        r["sin_certificado"].append({"geo": gi, "rectas": R, "rango": rango})
        print("SIN CERTIFICADO", gi, R, rango, flush=True)
        return
    r["con_cortes"] += 1
    r["hojas_max"] = max(r["hojas_max"], hojas(arbol))
    malos = control(m, R, rango, arbol, rng)
    r["control_malos"] += malos
    if len(r["arboles"]) < 3000:
        r["arboles"].append({"geo": gi, "rango": rango, "arbol": a_lista(arbol)})


def main():
    modo = sys.argv[1]
    rng = random.Random(1)
    r = {"modo": " ".join(sys.argv[1:]), "ordenes": 0, "uniformes": 0, "con_cortes": 0, "hojas_max": 0,
         "control_malos": 0, "sin_certificado": [], "arboles": []}
    t0 = time.time()
    if modo == "orbitas_ag23":
        m, R = geometrias("ag23")
        reps = json.load(open(os.path.join(AQUI, "registros", "unif_ag23_orbitas.json")))
        # todos los representantes: los 840
        from unif_ag23_orbitas import reps as todos  # noqa: F401
        for rango in todos:
            r["ordenes"] += 1
            tratar(m, R, rango, r, rng, 0)
        nombre = os.path.join(AQUI, "registros", "cono_ag23_orbitas.json")
    elif modo == "orbitas_cat":
        # Un representante por orbita del grupo de automorfismos de cada geometria.
        # Un automorfismo que fija un orden de rangos fija todos los puntos: cada orbita tiene |Aut| ordenes.
        m = int(sys.argv[2])
        min_aut = int(sys.argv[3]) if len(sys.argv) > 3 else 1
        geos = [[tuple(L) for L in b] for b in catalogo(m) if all(len(L) <= 3 for L in b) and rango3(m, b)]
        sufijo = "" if min_aut == 1 else "_aut%d" % min_aut
        if MAX_AUT:
            sufijo += "_max%d" % MAX_AUT
        if PARTES > 1:
            sufijo += "_p%d_%d" % (PARTE, PARTES)
        if FALTAN is not None:
            sufijo += "_reanudado"
        nombre = os.path.join(AQUI, "registros", "cono_orbitas_cat_%d%s.json" % (m, sufijo))
        r["por_geometria"] = []
        for gi, R in enumerate(geos):
            lineas = {frozenset(L) for L in R}
            grado = [sum(x in L for L in R) for x in range(m)]
            aut = [g for g in itertools.permutations(range(m))
                   if all(grado[g[x]] == grado[x] for x in range(m))
                   and all(frozenset(g[x] for x in L) in lineas for L in R)]
            if len(aut) < min_aut or gi < DESDE or (MAX_AUT and len(aut) > MAX_AUT) or gi % PARTES != PARTE:
                continue
            if FALTAN is not None and gi not in FALTAN:
                continue
            visto = set()
            orb = 0
            for perm in itertools.permutations(range(m)):
                if perm in visto:
                    continue
                for g in aut:
                    # g lleva el punto x al punto g[x]; el orden transformado da a g[x] el rango de x
                    nuevo = [0] * m
                    for x in range(m):
                        nuevo[g[x]] = perm[x]
                    visto.add(tuple(nuevo))
                orb += 1
                r["ordenes"] += 1
                tratar(m, R, list(perm), r, rng, gi)
            assert orb * len(aut) == len(visto)
            r["por_geometria"].append({"geo": gi, "aut": len(aut), "orbitas": orb, "ordenes_cubiertos": len(visto)})
            r["seg"] = round(time.time() - t0, 1)
            json.dump(r, open(nombre, "w"))
    elif modo == "azar":
        n, sem = int(sys.argv[3]), int(sys.argv[4])
        rng2 = random.Random(sem)
        if sys.argv[2].isdigit():
            m = int(sys.argv[2])
            geos = [[tuple(L) for L in b] for b in catalogo(m) if all(len(L) <= 3 for L in b) and rango3(m, b)]
        else:
            m, R0 = geometrias(sys.argv[2])
            geos = [R0]
        nombre = os.path.join(AQUI, "registros", "cono_azar_%s_%d.json" % (sys.argv[2], sem))
        for i in range(n):
            gi = rng2.randrange(len(geos))
            rango = list(range(m))
            rng2.shuffle(rango)
            r["ordenes"] += 1
            tratar(m, geos[gi], rango, r, rng, gi)
            if i % 500 == 499:
                r["seg"] = round(time.time() - t0, 1)
                json.dump(r, open(nombre, "w"))
    else:
        m, parte, partes = map(int, sys.argv[2:5])
        geos = [[tuple(L) for L in b] for b in catalogo(m) if all(len(L) <= 3 for L in b) and rango3(m, b)]
        nombre = os.path.join(AQUI, "registros", "cono_cat_%d_%d_%d.json" % (m, parte, partes))
        for gi, R in enumerate(geos):
            if gi % partes != parte:
                continue
            for perm in itertools.permutations(range(m)):
                r["ordenes"] += 1
                tratar(m, R, list(perm), r, rng, gi)
            r["seg"] = round(time.time() - t0, 1)
            json.dump(r, open(nombre, "w"))
    r["seg"] = round(time.time() - t0, 1)
    json.dump(r, open(nombre, "w"))
    print({k: (len(v) if isinstance(v, list) else v) for k, v in r.items()})


if __name__ == "__main__":
    main()
