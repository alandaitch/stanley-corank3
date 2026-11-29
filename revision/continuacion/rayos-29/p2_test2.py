"""Control de Lema 21, Corolario 22, Teorema 24 y Corolario 27 en geometrías dadas.
Funciones reutilizables: control_L21(m, rectas, p), control_T24(m, rectas, p).
Uso: python3 p2_test2.py mmin mmax frac
"""
import sys, random
from math import comb
from collections import Counter
from p2_core import *

PESOS = [1, 3]


def primera_ronda(filas, k, dem):
    """q1 y W1 de la primera ronda de D' (sin el término u0-u1)."""
    libres = sorted(filas, reverse=True)
    p = len(dem)
    nu = [0] + list(dem)
    if len(libres) <= p:
        return None
    fp = libres[p]
    u = [min(k, fp + p - i) for i in range(p + 1)]
    q = 0
    while q + 1 <= p and nu[q + 1] >= u[q + 1]:
        q += 1
    W1 = 0
    if q > 0:
        W1 += sum(libres[i] - u[i] for i in range(q + 1))
        libres = libres[q + 1:]
    for i in range(q + 1, p + 1):
        rho = nu[i]
        if rho > 0:
            for _ in range(2 if i == 1 else 1):
                cand = [j for j, f in enumerate(libres) if f >= rho]
                if not cand:
                    return None
                j = max(cand, key=lambda j: (-libres[j], j))
                W1 += libres[j] - rho
                libres.pop(j)
    return q, W1


def armar_y_verificar(m, rectas, p, Wq, rsQ, cads, kQ, R, desig, gT, theta, lam_esp, hs, stats, tag):
    """pila con ladrillo designado al final, ideal de Q, torre mixta, pegado."""
    W = m - 1
    if not control_cadenas(cads, R, lambda s: Wq - s, kQ):
        stats[tag + " cadenas mal"] += 1
        return False
    pisos = pila_de_cadenas(cads, Wq, kQ, designada=desig, rng=random.Random(3))
    if pisos is None or any(len(c) < 2 for c in pisos):
        stats[tag + " pila sin dos partes"] += 1
        return False
    mu = [c[-1] for c in pisos]
    if not all((mu[s] == lam_esp[s]) if lam_esp[s] >= 2 else mu[s] >= 1 for s in range(kQ)):
        stats[tag + " ultima parte distinta"] += 1
        return False
    hQ = h_dual_bases(Wq, rsQ, [1] * Wq)
    Gq = ideal_de_pisos(pisos)
    v = verificar(Gq, hQ, Wq - 3)
    if v != "ok":
        stats[tag + " GammaQ " + v[:7]] += 1
        return False
    if gT is None:
        stats[tag + " GammaQ ok"] += 1
        return True
    js = torre_mixta(gT, theta)
    assert es_T_torre(js, gT)
    D = all(js[s] <= lam_esp[s] for s in range(min(kQ, len(js))))
    Eok = all(js[s - 1] >= 2 and s <= kQ and js[s - 1] == lam_esp[s - 1] for s in esquinas(js) if js[s - 1] > 0)
    if not (D and Eok):
        stats[tag + " (D)(E) fallan"] += 1
        return False
    B = tablero_B(W, js)
    for a in PESOS:
        if a not in hs:
            pes = [1] * m
            pes[p] = a
            hs[a] = h_dual_bases(m, rectas, pes)
        v = verificar(pegar(B, Gq, a), hs[a], W + a - 3)
        if v != "ok":
            stats[tag + " pegado " + v[:7]] += 1
            return False
    stats[tag + " ok"] += 1
    return True


def control_L21(m, rectas, p, stats, hs, solo_cor22=False):
    rayos, exts = datos(m, rectas, p)
    Wq, rsQ, idx = Q_rectas(m, rectas, p)
    g_of = {}
    for L in exts:
        L0 = frozenset(idx[x] for x in L)
        K = len(L0)
        sec = [M for M in rsQ if M != L0]
        JQ = max(len(M) for M in sec) - 2
        kQ = Wq - K
        b = len(sec)
        R = [sum(max(len(M) - 1 - i, 0) for M in sec) for i in range(1, JQ + 1)]
        Rf = lambda i: R[i - 1] if 1 <= i <= JQ else 0
        ca = b >= kQ // 2 + comb(JQ, 2) + JQ
        cb = K >= JQ + 2 or Rf(K - 1) < kQ - (JQ + 1 - K)
        if not (ca and cb) or JQ < 1:
            continue
        maxima = K == max(len(M) for M in rsQ)
        if solo_cor22 and maxima:
            continue
        stats["L21 hip"] += 1
        filas = [kQ] * K + list(range(1, kQ))
        cads = dprima(filas, kQ, R)
        if cads is None:
            stats["L21 D' falla"] += 1
            print("L21 D' FALLA", m, p, sorted(map(sorted, rectas)), sorted(L))
            continue
        esp = [min(kQ, r) for r in R if min(kQ, r) > 0]
        if cads[0] != esp:
            stats["L21 primera cadena distinta"] += 1
            print("L21 primera cadena", m, p, cads[0], esp)
        lam = lambdas(kQ, R)
        # Corolario 22: torre mixta con algún f y theta
        g = [len(r) for r in rayos]
        ext_otras = sorted([len(M) for M in exts if M != L], reverse=True)
        H2 = ext_otras[0] if ext_otras else 0
        hecho = False
        for f in range(len(g)):
            if g[f] > K:
                continue
            gT = g[:f] + g[f + 1:]
            lo = max(2, H2 - 1, g[f] - 1)
            for th in range(lo, lo + 3):
                okc = True
                n_ = lambda c: sum(1 for x in gT if x >= c)
                z = lambda u: sum(max(x - u, 0) for x in gT)
                Ep = lambda i: sum(max(l - 1 - i, 0) for l in ext_otras)
                for i in range(1, th - 1):
                    Ri = z(i + 1) + max(g[f] - 1 - i, 0) + Ep(i)
                    assert Ri == Rf(i), (Ri, Rf(i))
                    if not (max(g[f] - 1 - i, 0) + Ep(i) >= (i + 1) * (n_(i + 2) - 1) or Ri >= kQ):
                        okc = False
                        break
                if okc:
                    stats["C22 hip" + (" (L0 no maxima)" if not maxima else "")] += 1
                    armar_y_verificar(m, rectas, p, Wq, rsQ, cads, kQ, R, 0, gT, th, lam, hs, stats,
                                      "C22" + ("nm" if not maxima else ""))
                    hecho = True
                    break
            if hecho:
                break
        if not hecho:
            armar_y_verificar(m, rectas, p, Wq, rsQ, cads, kQ, R, 0, None, None, lam, hs, stats, "L21")


