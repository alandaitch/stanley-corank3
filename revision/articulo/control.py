"""Control propio del articulo simple_dual.tex. No importa codigo del repositorio.

Modos:
  reales SEMILLA CANTIDAD : espacios lineales reales (familias y azar). Prueba cada recta maxima como L0.
  numerico AREAMAX        : datos numericos (K, k, rectas) con area <= AREAMAX. Prueba los Lemas 2 y 3 con (1) y (2).
Controla: Lema 1, cota de de Bruijn-Erdos, Observacion de ofertas, Lema 2 (fila f_p), invariante de cargos,
identidad de desperdicio (3), Lema 3, Proposicion 4, Algoritmo D original, construccion de la seccion 5,
cortes, identidad de escalera, t_c, cierre, pureza y vector h (formula y, para n chico, fuerza bruta).
"""
import itertools
import random
import sys
from math import comb


# ---------- espacios lineales ----------
def completar(n, lines):
    cub = set()
    for L in lines:
        for a, b in itertools.combinations(sorted(L), 2):
            assert (a, b) not in cub
            cub.add((a, b))
    out = [frozenset(L) for L in lines]
    for a, b in itertools.combinations(range(n), 2):
        if (a, b) not in cub:
            out.append(frozenset((a, b)))
    return out


def es_espacio(n, lines):
    cnt = {}
    for L in lines:
        for a, b in itertools.combinations(sorted(L), 2):
            cnt[(a, b)] = cnt.get((a, b), 0) + 1
    return len(cnt) == comb(n, 2) and all(v == 1 for v in cnt.values()) and all(len(L) < n for L in lines)


def pg(q):
    pts = []
    for x in range(q):
        for y in range(q):
            pts.append((x, y, 1))
    for x in range(q):
        pts.append((x, 1, 0))
    pts.append((1, 0, 0))
    idx = {p: i for i, p in enumerate(pts)}
    lines = []
    for L in pts:
        lines.append(frozenset(idx[p] for p in pts if (L[0] * p[0] + L[1] * p[1] + L[2] * p[2]) % q == 0))
    return len(pts), lines


def ag(q):
    n, lines = pg(q)
    inf = set(range(q * q, n))
    lines = [L for L in lines if not L <= inf]
    lines = [frozenset(x for x in L if x not in inf) for L in lines]
    return q * q, lines


def restringir(n, lines, borrar):
    keep = [x for x in range(n) if x not in borrar]
    ren = {x: i for i, x in enumerate(keep)}
    out = []
    for L in lines:
        M = frozenset(ren[x] for x in L if x in ren)
        if len(M) >= 2:
            out.append(M)
    return len(keep), out


def azar(rng, n, tam):
    cub = set()
    lines = []
    for _ in range(tam):
        s = rng.choice([3, 3, 4, 4, 5, 6, 7, 8, rng.randint(3, max(3, n - 2))])
        s = min(s, n - 1)
        for _ in range(30):
            L = rng.sample(range(n), s)
            pares = [(min(a, b), max(a, b)) for a, b in itertools.combinations(L, 2)]
            if not any(p in cub for p in pares):
                cub.update(pares)
                lines.append(L)
                break
    return n, completar(n, lines)


def rectas_generales(rng, r, largo):
    """r rectas en posicion general, cada una con 'largo' puntos (se cortan de a pares)."""
    pts = {}
    lines = [[] for _ in range(r)]
    for a, b in itertools.combinations(range(r), 2):
        pts[(a, b)] = len(pts)
        lines[a].append(pts[(a, b)])
        lines[b].append(pts[(a, b)])
    n = len(pts)
    for a in range(r):
        while len(lines[a]) < largo:
            lines[a].append(n)
            n += 1
    return n, completar(n, lines)


