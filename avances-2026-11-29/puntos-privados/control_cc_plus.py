#!/usr/bin/env python3
"""
Verificacion reproducible del Teorema CC+ (calendarios debilmente comparables, CLASE_C.md §5 bis):
  1. Ejemplo explicito de 11 puntos (3 libres + 8 cabezas) con empates en alpha, en beta y dobles;
     supera la cota maxima de 6 cabezas (9 puntos) del Teorema CC estricto con 3 libres.
     Verificado por control_cc.chequea (PG=True, ternas exactas, celdas vacias).
  2. Prueba de estres sobre 100 calendarios debilmente comparables al azar (3 a 5 libres, 6 a 12 cabezas)
     con empates simples y dobles.
"""
import os
import random
import sys
from fractions import Fraction as F
from math import lcm

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, "..", "arreglos"))
import control_cc


def verify_11pt_example():
    print("1. Ejemplo explicito CC+ de 11 puntos (3 libres + 8 cabezas):")
    triples = [
        (0, 1, 3),  # (0, 1)
        (1, 2, 4),  # (1, 2)
        (0, 2, 5),  # (0, 2)
        (3, 5, 6),  # empate alpha=0: T3 > T5
        (5, 4, 7),  # empate beta=2:  T5 < T4
        (6, 7, 8),  # doble empate (0,2): T3+T6 > T5+T7 y T5+T6 < T4+T7
        (3, 7, 9),  # empate alpha=0: T3 > T5+T7
        (6, 4, 10), # empate beta=2:  T5+T6 < T4
    ]
    # Comprobar espacio lineal (ningun par repetido)
    pairs = set()
    for a, b, c in triples:
        for u, v in [(a, b), (a, c), (b, c)]:
            pr = (min(u, v), max(u, v))
            assert pr not in pairs
            pairs.add(pr)

    pasos = [("L",), ("L",), ("L",)] + [("C", P, Q) for P, Q, _ in triples]
    B = 10
    T = {
        3: F(1, 3), 4: F(1, 4), 5: F(1, 17), 6: F(1, 23),
        7: F(1, 29), 8: F(1, 31), 9: F(1, 37), 10: F(1, 41),
    }
    assert sum(T.values()) < 1
    assert T[3] > T[5] + T[7]
    assert T[5] + T[6] < T[4]

    pts = {0: (F(B**0), F(-B**0)), 1: (F(B**1), F(-B**1)), 2: (F(B**2), F(-B**2))}
    for P, Q, h in triples:
        assert pts[P][0] < pts[Q][0] and pts[P][1] > pts[Q][1]
        pts[h] = (pts[P][0] - T[h], pts[Q][1] - T[h])

    den = 1
    for p in pts.values():
        den = lcm(den, p[0].denominator, p[1].denominator)
    apices = [(int(pts[i][0] * den), int(pts[i][1] * den)) for i in range(11)]
    control_cc.chequea(apices, pasos, "CC+ 11-pt (3 libres + 8 cabezas)")
    print(f"   denominador comun={den}, 8 ternas exactas, PG=True.")


def stress_test_cc_plus(n_trials=100):
    print(f"\n2. Prueba de estres CC+ ({n_trials} calendarios debilmente comparables al azar):")
    rng = random.Random(20261129)
    passed = 0
    single_ties = 0
    double_ties = 0
    for trial in range(n_trials):
        nf = rng.randint(3, 5)
        n_heads = rng.randint(6, 12)
        raw_T = [rng.randint(1, 100000) for _ in range(n_heads)]
        tot = sum(raw_T) + rng.randint(1000, 10000)
        T_map = {nf + k: F(raw_T[k], tot) for k in range(n_heads)}
        B_val = 10
        ab = {i: (i, i) for i in range(nf)}
        coords = {i: (F(B_val**i), F(-B_val**i)) for i in range(nf)}
        used_pairs = set()
        trs = []
        for k in range(n_heads):
            h = nf + k
            cands, tie_cands = [], []
            for P in range(h):
                for Q in range(h):
                    if P == Q or (min(P, Q), max(P, Q)) in used_pairs:
                        continue
                    if ab[P][0] <= ab[Q][0] and ab[P][1] <= ab[Q][1]:
                        if coords[P][0] < coords[Q][0] and coords[P][1] > coords[Q][1]:
                            if ab[P][0] == ab[Q][0] or ab[P][1] == ab[Q][1]:
                                tie_cands.append((P, Q))
                            else:
                                cands.append((P, Q))
            pool = tie_cands if (tie_cands and rng.random() < 0.85) else (cands or tie_cands)
            if not pool:
                break
            P, Q = rng.choice(pool)
            if ab[P][0] == ab[Q][0] and ab[P][1] == ab[Q][1]:
                double_ties += 1
            elif ab[P][0] == ab[Q][0] or ab[P][1] == ab[Q][1]:
                single_ties += 1
            ab[h] = (ab[P][0], ab[Q][1])
            coords[h] = (coords[P][0] - T_map[h], coords[Q][1] - T_map[h])
            used_pairs.add((min(P, Q), max(P, Q)))
            used_pairs.add((min(P, h), max(P, h)))
            used_pairs.add((min(Q, h), max(Q, h)))
            trs.append((P, Q, h))
        m_pts = nf + len(trs)
        den = 1
        for i in range(m_pts):
            den = lcm(den, coords[i][0].denominator, coords[i][1].denominator)
        ap = [(int(coords[i][0] * den), int(coords[i][1] * den)) for i in range(m_pts)]
        xs = [x for x, y in ap]
        ys = [y for x, y in ap]
        ds = [x - y for x, y in ap]
        pg = len(set(xs)) == m_pts and len(set(ys)) == m_pts and len(set(ds)) == m_pts
        found_trs = set()
        for i in range(m_pts):
            for j in range(i + 1, m_pts):
                xi, yi = ap[i]
                xj, yj = ap[j]
                dx, dy = xj - xi, yj - yi
                if dx > 0 and dy < 0: vx, vy = xi, yj
                elif dx < 0 and dy > 0: vx, vy = xj, yi
                elif dx > 0 and dy > 0 and dx < dy: vx, vy = xj, yi + dx
                elif dx > 0 and dy > 0 and dx > dy: vx, vy = xi - yi + yj, yj
                elif dx < 0 and dx > dy: vx, vy = xi, yj - dx
                else: vx, vy = xj - yj + yi, yi
                for k in range(j + 1, m_pts):
                    xk, yk = ap[k]
                    if (vy == yk and vx <= xk) or (vx == xk and vy <= yk) or (vx - vy == xk - yk and vx >= xk):
                        found_trs.add(frozenset([i, j, k]))
        assert pg and found_trs == {frozenset(t) for t in trs}, f"Fallo en trial {trial}"
        passed += 1
    print(f"   [OK] {passed}/{n_trials} pasaron (empates simples={single_ties}, empates dobles={double_ties}).")


if __name__ == "__main__":
    verify_11pt_example()
    stress_test_cc_plus(100)
    print("\nCONTROL CC+ COMPLETO SIN FALLAS.")
