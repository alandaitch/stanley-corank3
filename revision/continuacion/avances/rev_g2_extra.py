# Grupo 2, controles aparte: teorema I con pesos arbitrarios y lema 7.1.
import os, sys, random, itertools, time
from collections import Counter, defaultdict
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import rev_g2 as R
from rev_nucleo import *

def all_designations_ok(bp, order, lines, w, k0):
    """¿Existe alguna sucesión de designados (cualquiera en cada paso) que cumpla (a)(b)(c)?"""
    def rec(j, cur, prev_g, prev_a):
        if j == len(order):
            return True
        p = order[j]
        gs = R.groups(p, cur, lines, w)
        if len(gs) < 2:
            return False
        for G in gs:
            others = [x[1] for x in gs if x is not G]
            lim = 2 if j == 0 else prev_a + 1
            if others and max(others) > lim:
                continue
            if j == 0 and G[1] > k0:
                continue
            if j > 0 and G[1] > prev_g + prev_a:
                continue
            if rec(j + 1, cur + [p], G[1], w[p]):
                return True
        return False
    return rec(0, list(bp), None, None)

def teorema_I(N, seed):
    rng = random.Random(seed)
    st = Counter()
    t0 = time.time()
    for it in range(N):
        q = rng.choice((3, 5, 7))
        P, L = pg(q)
        kind = rng.choice(("b1", "b2", "b3"))
        if kind == "b3":
            Lm = rng.choice(L)
            m = rng.sample(sorted(Lm), rng.randint(2, len(Lm)))
            apex = rng.choice([p for p in P if p not in Lm])
            bp = m + [apex]
            w = {p: rng.randint(1, 4) for p in bp}
        else:
            while True:
                bp = rng.sample(P, rng.randint(4, min(9, len(P))))
                if is_rank3(bp, restrict(bp, L)):
                    break
            b = 1 if kind == "b1" else rng.choice((2, 3))
            w = {p: b for p in bp}
        others = [p for p in P if p not in bp]
        ins = rng.sample(others, rng.randint(1, min(7, len(others))))
        for p in ins:
            w[p] = rng.randint(1, 5)
        pts = bp + ins
        Ls = restrict(pts, L)
        if kind == "b1":
            r = R.base1(bp, restrict(bp, L), w)
        elif kind == "b2":
            r = R.base2(bp, restrict(bp, L), w[bp[0]])
        else:
            r = R.base3(m, apex, w, rng)
        if r is None:
            st["base falló"] += 1
            continue
        I0, s = r
        k0 = R.kappa(I0, s, sum(w[p] for p in bp))
        if kind == "b3":
            assert k0 == sum(w[p] for p in m)
        h = None
        for tr in range(30):
            order = ins[:]
            rng.shuffle(order)
            if rng.random() < 0.6:
                order.sort(key=lambda p: -w[p])
            # j=1: probar cada grupo como designado
            gs1 = R.groups(order[0], bp, Ls, w)
            any_ok = False
            for G1 in gs1:
                ok, why, des = R.condiciones(bp, order, Ls, w, k0, G1[0])
                if ok:
                    any_ok = True
                    I, why2 = R.construir(I0, s, bp, order, des, Ls, w, rng)
                    if h is None:
                        h = hvec_count(w, Ls)
                    if I is None:
                        st["FALLA seccion con condiciones"] += 1
                        print("FALLA", kind, pts, w, order, why2, flush=True)
                    else:
                        okv, wv = verify(I, h)
                        st["I verificado" if okv else "FALLA ideal"] += 1
                        if not okv:
                            print("FALLA ideal", kind, pts, w, order, wv, flush=True)
                    break
            if not any_ok:
                st["condiciones no valen"] += 1
                # ¿el más pesado en j>=2 pierde algo?
                if len(order) <= 6 and all_designations_ok(bp, order, Ls, w, k0):
                    st["FALLA: otra designación sí cumple"] += 1
                    print("DESIGNACION", kind, pts, w, order, flush=True)
            elif len(order) <= 6:
                st["cond. con más pesado (control)"] += 1
        if it % 500 == 0:
            print("iter", it, dict(st), "%.0fs" % (time.time() - t0), flush=True)
    print("teorema I:", dict(st))

