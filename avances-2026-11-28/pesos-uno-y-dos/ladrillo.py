# Teorema 10.1 (primer ladrillo): N = S[2] con un punto x de peso uno.
# Base: dilatación de D' para S-x, con la cadena 1 primero. Se inserta x apilando
# en la coordenada 1, cuya sección tiene la holgura del primer ladrillo.
import sys, random
from nucleo import *
from dprima import profile, dprime_chains
from insercion import base_dilated, insert, sub_geo
def q1(S_pts, G):
    lines = sub_geo(G, S_pts)
    H = Geo(S_pts, lines, {p: 1 for p in S_pts})
    n, K, sec = profile(H); k = n - K
    J = max([m - 2 for m in sec], default=0)
    R = [sum(max(m - 1 - i, 0) for m in sec) for i in range(J + 1)]
    return sum(1 for i in range(1, J + 1) if R[i] >= k), K
def condition(G, x):
    rest = [p for p in G.pts if p != x]
    qq, K = q1(rest, G)
    gs = sorted(len(L) - 1 for L in G.lines if x in L)
    return gs[-1] <= K and all(g <= qq + 2 for g in gs[:-1]), qq
def run(G, x):
    rest = [p for p in G.pts if p != x]
    w = {p: 2 for p in G.pts}; w[x] = 1
    N = G.reweight(w)
    cert = base_dilated(N, rest)
    c2 = insert(cert, N, rest, x, first_stack=1)
    if c2 is None: return "seccion"
    return check_ideal(c2.mons, target_h(N))[1]
if __name__ == "__main__":
    for q in (3, 5, 7):
        P, lines = pg_lines(q); G = geo_pg_subset(q, list(range(len(P))))
        ok, qq = condition(G, 0)
        print("PG(2,%d) menos un punto simple:" % q, "condicion", ok, "q1", qq, "->", run(G, 0), flush=True)
