# Revisión del grupo 1 (un punto pesado, teorema 3).
# Construcción propia según el texto (lema 3, proposición 2, lema 1, lema 0) y, aparte,
# el ideal de torres.py. Ambos se comparan con el vector h por definición del TD real.
import os, sys, random, itertools, time
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
from rev_nucleo import *
MAT = os.path.join(AQUI, "..", "..", "..", "avances-2026-11-28", "un-punto-pesado")

def torres_ideal(t, g, a):
    sys.path.insert(0, MAT)
    import torres
    return torres.ideal_N(t, g, a)[0]

# ---------------- lema 3, tal como está escrito
def matriz(m, g):
    assert g >= m >= 0
    N = {}
    def add(w, c, v=1):
        N[(w, c)] = N.get((w, c), 0) + v
    if m <= 1:
        if m == 1:
            add(1, 1, g)
        return N
    if g == m:
        for w in range(1, m):
            add(w, m - w); add(w, w)
        add(m, m)
        return N
    if g < 2 * m:
        r = g - m
        for w in range(r, m + 1):
            add(w, g - w); add(w, w)
        if r >= 2:
            for k, v in matriz(r - 1, g).items():
                add(*k, v)
        return N
    for k, v in list(matriz(m, m).items()) + list(matriz(m, g - m).items()):
        add(*k, v)
    return N

def sistema_ok(N, m, g):
    for w in range(1, m + 1):
        if sum(c * N.get((w, c), 0) for c in range(1, m + 1)) != g:
            return False
    for c in range(1, m + 1):
        if sum(w * N.get((w, c), 0) for w in range(1, m + 1)) != g:
            return False
    return all(v >= 0 and 1 <= k[0] <= m and 1 <= k[1] <= m for k, v in N.items())

# ---------------- proposición 2 + lema 1 + lema 0
def escalera(comp):
    W = sum(comp)
    cuts = list(itertools.accumulate(comp))[:-1]
    return {(x, y) for l in cuts for x in range(W - l) for y in range(l)}

def pared(t, g, N, rng=None):
    """Marcas: en la torre c, cada fila usa la misma composición (orden fijo por torre)."""
    W = t * g
    comp = {}
    for c in range(1, t):
        parts = []
        for w in range(1, g + 1):
            parts += [w] * N.get((w, c), 0)
        if rng:
            rng.shuffle(parts)
        assert sum(parts) == g
        comp[c] = parts
    U = set()
    for y in range((t - 1) * g):
        j = y // g + 1
        for a in range(t - j):
            x0 = a * g
            for w in comp[t - 1 - a]:
                x0 += w
                U.add((x0 - 1, y))
    return U

def dist_def(E, U):
    """d(x) = min{|u|-|x| : u en U, u >= x}, por definición."""
    Ul = list(U)
    return {x: min(u[0] + u[1] - x[0] - x[1] for u in Ul if u[0] >= x[0] and u[1] >= x[1]) for x in E}

def dist_dp(E, U):
    d = {}
    for x in sorted(E, key=lambda v: -(v[0] + v[1])):
        if x in U:
            d[x] = 0
        else:
            d[x] = 1 + min(d[v] for v in ((x[0] + 1, x[1]), (x[0], x[1] + 1)) if v in E)
    return d

def gamma(E, d, W, a):
    I = {(x, y, z) for (x, y) in E for z in range(a)}
    for (x, y), dv in d.items():
        for z in range(W - 2 - x - y - dv):
            I.add((x, y, a + z))
    return I

def propio(t, g, a, N=None, rng=None, definicion=False):
    W = t * g
    if N is None:
        N = matriz(t - 1, g)
    E = escalera([g] * t)
    U = pared(t, g, N, rng)
    assert U <= E
    d = dist_def(E, U) if definicion else dist_dp(E, U)
    return gamma(E, d, W, a), d

def histograma_M(d, t, g):
    from collections import Counter
    c = Counter(d.values())
    return all(c.get(v, 0) == g * g * max(t - 1 - v, 0) for v in range(max(c) + 1))

# ---------------- todas las soluciones del sistema de la proposición 2 (casos chicos)
def todas_soluciones(t, g):
    """N_{w,c}, 1<=w<=g, 1<=c<=t-1, con sum_w w N_{w,c}=g y g sum_c c N_{w,c}=b_w (b_w=g^2 si w<=t-1)."""
    cols = []
    def parts(nleft, maxw):  # particiones de g en partes <= g como vector de conteos
        if nleft == 0:
            yield {}
            return
        for w in range(min(maxw, nleft), 0, -1):
            for rest in parts(nleft - w, w):
                r = dict(rest); r[w] = r.get(w, 0) + 1
                yield r
    P = list(parts(g, g))
    for choice in itertools.product(P, repeat=t - 1):
        ok = True
        for w in range(1, g + 1):
            s = sum(c * choice[c - 1].get(w, 0) for c in range(1, t))
            if g * s != (g * g if w <= t - 1 else 0):
                ok = False; break
        if ok:
            yield {(w, c): choice[c - 1].get(w, 0) for c in range(1, t) for w in range(1, g + 1)}

# ---------------- lema 4 (estiramiento)
def estirar(G, ax, c):
    out = {w for w in G if w[ax] <= c}
    for w in G:
        if w[ax] >= c:
            v = list(w); v[ax] += 1; out.add(tuple(v))
    return out

