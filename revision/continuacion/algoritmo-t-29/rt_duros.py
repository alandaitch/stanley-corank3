# Corolario 30: reconstruccion propia de los pares de 43 y 48 puntos, (B''), T, pared, ideal contra h.
import sys, json, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rt_lib import *

BASE = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..'))

def analizar(nombre, S, lines, p, aa=(1, 2)):
    print("=====", nombre, "m =", len(S))
    assert check_linear_space(S, lines), "no es espacio lineal"
    g, ells = perfil(S, lines, p)
    W, e, H, J, E = datos(g, ells)
    from collections import Counter
    print("rayos", g, "W", W)
    print("exteriores", sorted(Counter(ells).items(), reverse=True), "e", e, "H", H, "J", J)
    print("E", E)
    gL = g[0]
    T = torre(g, gL)
    k, Z, Hs = T['k'], T['Z'], T['Hs']
    h = len(Z)
    filas = filas_de(Hs)
    print("k", k, "Z", sorted(Z, reverse=True), "h", h, "g2", g[1])
    print("filas de long k:", filas.count(k), " total filas", len(filas))
    # (N1)-(N3)
    N1 = k >= h + J + 1
    N2 = all(filas[j] >= k - j for j in range(J + 1))
    beta = [E[i] - (E[i + 1] if i + 1 < J else 0) for i in range(J)]
    N3 = True
    for i in range(2, J + 1):
        okv = any(E[i - 1] - k <= comb(v, 2) - i * v for v in range(1, beta[i - 2] + 1))
        N3 = N3 and okv
    print("N1", N1, "N2", N2, "N3", N3, "decrec", all(E[i] > E[i + 1] for i in range(J - 1)), "E_J>0", E[-1] > 0)
    area = sum(Hs)
    print("area", area, "2E1+...+e", 2 * E[0] + sum(E[1:]) + e)
    q1, W1, delta = primera_ronda(k, filas, E)
    ok2, pide2 = Bpp(k, h, J, E, e, q1, W1, delta)
    ok1, pide1 = Bprima(k, h, J, e, q1, W1)
    print("q1", q1, "W1", W1, "delta", delta, "(B'') pide", pide2, "vale", ok2, "| (B') pide", pide1, "vale", ok1)
    ok, cad, info = algT(k, filas, E)
    D = sum(r['u0u1'] + r['regcharge'] + r['exw'] for r in info)
    print("T termina", ok, "rondas", len(info), "niveles activos", [r['p'] for r in info], "desperdicio", D)
    for r in info:
        print("   p=%d q=%d u1=%d u0u1=%d reg=%d exw=%d exits=%s libres=%d" % (r['p'], r['q'], r['u'][1], r['u0u1'], r['regcharge'], r['exw'], r['exits'], r['free']))
    if not ok:
        return
    c_ok, msg = check_chains(k, Hs, cad, E)
    print("cadenas (C1),(C2):", c_ok, msg, "num cadenas", len(cad))
    om = pared(k, Hs, cad)
    p_ok, msg = check_pared(Hs, om, ells)
    print("pared (P1)-(P3):", p_ok, msg)
    for a in aa:
        n = W + a
        piles = [om[s] + [a + T['j'][s]] for s in range(k)]
        closed, pure, hil = ideal_hilbert(piles, n)
        hd = h_dual(S, lines, p, a)
        print("a=%d: cerrado %s puro %s hilbert==h %s  (h_1=%d, h_fin=%d, len %d/%d)" % (a, closed, pure, hil == hd, hd[1], hd[-1], len(hil), len(hd)))
    return dict(k=k, h=h, J=J, E=E, e=e, q1=q1, W1=W1, delta=delta, pide=pide2)

if __name__ == "__main__":
    pts, lines, idx = pg2_8()
    # par de 43: p, vertices A, B, C en un marco
    P = idx[(0, 0, 1)]
    A = idx[(1, 0, 0)]
    B = idx[(0, 1, 0)] if (0, 1, 0) in idx else None
    # (0,1,0) no esta normalizado en mi lista: lo buscamos
    def find(v):
        for i, Q in enumerate(pts):
            # proporcionales en GF(8): comparar por producto cruz nulo
            pass
        return None
    def line_through(i, j):
        for L in lines:
            if i in L and j in L:
                return L
    # puntos: P=(0,0,1), A=(1,0,0), B=(0,1,0) -> en mi lista es (0,1,0) con z=0: (x,1,0) con x=0
    B = idx[(0, 1, 0)]
    C = idx[(1, 1, 1)]
    S = set()
    for X in (A, B, C):
        S |= line_through(P, X)
    S |= line_through(A, B) | line_through(B, C) | line_through(C, A)
    sub = restrict(lines, S)
    r43 = analizar("par 43 (construido en PG(2,8))", S, sub, P)
    # par de 48: desde el registro de pared (sus rectas) y control de que es espacio lineal
    d = json.load(open(os.path.join(BASE, 'avances-2026-11-29/pared/registros/caza_union_52_resisten.json')))
    for ent in d:
        R = [frozenset(L) for L in ent['R']]
        m = ent['m']
        Sx = set(range(m))
        # p: buscar clave
        pk = ent.get('p', None)
        print("claves", list(ent.keys()))
        if pk is None:
            # p = punto en la mayor cantidad de rectas de 9
            pk = max(Sx, key=lambda x: sum(1 for L in R if x in L and len(L) == 9))
        # agregar rectas de dos puntos faltantes
        cov = set()
        for L in R:
            for a_, b_ in combinations(sorted(L), 2):
                cov.add((a_, b_))
        R2 = list(R) + [frozenset((a_, b_)) for a_, b_ in combinations(range(m), 2) if (a_, b_) not in cov]
        analizar("registro pared m=%d p=%d" % (m, pk), Sx, R2, pk)
