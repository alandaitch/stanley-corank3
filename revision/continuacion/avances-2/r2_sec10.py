# Ataque a la sección 10: lema 10.0, teorema 10.1, corolario 10.2 y proposición 10.3. Código propio.
import random, sys, itertools, time
from collections import Counter
from r2_nucleo import *
from r2_insercion import insertar

# ---------------------------------------------------------------- espacios
def gf4():
    # elementos 0..3 como polinomios en w sobre F2, w^2 = w + 1
    def mul(a, b):
        r = 0
        for i in range(2):
            if b >> i & 1: r ^= a << i
        if r & 4: r ^= 0b111
        return r
    return [[a ^ b for b in range(4)] for a in range(4)], [[mul(a, b) for b in range(4)] for a in range(4)]

def ag(q):
    if q == 4:
        add, mul = gf4()
    else:
        add = [[(a + b) % q for b in range(q)] for a in range(q)]
        mul = [[(a * b) % q for b in range(q)] for a in range(q)]
    pts = [(x, y) for x in range(q) for y in range(q)]
    idx = {p: i for i, p in enumerate(pts)}
    Ls = [frozenset(idx[(x, add[mul[m][x]][c])] for x in range(q)) for m in range(q) for c in range(q)]
    Ls += [frozenset(idx[(c, y)] for y in range(q)) for c in range(q)]
    return list(range(q * q)), Ls

def pg4():
    add, mul = gf4()
    vecs = [(1, a, b) for a in range(4) for b in range(4)] + [(0, 1, b) for b in range(4)] + [(0, 0, 1)]
    idx = {v: i for i, v in enumerate(vecs)}
    def dot(u, v):
        r = 0
        for i in range(3): r = add[r][mul[u[i]][v[i]]]
        return r
    return list(range(21)), [frozenset(idx[v] for v in vecs if dot(u, v) == 0) for u in vecs]

def sts13():
    B = set()
    for base in ((0, 1, 4), (0, 2, 7)):
        for s in range(13):
            B.add(frozenset((x + s) % 13 for x in base))
    return list(range(13)), list(B)

def pg32():
    vs = [v for v in range(1, 16)]
    idx = {v: i for i, v in enumerate(vs)}
    B = {frozenset((idx[a], idx[b], idx[a ^ b])) for a in vs for b in vs if a < b}
    return list(range(15)), list(B)

def steiner():
    out = []
    for q in (3, 5, 7): out.append(("PG(2,%d)" % q,) + tuple(pg(q)))
    out.append(("PG(2,4)",) + tuple(pg4()))
    for q in (3, 4, 5, 7): out.append(("AG(2,%d)" % q,) + tuple(ag(q)))
    out.append(("STS(13)",) + tuple(sts13()))
    out.append(("STS(15)=PG(3,2)",) + tuple(pg32()))
    return out

# ---------------------------------------------------------------- lema 10.0 y teorema 10.1
def q1_de(G):
    n, K, L0, mL = perfil(G)
    k = n - K
    J = max(mL) - 1 if mL else 0
    return sum(1 for i in range(1, J + 1) if sum(max(m - i, 0) for m in mL) >= k), K, k

def receta_101(pts, lines, x, a, b, rng, forzar=False):
    """Devuelve (estado, info). estado in {'nohip','ok','FALLA','fuera'}."""
    Sp = [p for p in pts if p != x]
    Gs = Geo(Sp, lines, {p: 1 for p in Sp})
    if not Gs.rank3():
        return "nohip", "S' sin rango 3"
    q1, Kp, kp = q1_de(Gs)
    Gfull = Geo(pts, lines, {p: 1 for p in pts})
    tam = sorted((len(L) for L in Gfull.thru(x)), reverse=True)
    hip = all(t <= q1 + 3 for t in tam[1:])
    if not hip and not forzar:
        return "nohip", None
    Gm = gamma_simple(Gs)
    assert Gm is not None
    # lema 10.0
    sec = [m for m in Gm if m[1] == 0]
    cota = len(Sp) - 3 - q1
    lema = max(m[0] + m[2] for m in sec) <= cota
    holg = cota - max(m[0] + m[2] for m in sec)
    I0 = dilatar(Gm, b)
    I0 = {(m[1], m[0], m[2]) for m in I0}      # apilar en la coordenada y de Gamma
    w = {p: b for p in Sp}; w[x] = a
    G = Geo(pts, lines, w)
    I, mot, reg = insertar(G, I0, Sp, [x], rng)
    if I is None:
        return ("fuera" if not hip else "FALLA"), (mot, q1, tam[:3], lema)
    ok, why = verificar(I, hvec(G))
    if not lema:
        return "FALLA", ("lema 10.0", q1)
    return ("ok" if ok else "FALLA"), (why, q1, tam[:3], holg)

def main(semilla=7):
    rng = random.Random(semilla)
    st = Counter(); ej = []
    t0 = time.time()
    # (1) sistemas de Steiner completos, todos los x por simetría basta uno; a, b variados
    for nombre, pts, lines in steiner():
        for (a, b) in [(1, 1), (2, 1), (5, 1), (1, 2), (3, 2), (1, 3)]:
            if len(pts) * b > 70 and b > 1: continue
            if len(pts) > 40 and (a, b) not in [(1, 1), (2, 1), (1, 2)]: continue
            x = rng.choice(pts)
            e, info = receta_101(pts, lines, x, a, b, rng)
            st["Steiner %s" % e] += 1
            if e != "ok": ej.append((nombre, a, b, e, info))
    # (2) subconjuntos al azar de PG(2,q) y AG(2,q)
    fuentes = [("PG", q) for q in (3, 5, 7)] + [("AG", q) for q in (3, 4, 5, 7)]
    for _ in range(int(sys.argv[1]) if len(sys.argv) > 1 else 600):
        tipo, q = rng.choice(fuentes)
        P, Ls = pg(q) if tipo == "PG" else ag(q)
        sub = rng.sample(P, rng.randint(6, min(len(P), 26)))
        x = rng.choice(sub)
        a = rng.choice([1, 1, 2, 3]); b = rng.choice([1, 1, 2, 2, 3])
        if len(sub) * b > 60: b = 1
        e, info = receta_101(sub, Ls, x, a, b, rng)
        st["azar %s" % e] += 1
        if e == "FALLA": ej.append((tipo, q, sorted(sub), x, a, b, info))
        if e == "nohip":
            # (3) fuera de la hipótesis: forzar la receta
            e2, info2 = receta_101(sub, Ls, x, a, b, rng, forzar=True)
            if e2 != "nohip":
                st["fuera de hipótesis: %s" % ("ok" if e2 == "ok" else "falla")] += 1
    for k in sorted(st): print(k, st[k])
    for e in ej[:8]: print("EJ", e)
    print("%.0fs" % (time.time() - t0))

if __name__ == "__main__":
    main()