def familias(rng):
    out = []
    for q in (2, 3, 4, 5, 7):
        if q == 4:
            continue
        out.append(("PG", pg(q)))
        out.append(("AG", ag(q)))
        for _ in range(3):
            n, L = pg(q)
            out.append(("PG-borrado", restringir(n, L, set(rng.sample(range(n), rng.randint(1, n - 4))))))
            n, L = ag(q)
            if n > 5:
                out.append(("AG-borrado", restringir(n, L, set(rng.sample(range(n), rng.randint(1, n - 4))))))
    for n in range(3, 12):
        out.append(("casi-haz", (n, completar(n, [list(range(n - 1))]))))
        out.append(("uniforme", (n, completar(n, []))))
    for r in (2, 3, 4, 5):
        for largo in (r, r + 2, r + 5):
            if largo >= r - 1:
                out.append(("generales", rectas_generales(rng, r, max(largo, r - 1))))
    # dos rectas largas, disjuntas o secantes
    for a in range(3, 9):
        for c in range(3, a + 1):
            n = a + c
            out.append(("dos-disjuntas", (n, completar(n, [list(range(a)), list(range(a, n))]))))
            n = a + c - 1
            out.append(("dos-secantes", (n, completar(n, [list(range(a)), [0] + list(range(a, n))]))))
    return out


# ---------- datos ----------
def datos(n, lines, L0):
    K = len(L0)
    k = n - K
    ms = [len(L) - 1 for L in lines if L != L0]
    return K, k, ms


def param(K, k, ms):
    J = max(ms) - 1
    R = [sum(max(0, m - i) for m in ms) for i in range(J + 2)]
    beta = [sum(1 for m in ms if m >= i + 1) for i in range(J + 2)]
    return J, R, beta


def lema1(K, k, ms, L0=None, lines=None, n=None):
    J, R, beta = param(K, k, ms)
    b = beta[0]
    A = K * k + comb(k, 2)
    assert R[J + 1] == 0
    for i in range(J + 1):
        assert R[i] - R[i + 1] == beta[i]
    assert A == 2 * R[1] + sum(R[2:J + 1]) + b if J >= 1 else A == b + 2 * R[1]
    if J >= 1:
        assert J <= min(K - 2, k - 1)
        for i in range(1, J + 1):
            B = beta[i]
            assert R[i] - k <= comb(B, 2) - i * B, ("(1)", i)
        assert b >= k // 2 + comb(J, 2) + J
        assert b >= (K - 1) * (J + 1) + 1
    if lines is not None:
        assert len(lines) >= n  # de Bruijn-Erdos
        if J >= 1:
            for L1 in lines:
                if L1 != L0 and len(L1) == J + 2:
                    a = len(L0 & L1)
                    assert b >= (K - a) * (J + 2 - a) + 1
    return J, R, beta


# ---------- algoritmos ----------
class Falla(Exception):
    pass


