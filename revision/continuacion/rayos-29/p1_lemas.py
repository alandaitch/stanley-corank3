"""Controles de los Lemas 5, 8 y 11 y del Corolario 12 sobre el catálogo (todo p, todo rayo L).

- Lema 5 (a)(b)(c) para todo L; (d) para L rayo mayor.
- Lema 8 instrumentado: en cada ronda de T, nivel i>=2 activo con nu_i>0 => nu_{i-1}>nu_i
  (L rayo mayor; sin pedir (B), como dice el enunciado). Se corta en la primera falla de filas.
- Lema 11 (i)(ii)(iii) para L rayo mayor y H>=3; Corolario 12: W>=3H(H-1) => (B).
Uso: python3 p1_lemas.py mmin mmax
"""
import sys, os, pickle
from math import comb
from p1_lib import *
from p1_algT import datos, presupuesto_B

BASE = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", ".."))


def T_instrumentado(d):
    k, J = d["k"], d["J"]
    if J <= 0:
        return None
    free = sorted(d["filas"], reverse=True)
    nu = [None] + [d["E"][i] for i in range(1, J + 1)]
    p = J
    while True:
        if all(nu[i] == 0 for i in range(1, p + 1)):
            return None
        for i in range(2, p + 1):
            if nu[i] > 0 and not nu[i - 1] > nu[i]:
                return "Lema8 falla nivel %d nu=%s" % (i, nu[1:p + 1])
        if len(free) <= p:
            return None
        fp = free[p]
        u = [min(k, fp + p - i) for i in range(p + 1)]
        q = 0
        while q + 1 <= p and nu[q + 1] >= u[q + 1]:
            q += 1
        for i in range(1, q + 1):
            nu[i] -= u[i]
        if q > 0:
            free = free[q + 1:]
        for i in range(q + 1, p + 1):
            if nu[i] > 0:
                for _ in range(2 if i == 1 else 1):
                    cand = [x for x in free if x >= nu[i]]
                    if not cand:
                        return None
                    free.remove(min(cand))
                nu[i] = 0
        p = q
        if p == 0:
            return None


mmin, mmax = int(sys.argv[1]), int(sys.argv[2])
cat = pickle.load(open(os.path.join(BASE, "catalog3_10.pkl"), "rb"))
st = dict(casos=0, l5=0, l8=0, l11=0, c12_hip=0, c12=0)
for m in range(mmin, mmax + 1):
    for big in cat[m]:
        if any(len(L) == m for L in big):
            continue
        rectas = completar(m, [list(L) for L in big])
        W = m - 1
        for p in range(m):
            rayos = [R for R in rectas if p in R]
            t = len(rayos)
            gmax = max(len(R) for R in rayos) - 1
            for L in rayos:
                gL, otros, ext = perfil(m, rectas, p, L)
                st["casos"] += 1
                d = datos(gL, otros, ext)
                k, h, J, H, e = d["k"], d["h"], d["J"], d["H"], d["e"]
                g = [gL] + otros
                # (H1)(H2)
                assert H <= t
                assert sum(comb(l, 2) for l in ext) == sum(g[i] * g[j] for i in range(t) for j in range(i + 1, t))
                bad = []
                if J >= 1 and not k >= h + J + 1:
                    bad.append("5a")
                if sum(d["Hs"].values()) != sum(comb(l, 2) for l in ext):
                    bad.append("5b1")
                if J >= 1 and sum(d["Hs"].values()) != 2 * d["E"][1] + sum(d["E"][i] for i in range(2, J + 1)) + e:
                    bad.append("5b2")
                for i in range(1, J + 1):
                    B = sum(1 for l in ext if l > i + 1)
                    if d["E"][i] - k > comb(B, 2) - i * B:
                        bad.append("5c")
                if gL == gmax:
                    for jj, f in enumerate(sorted(d["filas"], reverse=True)):
                        if f < k - jj:
                            bad.append("5d")
                            break
                if bad:
                    st["l5"] += 1
                    print("L5", bad, (gL, otros, ext))
                if gL == gmax:
                    r8 = T_instrumentado(d)
                    if r8:
                        st["l8"] += 1
                        print(r8, (gL, otros, ext))
                    if H >= 3:
                        g2 = max(otros)
                        if not (e >= gL * g2 and e >= W - H + 1 and e * H * (H - 1) >= W * k):
                            st["l11"] += 1
                            print("L11", (gL, otros, ext))
                        if W >= 3 * H * (H - 1):
                            st["c12_hip"] += 1
                            if not presupuesto_B(gL, otros, ext):
                                st["c12"] += 1
                                print("C12", (gL, otros, ext))
    print(m, st, flush=True)
