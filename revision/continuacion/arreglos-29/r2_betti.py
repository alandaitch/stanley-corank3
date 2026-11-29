"""Control independiente (revisor 2): Betti multigraduados de R/I_A contra el complejo celular.

Coordenadas: apice c = (cx, cy, 0) en R^3/R(1,1,1). Convencion max.
Celdas por muestreo en la triangulacion de alcobas (rectas x=k, y=k, x-y=k), escala 6.
Betti de I por el complejo de Koszul superior K^b (Miller-Sturmfels, Teo. 1.34):
beta_{i,b}(I) = dim H~_{i-1}(K^b), K^b = {F en {1,2,3} : x^{b-F} en I}.
"""
import itertools
import random
import sys
from collections import Counter
from fractions import Fraction

import numpy as np


def pg(ap):
    for c, d in itertools.combinations(ap, 2):
        dx, dy = d[0] - c[0], d[1] - c[1]
        if dx == 0 or dy == 0 or dx == dy:
            return False
    return True


def genera(rng, ntri, nextra, R=12, T=8):
    while True:
        ap = []
        for _ in range(ntri):
            vx, vy = rng.randint(-R, R), rng.randint(-R, R)
            ap += [(vx + rng.randint(1, T), vy), (vx, vy + rng.randint(1, T)),
                   (vx - (t := rng.randint(1, T)), vy - t)]
        for _ in range(nextra):
            ap.append((rng.randint(-R - T, R + T), rng.randint(-R - T, R + T)))
        if len(set(ap)) == len(ap) and pg(ap):
            return ap


def celdas(ap, w):
    xs = [c[0] for c in ap]; ys = [c[1] for c in ap]
    W = max(max(xs) - min(xs), max(ys) - min(ys)) + 2
    x0, x1, y0, y1 = min(xs) - W, max(xs) + W, min(ys) - W, max(ys) + W
    P = []
    for i in range(x0, x1 + 1):
        for j in range(y0, y1 + 1):
            P.append((6 * i, 6 * j, i in (x0, x1) or j in (y0, y1)))
            if i < x1:
                P.append((6 * i + 3, 6 * j, j in (y0, y1)))
            if j < y1:
                P.append((6 * i, 6 * j + 3, i in (x0, x1)))
            if i < x1 and j < y1:
                P.append((6 * i + 3, 6 * j + 3, False))
                P.append((6 * i + 4, 6 * j + 2, False))
                P.append((6 * i + 2, 6 * j + 4, False))
    Q = np.array([(a, b) for a, b, _ in P], dtype=np.int64)
    borde = np.array([e for _, _, e in P])
    C = np.array(ap, dtype=np.int64) * 6
    V = np.stack([Q[:, 0][:, None] - C[None, :, 0], Q[:, 1][:, None] - C[None, :, 1],
                  np.zeros((len(Q), len(ap)), dtype=np.int64)], axis=2)
    M = V.max(axis=2, keepdims=True)
    A = (V == M)  # argmax por recta
    cnt = A.sum(axis=2)
    cel = {}
    for k in range(len(Q)):
        tipo = tuple(int(A[k, p, 0]) + 2 * int(A[k, p, 1]) + 4 * int(A[k, p, 2]) for p in range(len(ap)))
        if tipo in cel:
            cel[tipo][1] |= bool(borde[k])
            continue
        s = [0, 0, 0]
        for p in range(len(ap)):
            if cnt[k, p] == 1:
                s[int(np.argmax(A[k, p]))] += w[p]
        on = [p for p in range(len(ap)) if cnt[k, p] >= 2]
        cel[tipo] = [dict(s=tuple(s), on=on, apex=[p for p in on if cnt[k, p] == 3]), bool(borde[k])]
    out = []
    for tipo, (d, bd) in cel.items():
        acot = (np.bitwise_or.reduce(np.array(tipo)) == 7)
        if acot and bd:
            raise RuntimeError("celda acotada toca el borde de la caja")
        if not acot:
            continue
        on = d['on']
        if not on:
            dim = 2
        elif len(on) == 1 and not d['apex']:
            dim = 1
        else:
            dim = 0
        out.append((dim, d))
    return out


def mingens(G):
    G = sorted(set(G), key=sum)
    res = []
    for g in G:
        if not any(all(h[i] <= g[i] for i in range(3)) for h in res):
            res.append(g)
    return res


def en_I(m, G):
    return any(all(g[i] <= m[i] for i in range(3)) for g in G)


def rank(Mx):
    Mx = [list(map(Fraction, r)) for r in Mx]
    if not Mx or not Mx[0]:
        return 0
    r = 0; nc = len(Mx[0])
    for c in range(nc):
        piv = next((i for i in range(r, len(Mx)) if Mx[i][c] != 0), None)
        if piv is None:
            continue
        Mx[r], Mx[piv] = Mx[piv], Mx[r]
        for i in range(len(Mx)):
            if i != r and Mx[i][c] != 0:
                f = Mx[i][c] / Mx[r][c]
                Mx[i] = [a - f * b for a, b in zip(Mx[i], Mx[r])]
        r += 1
    return r


