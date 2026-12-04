# Cuarta revision: Teorema RS1 y CW' del informe gp_ag. Codigo propio, escrito solo desde el texto.
import random, itertools, sys
from revision_nrp_base import config, rectas, clases, chequear_pila
from revision_s6_lib import etapas, cls_de, R_
from revision_s7_lib import Mat, gamma_pila_y, add_x, add_z, chequear_gamma, rayos, PS, lema4, cuts_of

def datos(k, pos, sig):
    """u[s] = punto de L de la recta r_s r_{s+1} (indices 0..k-2), o None."""
    return [pos.get(frozenset({sig[s][1], sig[s+1][1]})) for s in range(k - 1)]
def clase_D(cl, sig, s): return cls_de(cl, sig[s + 1])
def topes(k, pos, Lpts, lines, a, sig, h):
    """Tope de (H) para cada u de L distinto de h (inf si no hay)."""
    N = R_(k) + Lpts; st = etapas(lines, N, sig); top = {u: 10**9 for u in Lpts if u != h}
    for s in range(k - 1):
        D = clase_D(st[s], sig, s); H = cls_de(st[s], h) if h else None
        for c in st[s]:
            if c == D or c == H: continue
            Lc = [y for y in c if y[0] == 'L']; Rc = [y for y in c if y[0] == 'r']
            if Lc: top[Lc[0]] = min(top[Lc[0]], a[sig[s + 1]] + 1 - sum(a[y] for y in Rc))
    return top
def cumple(k, pos, Lpts, lines, a, sig, h):
    """Devuelve (H vale, C vale, C aplicable con r_{s+1} r_{s+2} fantasma en algun s)."""
    top = topes(k, pos, Lpts, lines, a, sig, h)
    Hok = all(a[u] <= t for u, t in top.items())
    u = datos(k, pos, sig); Cok = True; fant = False
    N = R_(k) + Lpts; st = etapas(lines, N, sig)
    for s in range(k - 2):
        Ds = clase_D(st[s], sig, s); Ds1 = clase_D(st[s + 1], sig, s + 1)
        if u[s] is not None and not (h and h in Ds) and not (h and h in Ds1):
            if a[u[s]] > sum(a[y] for y in Ds1): Cok = False
            if u[s + 1] is None: fant = True
    return Hok, Cok, fant
def ordenes_rs1(k, pos, Lpts, lines, a, sig, h, rng):
    N = R_(k) + Lpts; st = etapas(lines, N, sig); u = datos(k, pos, sig); ords = []
    for s in range(k):
        cl = st[s]; first = [cls_de(cl, h)] if h else []; last = []
        if s < k - 1 and not (h and h in clase_D(cl, sig, s)):
            last = [clase_D(cl, sig, s)]                                   # caso A
        else:                                                              # caso B
            if s >= 1 and u[s - 1] is not None and u[s - 1] != h:
                last = [cls_de(cl, u[s - 1])]
                assert last[0] == frozenset({u[s - 1]}), "Hecho P"
        mid = [c for c in cl if c not in first + last]; rng.shuffle(mid)
        ords.append(first + mid + last)
    return ords
def inst_rs1(rng, kmin=3, kmax=7, conh=None, borde=0.7, extraL=0):
    while True:
        k = rng.randint(kmin, kmax)
        pares, pos, grupos, Lpts = config(k, rng, pfus=rng.random(), pfant=rng.random() * 0.5, nfree=rng.randint(0, 2))
        Lpts = Lpts + [('L', len(Lpts) + i) for i in range(max(0, 2 - len(Lpts)))]
        lines = rectas(k, pos, Lpts); R = R_(k)
        base = rng.randint(1, 4); a = {x: base + rng.choice([0, 0, 0, 1, 2, 3]) for x in R}   # muchos empates
        r1 = rng.choice(R); resto = [x for x in R if x != r1]; rng.shuffle(resto); resto.sort(key=lambda x: -a[x])
        sig = [r1] + resto
        h = (rng.choice(Lpts) if rng.random() < 0.6 else None) if conh is None else (rng.choice(Lpts) if conh else None)
        if h: a[h] = rng.randint(1, 30)
        for x in Lpts:
            if x != h: a[x] = 1
        top = topes(k, pos, Lpts, lines, a, sig, h)
        for x, t in top.items():
            a[x] = rng.randint(1, 30) if t >= 10**9 else (t if rng.random() < borde else rng.randint(1, t))
        for _ in range(50):                                                 # bajar hasta cumplir (C)
            Hok, Cok, f = cumple(k, pos, Lpts, lines, a, sig, h)
            if Cok: break
            u = datos(k, pos, sig); st = etapas(lines, R + Lpts, sig)
            for s in range(k - 2):
                Ds1 = clase_D(st[s + 1], sig, s + 1)
                if u[s] is not None and u[s] != h and not (h and h in Ds1):
                    a[u[s]] = min(a[u[s]], sum(a[y] for y in Ds1))
        Hok, Cok, f = cumple(k, pos, Lpts, lines, a, sig, h)
        if Hok and Cok: return k, pos, Lpts, lines, a, sig, h