def correr(K, k, ms, original=False, chequear=True):
    """Devuelve las cadenas. Filas: (largo, id). Chequea las afirmaciones de las secciones 3 y 4."""
    J, R, beta = param(K, k, ms)
    if J < 1:
        return [], {}
    b = beta[0]
    free = [(k, ("k", j)) for j in range(K)] + [(l, ("e", l)) for l in range(k - 1, 0, -1)]
    nu = [0] + R[1:J + 1]
    p = J
    paid = 0       # pago ponderado acumulado
    removed = 0    # largo retirado
    T = 0          # suma de u0 - u1
    reservas = []  # largos de reservas, en orden de creacion
    chains = []
    ronda = 0
    est = {"rondas": 0, "invariante_justo": 0}
    while p >= 1:
        if all(nu[i] == 0 for i in range(1, p + 1)):
            if original:
                break
            break
        ronda += 1
        free.sort(key=lambda r: -r[0])
        if chequear:
            wd = 2 * nu[1] + sum(nu[2:J + 1])
            area = sum(r[0] for r in free)
            W = removed - paid
            assert wd + b == area + W, "identidad (3)"
            # Lema 3 (solo D')
            if not original:
                for i in range(2, p + 1):
                    if nu[i] > 0:
                        assert nu[i - 1] > nu[i], ("Lema 3", ronda, i)
            # invariante de cargos sumado (solo D', donde W - T es exactamente lo cargado)
            if not original:
                z = len(reservas)
                assert z <= J - p
                g = sum(min(sum(1 for r in free if r[0] > rv), p) for rv in reservas)
                lhs = (W - T) + g
                rhs = sum(J - l for l in range(1, z + 1))
                assert lhs <= rhs, ("invariante", lhs, rhs)
                if lhs == rhs and z > 0:
                    est["invariante_justo"] += 1
            assert T <= k // 2
        if len(free) < p + 1:
            raise Falla("falta f_p")
        f = [r[0] for r in free]
        fp = f[p]
        u = [min(k, fp + p - i) for i in range(p + 1)]
        for i in range(p + 1):
            assert u[i] <= f[i], "u_i <= f_i"
        for i in range(p):
            assert u[i] - u[i + 1] in (0, 1)
            if u[i] == u[i + 1]:
                assert u[i] == k
        off = f if original else u
        q = 0
        while q < p and nu[q + 1] >= off[q + 1]:
            q += 1
        chain = []
        if q > 0:
            for i in range(1, q + 1):
                chain.append(off[i])
                nu[i] -= off[i]
            pay = off[1] + sum(off[1:q + 1])
            paid += pay
            rem = sum(f[:q + 1])
            removed += rem
            if not original:
                assert rem - pay == (u[0] - u[1]) + sum(f[i] - u[i] for i in range(q + 1))
                T += u[0] - u[1]
            else:
                T += u[0] - u[1]
                assert rem - pay == f[0] - f[1] <= (u[0] - u[1]) + (f[0] - u[0])
            del free[:q + 1]
        else:
            assert p >= 1
        prev = None
        for j in range(q + 1, p + 1):
            v = nu[j]
            if v == 0:
                prev = 0
                continue
            if prev == 0:
                raise Falla("resto positivo despues de un cero")
            if prev is not None and not v < prev:
                raise Falla("restos no decrecientes")
            if not original and chequear:
                assert v < u[j] <= f[j], "Prop 4: nu_j < u_j"
            prev = v
            for _ in range(2 if j == 1 else 1):
                cand = [r for r in free if r[0] >= v]
                if not cand:
                    raise Falla("salida sin fila")
                r = min(cand, key=lambda r: r[0])
                free.remove(r)
                removed += r[0]
                reservas.append(r[0])
            paid += v * (2 if j == 1 else 1)
            if chain and not chain[-1] > v:
                raise Falla("C1 en salida")
            chain.append(v)
            nu[j] = 0
        if chain:
            chains.append(chain)
        p = q
    if any(nu[1:]):
        raise Falla("necesidad sin pagar")
    est["rondas"] = ronda
    return chains, est


def valida(K, k, ms, chains):
    J, R, beta = param(K, k, ms)
    for c in chains:
        assert 1 <= len(c) <= J
        for a, b2 in zip(c, c[1:]):
            assert a > b2 or a == b2 == k, "C1"
        assert all(1 <= t <= k for t in c)
    for i in range(1, J + 1):
        assert sum(c[i - 1] for c in chains if len(c) >= i) == R[i], "C2"
    # C3: asignacion de filas por Hall en una recta (filas anidadas por largo): voraz de mayor a menor
    pedidos = sorted([c[j] for c in chains for j in range(len(c))] + [c[0] for c in chains], reverse=True)
    for s in range(1, k + 1):
        assert sum(1 for t in pedidos if t >= s) <= (K + k - s), "C3"


# ---------- seccion 5 ----------
def construir(n, K, k, chains, rng):
    def bricks(s):
        return [(ci, 1 + sum(1 for t in c if t >= s)) for ci, c in enumerate(chains) if c[0] >= s]
    W1 = n - 1
    br = bricks(1)
    parts = [("b", ci, w) for ci, w in br] + [("u", None, 1)] * (W1 - sum(w for _, w in br))
    rng.shuffle(parts)
    floors = [parts]
    for s in range(1, k):
        old = floors[-1]
        nb = dict(bricks(s + 1))
        aff = [i for i, x in enumerate(old) if x[0] == "b" and nb.get(x[1], 1) == x[2] - 1]
        for i, x in enumerate(old):
            if x[0] == "b":
                assert nb.get(x[1], 1) in (x[2], x[2] - 1)
        new = []
        if aff:
            last = aff[-1]
            for i, x in enumerate(old):
                if i in aff:
                    w = x[2] - 1
                    piece = ("b", x[1], w) if w >= 2 else ("u", None, 1)
                    new.append(piece)
                    if i != last:
                        new.append(("u", None, 1))
                else:
                    new.append(x)
        else:
            iu = [i for i, x in enumerate(old) if x[0] == "u"]
            assert iu
            drop = rng.choice(iu)
            new = [x for i, x in enumerate(old) if i != drop]
        assert sum(x[2] for x in new) == n - s - 1
        assert len(new) >= 2
        oc = cuts(old)
        for c in cuts(new):
            assert c in oc or c + 1 in oc, "cortes"
        floors.append(new)
    comps = [[x[2] for x in fl] for fl in floors]
    return comps