# ------------------------------------------------------------ lema 7.1
def serie_pila(floors):
    P = Counter()
    h0 = 0
    for a, comp in floors:
        E = R.escalera(comp)
        for (x, y) in E:
            for z in range(h0, h0 + a):
                P[x + y + z] += 1
        h0 += a
    D = max(P) if P else 0
    return [P.get(i, 0) for i in range(D + 1)]

def por_1my3(p, deg):
    out = [0] * (deg + 1)
    c = [1, -3, 3, -1]
    for i, x in enumerate(p):
        for j, y in enumerate(c):
            if i + j <= deg:
                out[i + j] += x * y
    return out

def lema71(N, seed):
    rng = random.Random(seed)
    nid = 0
    for it in range(N):
        n = rng.randint(6, 30)
        K = rng.randint(3, n - 3)
        h = n - K
        floors, z = [], 0
        while z < h:
            a = 1 if (h - z == 1 or rng.random() < 0.5) else 2
            W = n - z - a
            # composición al azar con >= 2 partes
            k = rng.randint(2, max(2, min(W, 8)))
            cuts = sorted(rng.sample(range(1, W), k - 1))
            comp = [b - a_ for a_, b in zip([0] + cuts, cuts + [W])]
            floors.append((a, comp)); z += a
        P = serie_pila(floors)
        x, y = Counter(), Counter()
        for a, comp in floors:
            for c in comp:
                (x if a == 1 else y)[c] += 1
        Lam = {c + 1: x[c] + y[c] + y[c - 1] for c in range(2, n + 2)}
        lam = {l: Lam.get(l, 0) - Lam.get(l + 1, 0) for l in range(3, n + 1)}
        T = [0] * (n - 2)
        T[0] += 1
        T[h] -= 1
        for l in range(3, n + 1):
            T[n - l] -= lam[l]
        assert por_1my3(P, n - 3) == T, (n, K, floors)
        nid += 1
    print("lema 7.1: identidad de la suma por franjas en", nid, "pilas al azar")
    # dependencia sólo de n y masas >= 3, y pilas D' / dilatadas con geometrías reales
    grupos = defaultdict(set)
    nreal = 0
    for it in range(N):
        q = rng.choice((2, 3, 5))
        Pp, L = pg(q)
        S = rng.sample(Pp, rng.randint(3, min(10, len(Pp))))
        Ls = restrict(S, L)
        if not is_rank3(S, Ls):
            continue
        w = {p: rng.choice((1, 2)) for p in S}
        hv = tuple(hvec_count(w, Ls))
        n = sum(w.values())
        key = (n, tuple(sorted(R.mass(Lx, w) for Lx in Ls if R.mass(Lx, w) >= 3)))
        grupos[key].add(hv)
        # pila D' (pesos uno) o dilatada (todos dobles): condición del lema y H
        if all(v == 1 for v in w.values()) or all(v == 2 for v in w.values()):
            b = w[S[0]]
            G = R.MN.Geo(S, [list(Lx) for Lx in Ls], {p: 1 for p in S})
            n1, K1, sec = R.MD.profile(G)
            fl, why = R.MD.dprime_floors(n1, K1, sec)
            if fl is None:
                continue
            fl = [(b * a, [b * c for c in comp]) for a, comp in fl]
            Pser = serie_pila(fl)
            assert Pser == list(hv), ("pila", S, w)
            x, y = Counter(), Counter()
            for a, comp in fl:
                for c in comp:
                    (x if a == 1 else y)[c] += 1
            masses = sorted((R.mass(Lx, w) for Lx in Ls), reverse=True)[1:]  # sin la terminal
            for c in range(2, n + 1):
                assert x[c] + y[c] + y[c - 1] == sum(1 for m_ in masses if m_ >= c + 1), ("cond", S, w, c)
            nreal += 1
    malos = [k for k, v in grupos.items() if len(v) > 1]
    print("lema 7.1: perfiles (n, masas>=3) distintos", len(grupos), "con más de un vector h:", len(malos))
    print("pilas reales verificadas:", nreal)

if __name__ == "__main__":
    if sys.argv[1] == "I":
        teorema_I(int(sys.argv[2]), int(sys.argv[3]))
    else:
        lema71(int(sys.argv[2]), int(sys.argv[3]))
