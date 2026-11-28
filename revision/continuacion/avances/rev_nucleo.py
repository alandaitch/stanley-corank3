# Núcleo propio del revisor. No importa código del material.
# Geometrías ponderadas de rango 3, vector h del dual por definición, verificador de ideales.
import itertools, random
from math import comb

def check_space(pts, lines):
    """Cada par de clases en exactamente una recta; rango 3."""
    seen = set()
    for L in lines:
        for a, b in itertools.combinations(sorted(L), 2):
            assert (a, b) not in seen, "par repetido"
            seen.add((a, b))
    P = sorted(pts)
    for a, b in itertools.combinations(P, 2):
        assert (a, b) in seen, "par sin recta"
    assert len(P) >= 3 and not any(set(P) <= set(L) for L in lines), "rango < 3"

def restrict(pts, lines):
    S = set(pts)
    out = []
    for L in lines:
        M = frozenset(p for p in L if p in S)
        if len(M) >= 2:
            out.append(M)
    return out

def is_rank3(pts, lines):
    S = set(pts)
    return len(S) >= 3 and not any(S <= set(L) for L in lines)

def _hpoly_from_f(f, n):
    """f[i] = independientes de tamaño i del dual (rango d=n-3). h(y)=sum f_i y^i (1-y)^(d-i)."""
    d = n - 3
    h = [0] * (d + 1)
    for i in range(d + 1):
        if f[i] == 0:
            continue
        e = d - i
        for j in range(e + 1):
            h[i + j] += f[i] * comb(e, j) * (-1) ** j
    while len(h) > 1 and h[-1] == 0:
        h.pop()
    return h

def hvec_count(w, lines):
    """Vector h de N* contando subconjuntos no generadores de N:
    vacío, subconjuntos de una clase, subconjuntos de una recta que tocan dos clases o más."""
    n = sum(w.values())
    ns = [0] * (n + 1)
    ns[0] = 1
    for p, a in w.items():
        for s in range(1, a + 1):
            ns[s] += comb(a, s)
    for L in lines:
        poly = [1]
        for p in L:
            a = w[p]
            q = [comb(a, s) for s in range(a + 1)]
            r = [0] * (len(poly) + a)
            for i, x in enumerate(poly):
                for j, y in enumerate(q):
                    r[i + j] += x * y
            poly = r
        poly[0] -= 1
        for p in L:
            for s in range(1, w[p] + 1):
                poly[s] -= comb(w[p], s)
        for s, c in enumerate(poly):
            ns[s] += c
    f = [comb(n, n - i) - ns[n - i] for i in range(n + 1)]
    return _hpoly_from_f(f, n)

def hvec_brute(w, lines):
    """Por definición: recorre todos los vectores de multiplicidad (k_p) y decide si el soporte genera."""
    P = sorted(w)
    n = sum(w.values())
    Ls = [set(L) for L in lines]
    f = [0] * (n + 1)
    for ks in itertools.product(*[range(w[p] + 1) for p in P]):
        sup = [p for p, k in zip(P, ks) if k > 0]
        if len(sup) <= 1:
            continue
        if any(set(sup) <= L for L in Ls):
            continue
        size = sum(ks)
        c = 1
        for p, k in zip(P, ks):
            c *= comb(w[p], k)
        f[n - size] += c  # complemento independiente en el dual
    return _hpoly_from_f(f, n)

def verify(I, h):
    """Cierre por divisores, pureza y función de Hilbert. Devuelve (ok, motivo)."""
    I = set(I)
    for m in I:
        if min(m) < 0:
            return False, "coordenada negativa"
        for i in range(3):
            if m[i] > 0:
                v = list(m); v[i] -= 1
                if tuple(v) not in I:
                    return False, "no cerrado en %s" % (m,)
    cnt = {}
    maxdeg = set()
    for m in I:
        d = sum(m)
        cnt[d] = cnt.get(d, 0) + 1
        if all(tuple(m[j] + (1 if j == i else 0) for j in range(3)) not in I for i in range(3)):
            maxdeg.add(d)
    D = max(cnt) if cnt else -1
    hv = [cnt.get(i, 0) for i in range(D + 1)]
    if hv != list(h):
        return False, "hilbert %s vs %s" % (hv[:6], list(h)[:6])
    if len(maxdeg) != 1:
        return False, "no puro: grados maximales %s" % sorted(maxdeg)
    return True, "ok"