def control_T24(m, rectas, p, stats, hs, cor27=False):
    rayos, exts = datos(m, rectas, p)
    Wq, rsQ, idx = Q_rectas(m, rectas, p)
    g = sorted((len(L) for L in rayos), reverse=True)
    ext = [len(L) for L in exts]
    H = max(ext)
    if not (g[0] >= H >= 4):
        return
    W = m - 1
    gT = g[1:]
    k = W - g[0]
    K = g[0]
    h = max(gT) - 1
    J = H - 2
    tp = sum(1 for x in gT if x >= 2)
    e = len(ext)
    z = lambda u: sum(max(x - u, 0) for x in gT)
    E = lambda i: sum(max(l - 1 - i, 0) for l in ext)
    beta = lambda i: sum(1 for l in ext if l >= i + 2)
    L0 = max((frozenset(idx[x] for x in L) for L in rayos), key=len)
    sec = [M for M in rsQ if M != L0]
    JQ = max(len(M) for M in sec) - 2
    R = [sum(max(len(M) - 1 - i, 0) for M in sec) for i in range(1, JQ + 1)]
    for q in range(1, J):
        y = sum(min(x, q + 1) for x in gT)
        R2 = any(E(q + 1) - k <= comb(v, 2) - (q + 1) * v for v in range(1, beta(q) - y + 1))
        if not R2:
            continue
        hcirc = max(h - q - 1, 0)
        C0 = [k] * q + [z(i + 1) for i in range(q + 1, JQ + 1) if z(i + 1) > 0]
        quitar = Counter([z(i + 1) for i in range(q + 1, JQ + 1) if z(i + 1) > 0])
        resto_filas = [k] * (K - q - 1)
        for l in range(1, k):
            if quitar[l]:
                quitar[l] -= 1
            else:
                resto_filas.append(l)
        assert sum(quitar.values()) == 0
        nu = [R[i - 1] - k for i in range(1, q + 1)] + [E(i) for i in range(q + 1, J + 1)]
        R3 = e + tp >= k // 2 + comb(J, 2) + J * max(h - q, 1)
        cond = R3
        tag = "T24"
        if cor27 and not R3:
            pr = primera_ronda(resto_filas, k, nu)
            if pr is None:
                continue
            q1, W1 = pr
            cond = q1 == 0 or e + tp >= k // 2 + comb(q1, 2) + q1 * (hcirc + J - q1 + 1) + W1
            tag = "C27"
        if not cond:
            continue
        stats[tag + " hip"] += 1
        # chequeos internos de la prueba
        area = sum(resto_filas)
        holg = area - (2 * nu[0] + sum(nu[1:]))
        if holg != e + tp:
            stats[tag + " holgura distinta"] += 1
            print("holgura", m, p, holg, e + tp)
        if not all(nu[i] > nu[i + 1] for i in range(len(nu) - 1)) or nu[-1] <= 0:
            stats[tag + " demandas no decrecen"] += 1
            print("demandas", m, p, q, nu)
        resto = dprima(resto_filas, k, nu)
        if resto is None:
            stats[tag + " D' resto FALLA"] += 1
            print(tag, "D' resto falla", m, p, q, g, ext)
            continue
        cads = [C0] + resto
        lam = [1 + q + sum(1 for u in range(q + 2, JQ + 2) if z(u) >= s) for s in range(1, k + 1)]
        armar_y_verificar(m, rectas, p, Wq, rsQ, cads, k, R, 0, gT, q + 1, lam, hs, stats, tag)
        break


if __name__ == "__main__":
    mmin, mmax, frac = int(sys.argv[1]), int(sys.argv[2]), float(sys.argv[3])
    rng = random.Random(5)
    stats = Counter()
    for m in range(mmin, mmax + 1):
        for rectas in catalogo(m):
            for p in range(m):
                Wq, rsQ, idx = Q_rectas(m, rectas, p)
                if any(len(L) == Wq for L in rsQ):
                    continue
                if rng.random() > frac:
                    continue
                hs = {}
                control_L21(m, rectas, p, stats, hs)
                control_T24(m, rectas, p, stats, hs)
                control_T24(m, rectas, p, stats, hs, cor27=True)
        print(m, dict(stats), flush=True)
