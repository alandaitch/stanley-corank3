"""Familia de seis rectas en PG(2,q): tres rectas por p y un triangulo con un vertice en cada una.
Corre la regla B y muestra la pila hallada (centros por recta, filas)."""
import sys, time, itertools
from base import ideal_pila, camino, inflar, RAIZ
import geom
from muescas import palabra, hilb_rapido, h_formula
from regla import pila_real
sys.path.insert(0, RAIZ + "/avances-2026-11-29/rayos")
import grandes as GR

def familia(q):
    m, R = GR.plano_proyectivo(q)
    F = GR.GF(q)
    # puntos: indices de plano_proyectivo: (1,x,y) -> x*q+y ; (0,1,y) -> q*q+y ; (0,0,1) -> q*q+q
    p = 0                       # (1,0,0)
    A, B, C = q * q + q, q * q, q + 1  # (0,0,1), (0,1,0), (1,1,1)
    lin = lambda u, v: [L for L in R if u in L and v in L][0]
    seis = [lin(p, A), lin(p, B), lin(p, C), lin(A, B), lin(B, C), lin(C, A)]
    pts = sorted(set(x for L in seis for x in L))
    m2, R2 = GR.restringir(R, pts)
    return m2, R2, pts.index(p), [tuple(sorted(pts.index(x) for x in L)) for L in seis]

if __name__ == "__main__":
    lim = int(sys.argv[1])
    for q in map(int, sys.argv[2:]):
        t0 = time.time()
        m, R, p, seis = familia(q)
        big = [tuple(L) for L in R if len(L) >= 3]
        g = geom.Geo(m, big, [1] * m)
        rectas = [tuple(sorted(L)) for L in g.lines]
        ry = sorted((len(L) - 1 for L in rectas if p in L), reverse=True)
        print("q", q, "n", m, "rayos", ry, flush=True)
        for L in sorted([L for L in rectas if p in L], key=len, reverse=True)[:1]:
            rb = pila_real(g, p, L, "B", limite=lim)
            if not rb:
                print("  sin pila", round(time.time() - t0, 1)); continue
            rows, r = rb
            G = ideal_pila(rows); T = [x for x in G if sum(x) == m - 3]
            P = camino(palabra(rows, r), 2)
            oks = []
            for a in range(1, 6):
                pes = [1] * m; pes[p] = a
                oks.append(hilb_rapido(inflar(P, T, a - 1)) == h_formula(m, rectas, pes))
            print("  h a=1..5:", oks, "seg", round(time.time() - t0, 1))
            print("  posiciones del bloque de p:", [j for j, _ in r])
            for z, row in enumerate(rows): print("   ", z, row)