def red_hom(faces):
    """Homologia reducida (dims) de un complejo simplicial dado por sus caras (tuplas ordenadas), con la cara vacia."""
    if () not in faces:
        return {}  # complejo vacio irrelevante (sin cara vacia): homologia nula salvo convenio; no ocurre
    byd = {}
    for f in faces:
        byd.setdefault(len(f) - 1, []).append(f)
    H = {}
    for d in range(-1, 3):
        Cd = byd.get(d, []); Cd1 = byd.get(d + 1, [])
        # borde d: C_d -> C_{d-1}
        def bmat(src, tgt):
            idx = {f: i for i, f in enumerate(tgt)}
            Mx = [[0] * len(src) for _ in tgt]
            for j, f in enumerate(src):
                for k in range(len(f)):
                    g = f[:k] + f[k + 1:]
                    Mx[idx[g]][j] += (-1) ** k
            return Mx
        rk_out = rank(bmat(Cd, byd.get(d - 1, []))) if d >= 0 and Cd else 0
        rk_in = rank(bmat(Cd1, Cd)) if Cd1 and Cd else 0
        h = len(Cd) - rk_out - rk_in
        if h:
            H[d] = h
    return H


def betti(G):
    """beta_{i,b}(R/I) para i>=1, como Counter de (i, b)."""
    vals = [sorted(set(g[i] for g in G)) for i in range(3)]
    B = Counter()
    for b in itertools.product(*vals):
        faces = []
        for r in range(4):
            for F in itertools.combinations(range(3), r):
                m = tuple(b[i] - (1 if i in F else 0) for i in range(3))
                if min(m) >= 0 and en_I(m, G):
                    faces.append(F)
        if not faces:
            continue
        for d, h in red_hom(set(faces)).items():
            B[(d + 2, b)] += h  # beta_{i,b}(I) = H~_{i-1}; R/I sube 1
    return B


def caso(rng, ntri, nextra):
    ap = genera(rng, ntri, nextra)
    m = len(ap)
    w = [rng.randint(1, 4) for _ in range(m)]
    n = sum(w)
    cs = celdas(ap, w)
    V = [d for dim, d in cs if dim == 0]
    E = [d for dim, d in cs if dim == 1]
    F = [d for dim, d in cs if dim == 2]
    cruces = [d for d in V if not d['apex']]
    apices = [d for d in V if d['apex']]
    assert len(apices) == m
    trip = sum(1 for d in cruces if len(d['on']) == 3)
    dp = Counter(p for d in cruces for p in d['on'])
    pred = Counter()
    for d in cruces:
        pred[(1, d['s'])] += 1
    for d in E:
        pred[(2, d['s'])] += 1
    for d in apices:
        pred[(2, d['s'])] -= 1
    for d in F:
        pred[(3, d['s'])] += 1
    pred = +pred
    assert sum(v for (i, _), v in pred.items() if i == 2) == sum(dp[p] - 1 for p in range(m))
    G = mingens([d['s'] for d in V])
    real = betti(G)
    ok = (real == pred)
    # Hilbert y pureza
    std = [mm for mm in itertools.product(range(n + 1), repeat=3) if sum(mm) <= n and not en_I(mm, G)]
    maxi = [mm for mm in std if all(en_I(tuple(mm[j] + (j == i) for j in range(3)), G) for i in range(3))]
    puro = all(sum(mm) == n - 3 for mm in maxi)
    soc_ok = sorted(maxi) == sorted(tuple(x - 1 for x in d['s']) for d in F)
    # numerador combinatorio de H_(N,a) por bloques
    blocks = [d['on'] for d in cruces]
    beta = 1 - len(blocks) + sum(dp[p] - 1 for p in range(m))
    num = Counter({0: 1})
    for bl in blocks:
        num[n - sum(w[p] for p in bl)] -= 1
    for p in range(m):
        num[n - w[p]] += dp[p] - 1
    num[n] -= beta
    h = Counter(sum(mm) for mm in std)
    # (1-y)^3 * h
    numh = Counter()
    for k, v in h.items():
        for j, cf in enumerate([1, -3, 3, -1]):
            numh[k + j] += cf * v
    hilb_ok = (+numh == +num) or ({k: v for k, v in numh.items() if v} == {k: v for k, v in num.items() if v})
    return dict(m=m, n=n, trip=trip, cruces=len(cruces), reg=len(F), beta=beta, ok=ok, puro=puro,
                soc=soc_ok, hilb=hilb_ok, art=all(sum(mm) < n for mm in std))


if __name__ == "__main__":
    rng = random.Random(int(sys.argv[1]) if len(sys.argv) > 1 else 2911)
    N = int(sys.argv[2]) if len(sys.argv) > 2 else 30
    allok = True
    for t in range(N):
        ntri = rng.randint(1, 3); nextra = rng.randint(0, 3)
        r = caso(rng, ntri, nextra)
        good = r['ok'] and r['puro'] and r['soc'] and r['hilb'] and r['art'] and r['reg'] == r['beta']
        allok &= good
        print(t, r, "OK" if good else "FALLA", flush=True)
    print("TODOS OK" if allok else "HAY FALLAS")