# ---------------------------------------------------------------- planos

def pg(q):
    """PG(2,q), q primo."""
    pts = [(1, a, b) for a in range(q) for b in range(q)] + [(0, 1, b) for b in range(q)] + [(0, 0, 1)]
    idx = {p: i for i, p in enumerate(pts)}
    lines = []
    for u in pts:
        lines.append(frozenset(idx[p] for p in pts if (u[0]*p[0] + u[1]*p[1] + u[2]*p[2]) % q == 0))
    return list(range(len(pts))), lines

class GF:
    """Cuerpo finito chico por tabla: q primo o q en {4,8,9}."""
    POL = {4: (2, [1, 1, 1]), 8: (2, [1, 1, 0, 1]), 9: (3, [2, 2, 1])}  # coef. bajo->alto, mónico
    def __init__(self, q):
        self.q = q
        if q in self.POL:
            p, pol = self.POL[q]
            k = len(pol) - 1
            els = list(itertools.product(range(p), repeat=k))
            self.els = els
            idx = {e: i for i, e in enumerate(els)}
            def mul(a, b):
                r = [0] * (2 * k - 1)
                for i in range(k):
                    for j in range(k):
                        r[i + j] = (r[i + j] + a[i] * b[j]) % p
                for d in range(2 * k - 2, k - 1, -1):
                    c = r[d]
                    if c:
                        for t in range(k + 1):
                            r[d - k + t] = (r[d - k + t] - c * pol[t]) % p
                return tuple(r[:k])
            self.add = [[idx[tuple((a[i] + b[i]) % p for i in range(k))] for b in els] for a in els]
            self.mul = [[idx[mul(a, b)] for b in els] for a in els]
        else:
            self.add = [[(a + b) % q for b in range(q)] for a in range(q)]
            self.mul = [[(a * b) % q for b in range(q)] for a in range(q)]

def td_affine(t, q):
    """t columnas de AG(2,q) más el punto del infinito de las columnas (centro). TD(t,q)."""
    F = GF(q)
    pts = [(x, y) for x in range(t) for y in range(q)]
    idx = {p: i for i, p in enumerate(pts)}
    c = len(pts)
    lines = [frozenset([idx[(x, y)] for y in range(q)] + [c]) for x in range(t)]
    for s in range(q):
        for b in range(q):
            lines.append(frozenset(idx[(x, F.add[F.mul[s][x]][b])] for x in range(t)))
    return list(range(c + 1)), lines, c

def td_projective(q):
    """PG(2,q) con un punto distinguido: TD(q+1,q) con centro (q primo)."""
    pts, lines = pg(q)
    return pts, lines, pts[-1]

def random_latin(g, rng):
    """Cuadrado latino al azar por cadena de Jacobson-Matthews simplificada: se parte del cíclico
    y se permutan filas, columnas y símbolos, luego se aplican intercambios de intercalares."""
    while True:
        L = [[(r + c) % g for c in range(g)] for r in range(g)]
        # aleatorización por retroceso con orden aleatorio (cualquier cuadrado latino)
        sq = [[None] * g for _ in range(g)]
        def bt(pos):
            if pos == g * g:
                return True
            r, c = divmod(pos, g)
            cand = list(range(g)); rng.shuffle(cand)
            for v in cand:
                if all(sq[r][j] != v for j in range(c)) and all(sq[i][c] != v for i in range(r)):
                    sq[r][c] = v
                    if bt(pos + 1):
                        return True
            sq[r][c] = None
            return False
        if bt(0):
            return sq

def is_cyclic_isotope_trivial(sq):
    g = len(sq)
    return all(sq[r][c] == (sq[r][0] + sq[0][c] - sq[0][0]) % g for r in range(g) for c in range(g))

def td_from_mols(squares, g):
    """TD(t,g), t = 2 + len(squares): grupos = filas, columnas, símbolos de cada cuadrado."""
    t = 2 + len(squares)
    pts = [(i, y) for i in range(t) for y in range(g)]
    idx = {p: i for i, p in enumerate(pts)}
    c = len(pts)
    lines = [frozenset([idx[(i, y)] for y in range(g)] + [c]) for i in range(t)]
    for r in range(g):
        for col in range(g):
            lines.append(frozenset([idx[(0, r)], idx[(1, col)]] + [idx[(2 + k, S[r][col])] for k, S in enumerate(squares)]))
    return list(range(c + 1)), lines, c