def instancias(full):
    qs_af = (2, 3, 4, 5, 7, 8, 9, 11) if full else (2, 3, 4, 5)
    for q in qs_af:
        for t in range(2, q + 1):
            yield "AG(2,%d) t=%d" % (q, t), t, q, td_affine(t, q)
    for q in ((2, 3, 5, 7, 11) if full else (2, 3)):
        yield "PG(2,%d)" % q, q + 1, q, td_projective(q)
    rng = random.Random(7)
    for g in range(2, 10 if full else 6):
        for k in range(3):
            sq = random_latin(g, rng)
            tag = "latino%d-%d%s" % (g, k, "" if not is_cyclic_isotope_trivial(sq) else "(cicl)")
            yield tag, 3, g, td_from_mols([sq], g)

def main(full):
    t0 = time.time()
    # 1. lema 3
    nm = 0
    for m in range(0, 61 if full else 25):
        for g in range(m, 5 * m + 6):
            assert sistema_ok(matriz(m, g), m, g), (m, g); nm += 1
    print("lema 3: matrices correctas", nm, flush=True)
    # 2. TD reales
    pesos = (1, 2, 3, 5, 12)
    nid = 0
    for tag, t, g, (pts, lines, c) in instancias(full):
        check_space(pts, lines)
        assert g >= max(2, t - 1)
        for a in pesos:
            w = {p: 1 for p in pts}; w[c] = a
            h = hvec_count(w, lines)
            if len(pts) <= 10 and a <= 3:
                assert h == hvec_brute(w, lines), tag
            definicion = (t * g <= 30)
            I, d = propio(t, g, a, definicion=definicion)
            assert histograma_M(d, t, g), (tag, "M")
            ok, why = verify(I, h)
            if not ok:
                print("FALLA propio", tag, a, why, flush=True)
            I2 = torres_ideal(t, g, a)
            ok2, why2 = verify(I2, h)
            if not ok2:
                print("FALLA torres", tag, a, why2, flush=True)
            nid += 2
        print(tag, "W=%d ok" % (t * g), "%.0fs" % (time.time() - t0), flush=True)
    print("ideales verificados (propio + torres):", nid, flush=True)
    # 3. todas las soluciones del sistema, orden aleatorio dentro de la torre
    rng = random.Random(3)
    ns = 0
    for t, g in [(2, 2), (2, 3), (3, 2), (3, 3), (3, 4), (4, 3), (3, 5), (4, 4), (5, 4), (3, 6), (4, 5)]:
        pts, lines, c = td_affine(t, g) if g in (2, 3, 4, 5) and t <= g else td_from_mols([random_latin(g, rng)], g) if t == 3 else (None, None, None)
        if pts is None:
            if (t, g) == (4, 3):
                pts, lines, c = td_projective(3)
            else:
                continue
        for N in todas_soluciones(t, g):
            for a in (1, 3):
                w = {p: 1 for p in pts}; w[c] = a
                I, d = propio(t, g, a, N=N, rng=rng, definicion=True)
                ok, why = verify(I, hvec_count(w, lines))
                assert histograma_M(d, t, g)
                if not ok:
                    print("FALLA solucion", t, g, N, why)
                ns += 1
    print("todas las soluciones del sistema: ideales verificados", ns, flush=True)
    # 4. lema 4: estirar ideales de N(a0) en el eje z con c=a0-1 y en otros ejes/c si valen las hipótesis
    nl = 0
    for t, g in [(2, 2), (3, 3), (4, 3), (3, 4)]:
        pts, lines, c = td_projective(3) if (t, g) == (4, 3) else td_affine(t, g) if t <= g else None
        for a0 in (1, 2):
            G = propio(t, g, a0)[0]
            for ax in range(3):
                for cc in range(0, 8):
                    maxi = [v for v in G if all(tuple(v[j] + (j == i) for j in range(3)) not in G for i in range(3))]
                    if any(v[ax] < cc for v in maxi):
                        continue
                    X = set()
                    for v in G:
                        if v[ax] >= cc:
                            u = list(v); u[ax] += 1; u = tuple(u)
                            if u not in G:
                                X.add(u)
                    wa = {p: 1 for p in pts}
                    wa[c] = a0; h0 = hvec_count(wa, lines)
                    wa[c] = a0 + 1; h1 = hvec_count(wa, lines)
                    serieX = [0] * (len(h1))
                    for u in X:
                        serieX[sum(u)] += 1 if sum(u) < len(serieX) else 10 ** 6
                    dif = [h1[i] - (h0[i] if i < len(h0) else 0) for i in range(len(h1))]
                    if serieX != dif:
                        continue
                    Gc, cc2 = G, cc
                    for s in range(1, 4):
                        Gc = estirar(Gc, ax, cc2); cc2 += 1
                        wa[c] = a0 + s
                        ok, why = verify(Gc, hvec_count(wa, lines))
                        assert ok, ("lema 4", t, g, a0, ax, cc, s, why)
                        nl += 1
    print("lema 4: estiramientos verificados", nl, flush=True)
    print("tiempo total %.0fs" % (time.time() - t0))

if __name__ == "__main__":
    main(len(sys.argv) > 1 and sys.argv[1] == "full")
