"""Control de Lemas 13, 15, 16, Teorema 17 y Corolarios 18-20 en el catálogo.
Uso: python3 p2_test1.py mmin mmax [muestra] [semilla]
muestra: fracción de pares (N,p) con verificación completa de ideales (las condiciones se cuentan en todos).
"""
import sys, random
from collections import Counter
from p2_core import *

mmin, mmax = int(sys.argv[1]), int(sys.argv[2])
frac = float(sys.argv[3]) if len(sys.argv) > 3 else 1.0
rng = random.Random(int(sys.argv[4]) if len(sys.argv) > 4 else 1)
PESOS = [1, 2, 4]


def poly_add(a, b):
    n = max(len(a), len(b))
    return [(a[i] if i < len(a) else 0) + (b[i] if i < len(b) else 0) for i in range(n)]


def shift(a, s):
    return [0] * s + list(a)


def trim(a):
    a = list(a)
    while len(a) > 1 and a[-1] == 0:
        a.pop()
    return a


def cond_cor18(g, ext, H):
    g1 = g[0]
    gT = g[1:]
    W = sum(g)
    k = W - g1
    n_ = lambda c: sum(1 for x in gT if x >= c)
    z = lambda u: sum(max(x - u, 0) for x in gT)
    E = lambda i: sum(max(l - 1 - i, 0) for l in ext)
    for i in range(1, H - 2):
        if not (E(i) >= (i + 1) * (n_(i + 2) - 1) or z(i + 1) + E(i) >= k):
            return False
    return True


def cond_cor19(g, ext, H, f, theta, M0):
    W = sum(g)
    gf = g[f]
    gT = g[:f] + g[f + 1:]
    k = W - H
    otras = list(ext)
    otras.remove(M0)
    n_ = lambda c: sum(1 for x in gT if x >= c)
    z = lambda u: sum(max(x - u, 0) for x in gT)
    Ep = lambda i: sum(max(l - 1 - i, 0) for l in otras)
    for i in range(1, theta - 1):
        R = z(i + 1) + max(gf - 1 - i, 0) + Ep(i)
        if not (max(gf - 1 - i, 0) + Ep(i) >= (i + 1) * (n_(i + 2) - 1) or R >= k):
            return False
    return True


