"""Caza de contraejemplos a la conjetura de la pared (I1).

Modo "densos": espacios de 11 a 16 puntos dentro de PG(2,4) y PG(2,5), con p en
3 a 6 rectas largas. Se toman casi todos los puntos de esas rectas y pocos mas.
Modo "planos": planos de orden 7 y 8 con puntos del infinito o recortes.
Para cada perfil nuevo: busqueda exacta (orden decreciente, 300.000 nodos);
si no alcanza, programacion entera (ordenes decreciente y creciente, todas las masas finales).
Un "no" en todos los ordenes de rayos y masas finales seria un contraejemplo a I1.
Uso: python3 caza.py densos SEMILLA N | planos
"""
import contextlib
import io
import json
import random
import sys
import time

import grandes as G
import nucleo as K
from milp_i1 import i1_milp, verificar_i1_comps


def decide(m, R, p, tiempo=120, ordenes_todos=False):
    rayos, ext = K.perfil(m, R, p)
    W = sum(rayos)
    sizes = K.lineas_Q(rayos, ext)
    for o in (tuple(sorted(rayos, reverse=True)), tuple(sorted(rayos))):
        try:
            fl = K.buscar_fina(W - 1, K.cortes(o), K.objetivo_fino_unitario(sizes),
                               K.cota_fina_unitaria(sizes, W), limite=300000)
        except TimeoutError:
            fl = None
        if fl is not None:
            return "si", [tuple(o)] + [tuple(c) for c in fl], "profundidad"
    ords = K.ordenes(rayos) if ordenes_todos else [tuple(sorted(rayos, reverse=True)), tuple(sorted(rayos))]
    estados = []
    for o in ords:
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            r = i1_milp(m, R, p, tiempo=tiempo, orden=o)
        if r:
            return "si", r[1], "entera"
        estados.append(buf.getvalue())
    return ("?" if any("?" in s for s in estados) else "no"), estados, "entera"


def densos(rng, q):
    pts, R = G.pg(q)
    M = len(pts)
    p = rng.randrange(M)
    por_p = [L for L in R if p in L]
    k = rng.randint(3, min(6, len(por_p)))
    elegidas = rng.sample(por_p, k)
    sub = {p}
    for L in elegidas:
        otros = [x for x in L if x != p]
        sub.update(rng.sample(otros, rng.randint(max(2, len(otros) - 1), len(otros))))
    resto = [x for x in range(M) if x not in sub]
    objetivo = rng.randint(11, 16)
    while len(sub) < objetivo and resto:
        sub.add(resto.pop(rng.randrange(len(resto))))
    sub = sorted(sub)
    if len(sub) > 16:
        sub = sorted([p] + rng.sample([x for x in sub if x != p], 15))
    m, R2 = G.restringir(M, R, sub)
    return m, R2, sub.index(p)


def main():
    modo = sys.argv[1]
    res = {"si": 0, "no": [], "?": [], "verif_mal": 0}
    vistos = set()
    casos = []
    if modo == "densos":
        rng = random.Random(int(sys.argv[2]))
        N = int(sys.argv[3])
        for _ in range(N):
            q = rng.choice([4, 5])
            m, R, p = densos(rng, q)
            if not G.no_colineal(m, R):
                continue
            casos.append(("PG(2,%d)[%d]" % (q, m), m, R, p))
    else:
        for q in (7, 8):
            pts, R = G.pg(q)
            M = len(pts)
            L0 = R[0]
            resto = [x for x in range(M) if x not in L0]
            for c in range(0, q + 1, max(1, q // 4)):
                m, R2 = G.restringir(M, R, resto + list(L0[:c]))
                casos.append(("AG(2,%d)+%dinf" % (q, c), m, R2, None))
            m, R2 = G.restringir(M, R, list(range(1, M)))
            casos.append(("PG(2,%d)-p" % q, m, R2, None))
            m, R2 = G.restringir(M, R, [x for x in range(M) if x not in R[1][:3]])
            casos.append(("PG(2,%d)-3col" % q, m, R2, None))
    for nom, m, R, p0 in casos:
        ps = [p0] if p0 is not None else list(range(m))
        for p in ps:
            pf = K.perfil(m, R, p)
            if pf in vistos:
                continue
            vistos.add(pf)
            if sum(1 for g in pf[0] if g >= 3) < 3 and modo == "densos":
                continue
            t0 = time.time()
            est, cert, via = decide(m, R, p, ordenes_todos=(m <= 16))
            if est == "si":
                res["si"] += 1
                if m <= 30:
                    ok, msg = verificar_i1_comps(m, R, p, cert, pesos_a=(1, 4))
                    if not ok:
                        res["verif_mal"] += 1
                        print("VERIF MAL", nom, p, msg, flush=True)
            else:
                res[est].append({"nom": nom, "m": m, "p": p, "rectas": [L for L in R if len(L) >= 3],
                                 "rayos": pf[0]})
                print("ATENCION", est, nom, p, pf[0], flush=True)
            print(nom, m, p, pf[0], est, via, round(time.time() - t0, 1), flush=True)
    print("RESUMEN", modo, "si", res["si"], "no", len(res["no"]), "indeciso", len(res["?"]),
          "verif mal", res["verif_mal"])
    json.dump(res, open("registros/caza_%s_%s.json" % (modo, sys.argv[2] if len(sys.argv) > 2 else ""), "w"),
              default=str)


if __name__ == "__main__":
    main()
