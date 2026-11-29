"""Teorema 17 en su forma general: T-torres al azar (no sólo mixtas) con (D) y (E).
También cuenta T-torres que violan (E) sólo en j_s = lambda_s y prueba si el pegado falla
(para ver que (E) no es superflua).
Uso: python3 p2_test5.py mmin mmax frac torres_por_par semilla
"""
import sys, random
from collections import Counter
from p2_core import *

mmin, mmax, frac, ntor, seed = int(sys.argv[1]), int(sys.argv[2]), float(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5])
rng = random.Random(seed)


def torre_azar(gT, rng):
    ms = Counter()
    for g in gT:
        for v in range(g):
            ms[v] += 1
    tot = sum(ms.values())
    for _ in range(200):
        rest = Counter(ms)
        seq = []
        prev = None
        ok = True
        while len(seq) < tot:
            cand = [v for v in rest if rest[v] > 0 and (prev is None or v >= prev - 1)]
            if not cand:
                ok = False
                break
            v = rng.choice(cand)
            seq.append(v)
            rest[v] -= 1
            prev = v
        if ok and seq[-1] == 0 and es_T_torre(seq, gT):
            return seq
    return None


st = Counter()
for m in range(mmin, mmax + 1):
    for rectas in catalogo(m):
        for p in range(m):
            if rng.random() > frac:
                continue
            Wq, rsQ, idx = Q_rectas(m, rectas, p)
            if any(len(L) == Wq for L in rsQ):
                continue
            rayos, exts = datos(m, rectas, p)
            W = m - 1
            Kmax = max(len(L) for L in rsQ)
            L0 = rng.choice([L for L in rsQ if len(L) == Kmax])
            cads, kQ, R, JQ = dprima_Q(Wq, rsQ, L0)
            if cads is None:
                st["D' falla"] += 1
                continue
            lam = lambdas(kQ, R)
            pisos = pila_de_cadenas(cads, Wq, kQ, designada=0 if cads else None, rng=random.Random(1))
            mu = [c[-1] for c in pisos]
            hQ = h_dual_bases(Wq, rsQ, [1] * Wq)
            Gq = ideal_de_pisos(pisos)
            assert verificar(Gq, hQ, Wq - 3) == "ok"
            g = [len(r) for r in rayos]
            hs = {}
            for _ in range(ntor):
                f = rng.choice([i for i in range(len(g)) if g[i] <= Kmax])
                gT = g[:f] + g[f + 1:]
                js = torre_azar(gT, rng)
                if js is None:
                    continue
                D = all(js[s] <= lam[s] for s in range(min(kQ, len(js))))
                defect = [s for s in esquinas(js) if js[s - 1] > 0]
                Eok = all(js[s - 1] >= 2 and s <= kQ and js[s - 1] == lam[s - 1] for s in defect)
                # (G1),(G2) reales
                B = tablero_B(W, js)
                C = {(y, z) for (x, y, z) in Gq if x == 0}
                G1 = C <= B
                maxB = [(y, z) for (y, z) in B if (y + 1, z) not in B and (y, z + 1) not in B]
                G2 = all((y, z) in C for (y, z) in maxB if y + z < W - 2)
                clave = ("DE" if (D and Eok) else "noDE") + ("_G" if (G1 and G2) else "_noG")
                st[clave] += 1
                if D and Eok and not (G1 and G2):
                    print("DE pero no G", m, p, js, lam, mu)
                if not (G1 and G2) and not (D and Eok):
                    pass
                if (D and Eok) or (G1 and G2) or rng.random() < 0.05:
                    a = rng.choice([1, 2, 3])
                    if a not in hs:
                        pes = [1] * m
                        pes[p] = a
                        hs[a] = h_dual_bases(m, rectas, pes)
                    v = verificar(pegar(B, Gq, a), hs[a], W + a - 3)
                    st[clave + "_peg_" + v[:6]] += 1
                    if (D and Eok) and v != "ok":
                        print("FALLA T17", m, p, js, lam, v)
    print(m, dict(st), flush=True)