stats = Counter()
fallas = []
for m in range(mmin, mmax + 1):
    for rectas in catalogo(m):
        for p in range(m):
            rayos, exts = datos(m, rectas, p)
            Wq, rsQ, idx = Q_rectas(m, rectas, p)
            if any(len(L) == Wq for L in rsQ):
                stats["Q colineal"] += 1
                continue
            stats["pares"] += 1
            g = sorted((len(L) for L in rayos), reverse=True)
            ext = [len(L) for L in exts]
            H = max(ext)
            W = m - 1
            # condiciones de los corolarios
            via = None
            if H <= 3:
                via = ("C20",)
            if via is None and g[0] >= H >= 3 and cond_cor18(g, ext, H):
                via = ("C18",)
            if via is None and H >= g[0] and H >= 3:
                H2 = max([l for l in ext if True] + [0])
                ext_s = sorted(ext, reverse=True)
                H2 = ext_s[1] if len(ext_s) > 1 else 0
                for f in range(len(g)):
                    lo = max(2, H2 - 1, g[f] - 1)
                    for th in range(lo, lo + 4):
                        if cond_cor19(g, ext, H, f, th, H):
                            via = ("C19", f, th)
                            break
                    if via:
                        break
            stats[via[0] if via else "ninguno"] += 1
            if via is None:
                fallas.append((m, sorted(map(sorted, rectas)), p, g, ext))
            if rng.random() > frac:
                continue
            stats["verif"] += 1
            # Lema 13
            hQ = h_dual_bases(Wq, rsQ, [1] * Wq)
            hP = h_rango2(g)
            hs = {}
            for a in PESOS:
                pes = [1] * m
                pes[p] = a
                hN = h_dual_bases(m, rectas, pes)
                hs[a] = hN
                rhs = trim(poly_add(shift(hQ, a), [sum(hP[max(0, i - a + 1):i + 1]) for i in range(len(hP) + a - 1)]))
                if trim(hN) != rhs:
                    stats["L13 falla"] += 1
                    fallas.append(("L13", m, p))
            # Lema 16 y Teorema 17, con la elección del corolario
            if via[0] == "C20" and H == 2:
                continue
            # recta final y torre
            raysQ = {}  # tamaños de rayos -> recta de Q
            if via[0] == "C18" or via[0] == "C20" and g[0] >= 3:
                # L0 = rayo mayor
                L0 = max((frozenset(idx[x] for x in L) for L in rayos), key=len)
                gf_i = 0
                theta = H - 1 if via[0] == "C18" else 2
            else:
                f, theta = (via[1], via[2]) if via[0] == "C19" else (0, 2)
                M0 = [L for L in exts if len(L) == H][0]
                L0 = frozenset(idx[x] for x in M0)
                gf_i = f
            K = len(L0)
            cads, kQ, R, JQ = dprima_Q(Wq, rsQ, L0)
            if cads is None:
                stats["Dprima falla"] += 1
                fallas.append(("D'", m, p))
                continue
            if not control_cadenas(cads, R, lambda s: Wq - s, kQ):
                stats["cadenas mal"] += 1
                fallas.append(("cad", m, p))
                continue
            lam = lambdas(kQ, R)
            # primera cadena = min(k, R_i)
            esp = [min(kQ, r) for r in R if min(kQ, r) > 0]
            if cads and cads[0] != esp:
                stats["primera cadena distinta"] += 1
                fallas.append(("prim", m, p, cads[0], esp))
            gT = g[:gf_i] + g[gf_i + 1:]
            js = torre_mixta(gT, theta)
            if not es_T_torre(js, gT):
                stats["torre mal"] += 1
                fallas.append(("torre", m, p))
                continue
            for semilla in range(2):
                pisos = pila_de_cadenas(cads, Wq, kQ, designada=0 if cads else None, rng=random.Random(semilla))
                if pisos is None or any(len(c) < 2 for c in pisos):
                    stats["pila mal"] += 1
                    fallas.append(("pila", m, p))
                    break
                mu = [c[-1] for c in pisos]
                okl = all((mu[s] == lam[s]) if lam[s] >= 2 else (mu[s] >= 1) for s in range(kQ))
                if not okl:
                    stats["L16 falla"] += 1
                    fallas.append(("L16", m, p, mu, lam))
                Gq = ideal_de_pisos(pisos)
                v = verificar(Gq, hQ, Wq - 3)
                if v != "ok":
                    stats["GammaQ " + v[:6]] += 1
                    fallas.append(("GQ", m, p, v))
                # (D) y (E) con mu real
                D = all(js[s] <= lam[s] for s in range(kQ))
                Eok = all(js[s - 1] >= 2 and s <= kQ and js[s - 1] == lam[s - 1] for s in esquinas(js) if js[s - 1] > 0)
                stats["DE ok" if (D and Eok) else "DE falla"] += 1
                if not (D and Eok):
                    fallas.append(("DE", m, p, via, js, lam))
                    continue
                B = tablero_B(W, js)
                # Lema 15
                cB = Counter(y + z for (y, z) in B)
                if [cB[i] for i in range(max(cB) + 1)] != trim(hP):
                    stats["L15 falla"] += 1
                for a in PESOS:
                    Ga = pegar(B, Gq, a)
                    v = verificar(Ga, hs[a], W + a - 3)
                    stats["pegado " + v[:6]] += 1
                    if v != "ok":
                        fallas.append(("peg", m, p, a, v))
    print(m, dict(stats), flush=True)
print("FALLAS", len(fallas))
for f in fallas[:15]:
    print(f)
