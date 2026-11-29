"""Los dos pares de PG(2,8) que resisten a los ataques por ejes (43 y 48 puntos).

Regla A: D' fijo + muescas. Si falla, regla B (pila real fina con recta final por p) con limite.
Verifica T^(a-1) contra la formula de rectas para a = 1..5 y (C1) mas seccion de forma exacta.
"""
import json
import sys
import time
from base import filas_dprima, ideal_pila, camino, inflar, prueba, rango2, RAIZ
import geom
from muescas import buscar, palabra, hilb_rapido, h_formula
from regla import pila_real

arch = sys.argv[1] if len(sys.argv) > 1 else RAIZ + "/avances-2026-11-29/pared/registros/caza_union_52_resisten.json"
casos = json.load(open(arch))
if isinstance(casos, dict):
    casos = [casos]
for cs in casos:
    t0 = time.time()
    m = int(cs["m"])
    R = json.loads(cs["R"]) if isinstance(cs["R"], str) else cs["R"]
    p = int(cs["p"])
    big = [tuple(L) for L in R if len(L) >= 3]
    g = geom.Geo(m, big, [1] * m)
    rectas = [tuple(sorted(L)) for L in g.lines]
    ry = sorted((len(L) - 1 for L in rectas if p in L), reverse=True)
    K = max(len(L) for L in big)
    rows = filas_dprima(m, big)
    print("m", m, "p", p, "K", K, "rayos", ry, "pisos de D'", len(rows), flush=True)
    r = buscar(rows, ry, limite=2000000) if (K - 1) in ry else None
    modo = "A"
    if not isinstance(r, list):
        print("  regla A:", r, flush=True)
        modo = None
        for L in sorted([L for L in rectas if p in L], key=len, reverse=True):
            rb = pila_real(g, p, L, "B", limite=20000)
            if rb is not None:
                rows, r = rb
                modo = "B"
                break
    if modo is None:
        print("  sin regla", round(time.time() - t0, 1), flush=True)
        continue
    print("  regla", modo, "muescas (j, valor):", r, flush=True)
    G = ideal_pila(rows)
    T = [x for x in G if sum(x) == m - 3]
    P = camino(palabra(rows, r), 2)
    ok_teo = prueba(P, G, T, rango2(ry))
    oks = []
    for a in range(1, 6):
        pes = [1] * m
        pes[p] = a
        oks.append(hilb_rapido(inflar(P, T, a - 1)) == h_formula(m, rectas, pes))
    print("  (C1) y seccion exactas:", ok_teo, "| h de S(a) para a=1..5:", oks, "seg", round(time.time() - t0, 1), flush=True)