def cuts(parts):
    out, acc = set(), 0
    for x in parts[:-1]:
        acc += x[2] if isinstance(x, tuple) else x
        out.add(acc)
    return out


def escalera(comp):
    W = sum(comp)
    E = set()
    acc = 0
    for w in comp[:-1]:
        acc += w
        for a in range(W - acc):
            for c in range(acc):
                E.add((a, c))
    return E


def polimul(a, b):
    r = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                r[i + j] += x * y
    return r


def chequeo_ideal(n, K, k, ms, comps, hvec):
    G = set()
    prev = None
    for s, comp in enumerate(comps, start=1):
        E = escalera(comp)
        W = sum(comp)
        # identidad (1-y)^2 P_E
        P = [0] * (W + 1)
        for a, c in E:
            P[a + c] += 1
        lhs = polimul(polimul(P, [1, -1]), [1, -1])
        rhs = [0] * (W + 3)
        rhs[0] += 1
        for w in comp:
            rhs[W - w] -= 1
        rhs[W] += len(comp) - 1
        L = max(len(lhs), len(rhs))
        assert lhs + [0] * (L - len(lhs)) == rhs + [0] * (L - len(rhs)), "identidad de escalera"
        if prev is not None:
            assert E <= prev, "anidamiento"
        prev = E
        for a, c in E:
            G.add((a, c, s - 1))
    for (a, c, d) in G:
        for v in ((a - 1, c, d), (a, c - 1, d), (a, c, d - 1)):
            if min(v) >= 0:
                assert v in G, "cierre"
    for (a, c, d) in G:
        if (a + 1, c, d) not in G and (a, c + 1, d) not in G and (a, c, d + 1) not in G:
            assert a + c + d == n - 3, "pureza"
    cnt = [0] * (n - 2)
    for (a, c, d) in G:
        cnt[a + c + d] += 1
    assert cnt == hvec, ("Hilbert", cnt, hvec)
    # t_c
    t = {}
    for comp in comps:
        for w in comp:
            t[w] = t.get(w, 0) + 1
    for c in t:
        assert t[c] == sum(1 for m in ms if m + 1 >= c + 1), "t_c"
    return len(G)


def hvec_formula(n, sizes):
    # (1-y)^3 H = y^n Z(1/y); Z(x) = x^n - 1 - n(x-1) - sum_L [x^|L| - 1 - |L|(x-1)]
    # y^n Z(1/y) = 1 - y^n - n y^{n-1}(1-y) - sum_L [y^{n-|L|} - y^n - |L| y^{n-1}(1-y)]
    c = [0] * (n + 1)
    c[0] += 1
    c[n] -= 1
    c[n - 1] -= n
    c[n] += n
    for s in sizes:
        c[n - s] -= 1
        c[n] += 1
        c[n - 1] += s
        c[n] -= s
    # dividir por (1-y)^3
    h = c[:]
    for _ in range(3):
        out = [0] * len(h)
        acc = 0
        for i, x in enumerate(h):
            acc += x
            out[i] = acc
        h = out
    assert all(x == 0 for x in h[n - 2:]), "division exacta"
    return h[:n - 2]


