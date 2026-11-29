"""Regla B con orden de torre (centros por recta de p; bloque de p primero o ultimo) en casos grandes."""
import json, sys, time, random
from base import ideal_pila, camino, inflar, RAIZ
import geom
from muescas import palabra, hilb_rapido, h_formula
from regla import pila_real
sys.path.insert(0, RAIZ + "/avances-2026-11-29/rayos")
import grandes as GR
def correr(nombre, m, R, p, limite):
    t0 = time.time()
    big = [tuple(L) for L in R if len(L) >= 3]
    g = geom.Geo(m, big, [1] * m)
    rectas = [tuple(sorted(L)) for L in g.lines]
    ry = sorted((len(L) - 1 for L in rectas if p in L), reverse=True)
    for L in sorted([L for L in rectas if p in L], key=len, reverse=True)[:2]:
        rb = pila_real(g, p, L, "B", limite=limite, torre=True)
        if rb:
            rows, r = rb
            G = ideal_pila(rows); T = [x for x in G if sum(x) == m - 3]
            P = camino(palabra(rows, r), 2)
            oks = []
            for a in range(1, 6):
                pes = [1] * m; pes[p] = a
                oks.append(hilb_rapido(inflar(P, T, a - 1)) == h_formula(m, rectas, pes))
            js = [j for j, _ in r]
            print(nombre, "n", m, "rayos", ry, "recta final", len(L), "posiciones del bloque de p", js[:12], "...",
                  "h a=1..5:", oks, "seg", round(time.time() - t0, 1), flush=True)
            return
    print(nombre, "n", m, "rayos", ry, "sin pila (limite)", round(time.time() - t0, 1), flush=True)
if __name__ == "__main__":
    lim = int(sys.argv[2])
    if sys.argv[1] == "resisten":
        for cs in json.load(open(RAIZ + "/avances-2026-11-29/pared/registros/caza_union_52_resisten.json")):
            correr("resiste", int(cs["m"]), json.loads(cs["R"]), int(cs["p"]), lim)
    else:
        for q in map(int, sys.argv[3:]):
            m, R = GR.plano_proyectivo(q); correr("PG(2,%d)" % q, m, R, 0, lim)
            m, R = GR.plano_afin(q, 0); correr("AG(2,%d)" % q, m, R, 0, lim)
