# Base independiente: geometria N = L u R, pilas en 1 eje, Lema 4, criterio de cobertura, ideal 3D, vector h.
import itertools, random

def Tn(j):
    return (j + 1) * (j + 2) // 2 if j >= 0 else 0

class Geo:
    """Matroide simple de rango 3 dada por sus rectas de 3 o mas puntos. Puntos 0..m-1."""
    def __init__(self, m, big_lines):
        self.m = m
        self.big = [frozenset(l) for l in big_lines if len(l) >= 3]
        self.lin = {}
        for p, q in itertools.combinations(range(m), 2):
            hit = [l for l in self.big if p in l and q in l]
            assert len(hit) <= 1, "dos rectas comparten dos puntos"
            self.lin[(p, q)] = hit[0] if hit else frozenset((p, q))
    def line(self, p, q):
        return self.lin[(p, q) if p < q else (q, p)]
    def all_lines(self):
        return set(self.lin.values())
    def classes(self, alive, j):
        """Clases paralelas de (N|alive)/j: rectas por j, sin j, dentro de alive."""
        seen = {}
        for q in alive:
            if q == j:
                continue
            l = self.line(j, q)
            seen.setdefault(l, set()).add(q)
        return [frozenset(v) for v in seen.values()]
    def collinear(self, pts):
        pts = list(pts)
        if len(pts) <= 2:
            return True
        l = self.line(pts[0], pts[1])
        return all(p in l for p in pts)
    def hvec(self, a):
        n = sum(a)
        lines = self.all_lines()
        d = [sum(1 for l in lines if p in l) for p in range(self.m)]
        return [Tn(t) - sum(Tn(t - n + sum(a[p] for p in l)) for l in lines)
                + sum((d[p] - 1) * Tn(t - n + a[p]) for p in range(self.m)) for t in range(n - 2)]
    def hvec_bases(self, a):
        """Vector h por borrado-contraccion: H_N = [a_p] H_{N/p} + y^{a_p} H_{N-p}. Control independiente de hvec."""
        def h2(ws):  # rango 2, clases de pesos ws: escalera
            W = sum(ws)
            if len(ws) < 2:
                return []
            cuts = list(itertools.accumulate(ws))[:-1]
            H = [0] * (W - 1)
            for x in range(W):
                for y in range(W):
                    if any(y < c and x < W - c for c in cuts):
                        H[x + y] += 1
            return H
        def rec(alive):
            alive = list(alive)
            if self.collinear(alive):
                return []
            p = alive[0]
            # elegir p tal que alive - p siga siendo de rango 3 o colineal: cualquiera sirve con la identidad general
            cls = self.classes(alive, p)
            hc = h2([sum(a[q] for q in c) for c in cls])
            rest = rec([q for q in alive if q != p])
            n_al = sum(a[q] for q in alive)
            H = [0] * (n_al - 2)
            for i in range(a[p]):
                for t, v in enumerate(hc):
                    H[t + i] += v
            for t, v in enumerate(rest):
                H[t + a[p]] += v
            return H
        return rec(range(self.m))

def cuts_of(order, a):
    """Cortes de un orden de clases: sumas prefijas propias."""
    out = []
    s = 0
    for c in order[:-1]:
        s += sum(a[q] for q in c)
        out.append(s)
    return out

def lema4(order_s, order_s1, delta, a):
    cs = cuts_of(order_s, a)
    for lp in cuts_of(order_s1, a):
        if not any(lp <= l <= lp + delta for l in cs):
            return False
    return True

def cobertura(order_s, order_s1, delta, a):
    """Criterio de cobertura: toda clase X de pi_s con peso > delta tiene una clase X' de pi_{s+1}
    con masa a la izquierda <= y masa a la derecha <=."""
    def lr(order):
        res = []
        tot = sum(sum(a[q] for q in c) for c in order)
        s = 0
        for c in order:
            w = sum(a[q] for q in c)
            res.append((s, w, tot - s - w))
            s += w
        return res
    A = lr(order_s)
    B = lr(order_s1)
    for (l, w, r) in A:
        if w > delta:
            if not any(l2 <= l and r2 <= r for (l2, w2, r2) in B):
                return False
    return True

def check_stack(geo, a, dels, orders):
    """Pila en 1 eje: dels = puntos borrados en orden; orders[s] = orden de clases de la etapa s."""
    alive = set(range(geo.m))
    for s, j in enumerate(dels):
        cls = set(geo.classes(alive, j))
        if set(orders[s]) != cls:
            return False, "clases mal en etapa %d" % s
        alive.discard(j)
    if not geo.collinear(alive):
        return False, "resto no colineal"
    for s in range(len(dels) - 1):
        if not lema4(orders[s], orders[s + 1], a[dels[s + 1]], a):
            return False, "Lema 4 falla en %d" % s
    return True, ""

def ideal_1eje(geo, a, dels, orders):
    """Gamma = union de E_s x [C_{s-1}, C_s) con E_s la escalera de pi_s. Coordenadas (x, y, z)."""
    G = set()
    C = 0
    alive_w = sum(a)
    for s, j in enumerate(dels):
        M = alive_w - C - a[j]
        cs = cuts_of(orders[s], a)
        for l in cs:
            for x in range(M - l):
                for z in range(l):
                    for y in range(C, C + a[j]):
                        G.add((x, y, z))
        C += a[j]
    return G

def check_ideal(G, hv, n):
    """Ideal de orden, puro de grado n-3, funcion de Hilbert hv."""
    for (x, y, z) in G:
        if x and (x - 1, y, z) not in G: return False, "no cerrado x"
        if y and (x, y - 1, z) not in G: return False, "no cerrado y"
        if z and (x, y, z - 1) not in G: return False, "no cerrado z"
    H = [0] * (n - 2)
    for (x, y, z) in G:
        d = x + y + z
        if d > n - 3: return False, "grado alto"
        H[d] += 1
        if d < n - 3 and (x + 1, y, z) not in G and (x, y + 1, z) not in G and (x, y, z + 1) not in G:
            return False, "maximal de grado bajo"
    if H != hv: return False, "Hilbert distinto"
    return True, ""