def hvec_bruto(n, lines):
    """Vector h de M = N^* por definicion: independientes de M = complementos de generadores de N."""
    linesets = [frozenset(L) for L in lines]

    def genera(S):
        if len(S) < 3:
            return False
        return not any(S <= L for L in linesets)
    d = n - 3
    f = [0] * (d + 1)
    for mask in range(1 << n):
        S = frozenset(i for i in range(n) if mask >> i & 1)
        if genera(S):
            f[n - len(S)] += 1
    # h_j = sum_i f_i (-1)^{j-i} C(d-i, j-i)
    return [sum(f[i] * (-1) ** (j - i) * comb(d - i, j - i) for i in range(j + 1)) for j in range(d + 1)]


def un_espacio(nombre, n, lines, rng, est):
    assert es_espacio(n, lines), nombre
    sizes = [len(L) for L in lines]
    hv = hvec_formula(n, sizes)
    if n <= 13:
        assert hv == hvec_bruto(n, lines), ("h bruto", nombre)
        est["bruto"] += 1
    K = max(sizes)
    for L0 in [L for L in lines if len(L) == K][:4]:
        K, k, ms = datos(n, lines, L0)
        J, R, beta = lema1(K, k, ms, L0, lines, n)
        est["J%d" % min(J, 9)] = est.get("J%d" % min(J, 9), 0) + 1
        ch, e = correr(K, k, ms)
        est["inv_justo"] += e.get("invariante_justo", 0)
        valida(K, k, ms, ch) if J >= 1 else None
        try:
            chD, _ = correr(K, k, ms, original=True)
            if J >= 1:
                valida(K, k, ms, chD)
            est["D_ok"] += 1
        except Falla:
            est["D_falla"] += 1
            print("D original falla:", nombre, n, K, flush=True)
        if K + k <= 80:
            comps = construir(n, K, k, ch, rng)
            est["monomios"] += chequeo_ideal(n, K, k, ms, comps, hv)
            est["ideales"] += 1
            if J >= 1 and n <= 60:
                comps = construir(n, K, k, chD, rng)
                est["monomios"] += chequeo_ideal(n, K, k, ms, comps, hv)
                est["ideales_D"] += 1
        est["casos"] += 1


def modo_reales(semilla, cant):
    rng = random.Random(semilla)
    est = {k: 0 for k in ("casos", "bruto", "ideales", "ideales_D", "monomios", "D_ok", "D_falla", "inv_justo")}
    for nombre, (n, lines) in familias(rng):
        un_espacio(nombre, n, lines, rng, est)
    for _ in range(cant):
        n = rng.randint(4, 40)
        n, lines = azar(rng, n, rng.randint(1, 3 * n))
        un_espacio("azar", n, lines, rng, est)
    print("reales semilla %d:" % semilla, est, flush=True)


def modo_numerico(amax):
    tot = hyp = ok = fallo_sin = 0
    for K in range(3, amax):
        for k in range(1, amax):
            A = K * k + comb(k, 2)
            if A > amax:
                break

            def rec(pref, mx, left):
                if pref:
                    yield pref
                for s in range(mx, 2, -1):
                    if comb(s, 2) <= left and s - 2 <= k - 1:
                        pref.append(s)
                        yield from rec(pref, s, left - comb(s, 2))
                        pref.pop()
            for big in rec([], K, A):
                ms = [s - 1 for s in big] + [1] * (A - sum(comb(s, 2) for s in big))
                J, R, beta = param(K, k, ms)
                tot += 1
                b = beta[0]
                h1 = all(R[i] - k <= comb(beta[i], 2) - i * beta[i] for i in range(1, J + 1))
                h2 = b >= k // 2 + comb(J, 2) + J
                if h1 and h2:
                    hyp += 1
                    ch, _ = correr(K, k, ms)
                    valida(K, k, ms, ch)
                    ok += 1
                else:
                    try:
                        correr(K, k, ms, chequear=False)
                    except Falla:
                        fallo_sin += 1
    print("numerico area <= %d: %d datos | con (1) y (2): %d, D' bien con todos los chequeos: %d | fallas sin hipotesis: %d"
          % (amax, tot, hyp, ok, fallo_sin), flush=True)


if __name__ == "__main__":
    if sys.argv[1] == "reales":
        modo_reales(int(sys.argv[2]), int(sys.argv[3]))
    else:
        modo_numerico(int(sys.argv[2]))
