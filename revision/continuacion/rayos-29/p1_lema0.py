"""Control del Lema 0 y de (C) en pilas finas al azar.

Para cada pila al azar (con ventanas) sobre N(a):
 - cierre y pureza del ideal;
 - coeficiente de y^{n-mu} de (1-y)^3 (P_Gamma - H), calculado directo,
   contra (c_mu - c_{mu-1} - [n-k=mu]) - (-lambda_mu + pi_mu), para 3<=mu<=n-1;
 - equivalencia (N) <-> (C).
"""
import random, sys
from p1_lib import *

rng = random.Random(int(sys.argv[1]) if len(sys.argv) > 1 else 1)


def pila_azar(n, k):
    M = n - 1
    cuts = sorted(rng.sample(range(1, M), rng.randint(1, min(4, M - 1))))
    pila = [cuts]
    for s in range(2, k + 1):
        M = n - s
        cand = set()
        for l in pila[-1]:
            for c in (l, l - 1):
                if 1 <= c <= M - 1:
                    cand.add(c)
        if not cand:
            return None
        cand = sorted(cand)
        sub = sorted(rng.sample(cand, rng.randint(1, len(cand))))
        pila.append(sub)
    comps = []
    for s, cuts in enumerate(pila):
        M = n - s - 1
        pts = [0] + cuts + [M]
        comps.append([pts[i + 1] - pts[i] for i in range(len(pts) - 1)])
    return comps


def mul13(v):
    out = list(v) + [0, 0, 0]
    for _ in range(3):
        out = [out[i] - (out[i - 1] if i else 0) for i in range(len(out))]
    return out


malos = 0
tot = 0
for it in range(400):
    m = rng.randint(5, 8)
    rectas = aleatorio(m, rng=rng)
    if not es_espacio(m, rectas):
        continue
    p = rng.randrange(m)
    a = rng.randint(1, 4)
    n = m - 1 + a
    t = sum(1 for R in rectas if p in R)
    k = rng.randint(1, n - 3)
    pila = pila_azar(n, k)
    if pila is None:
        continue
    G = ideal_pila(pila)
    cerr, puro, hil = controlar_ideal(G, n - 3)
    h = h_vector(m, rectas, p, a)
    L = max(len(hil), len(h)) + 4
    dif = [(hil[i] if i < len(hil) else 0) - (h[i] if i < len(h) else 0) for i in range(L)]
    num = mul13(dif)
    c = {}
    for comp in pila:
        for w in comp:
            c[w] = c.get(w, 0) + 1
    masa = {}
    for R in rectas:
        mm = len(R) - 1 + a if p in R else len(R)
        masa[mm] = masa.get(mm, 0) + 1
    ok = cerr and puro
    Nok = True
    for mu in range(3, n):
        pred = (c.get(mu, 0) - c.get(mu - 1, 0) - (1 if n - k == mu else 0)) - (-masa.get(mu, 0) + (t - 1) * (a == mu))
        if num[n - mu] != pred:
            ok = False
        if pred != 0:
            Nok = False
    # (C)
    Cok = True
    for mu in range(2, n + 2):
        rhs = sum(v for mm, v in masa.items() if mm > mu) - (t - 1) * (a > mu) - (1 if n - k > mu else 0)
        if c.get(mu, 0) != rhs:
            Cok = False
    hok = (hil == h)
    tot += 1
    if not ok or Nok != Cok or Nok != hok:
        malos += 1
        print("FALLA", m, p, a, k, pila, cerr, puro, Nok, Cok, hok)
print("pilas", tot, "fallas", malos)
