"""Caminos de inflado: llegar a pesos arbitrarios con inflados tropicales de a una unidad.

Estado: (pesos a, conjunto T de maximos de un ideal puro que certifica (S, a)).
Paso: elegir un punto p y un apice tropical; cada maximo sube una unidad en su sector.
El paso vale si el nuevo ideal tiene la funcion de Hilbert de (S, a + e_p).
La verificacion compara numeradores exactos:
  (1-y)^3 H de la union de cajas, por inclusion y exclusion;
  1 - sum_L y^(n-w(L)) + sum_p (d_p-1) y^(n-a_p) + D y^n.
"""
import itertools
import random
import sys
import geom_local  # noqa: F401
import geom
from tropical import sector


def num_union(T):
    """Numerador (1-y)^3 H de la clausura de T, como dict grado -> coeficiente."""
    k = len(T)
    res = {}
    # inclusion y exclusion con poda: se recorre por subconjuntos via DFS de minimos
    def rec(i, mn, signo, vacio):
        if i == k:
            if vacio:
                return
            a, b, c = mn[0] + 1, mn[1] + 1, mn[2] + 1
            for e, s in ((0, 1), (a, -1), (b, -1), (c, -1), (a + b, 1), (a + c, 1), (b + c, 1), (a + b + c, -1)):
                res[e] = res.get(e, 0) + signo * s
            return
        rec(i + 1, mn, signo, vacio)
        t = T[i]
        if vacio:
            rec(i + 1, t, 1, False)
        else:
            rec(i + 1, (min(mn[0], t[0]), min(mn[1], t[1]), min(mn[2], t[2])), -signo, False)
    rec(0, None, 1, True)
    return {e: c for e, c in res.items() if c}


def num_objetivo(g):
    n = g.n
    res = {0: 1}
    D = -1
    for msk in g.lmask:
        e = n - g.w(msk)
        res[e] = res.get(e, 0) - 1
        D += 1
    for p in range(g.m):
        dp = len(g.through[p])
        e = n - g.a[p]
        res[e] = res.get(e, 0) + dp - 1
        D -= dp - 1
    res[n] = res.get(n, 0) + D
    return {e: c for e, c in res.items() if c}


class Camino:
    def __init__(self, m, big, limite=200000, rng=None):
        self.m, self.big = m, big
        self.limite = limite
        self.nodos = 0
        self.rng = rng
        self._obj = {}
        self.muertos = set()

    def obj(self, a):
        a = tuple(a)
        if a not in self._obj:
            self._obj[a] = num_objetivo(geom.Geo(self.m, self.big, list(a)))
        return self._obj[a]

    def firmas(self, T):
        d = sum(T[0])
        R = d + 3
        out = {}
        vals = [x + 0.5 for x in range(-R, R)]
        for al in vals:
            for be in vals:
                f = tuple(sector(t, al, be) for t in T)
                if f not in out:
                    out[f] = (al, be)
        return list(out)

    def firmas_monotonas(self, T):
        """Firmas monotonas: si t esta en el sector i y t' se obtiene de t subiendo
        la coordenada i y bajando las otras, entonces t' esta en el sector i."""
        k = len(T)
        cono = [[[] for _ in range(3)] for _ in range(k)]
        for u in range(k):
            for v in range(k):
                if u == v:
                    continue
                for i in range(3):
                    if T[v][i] >= T[u][i] and all(T[v][j] <= T[u][j] for j in range(3) if j != i):
                        cono[u][i].append(v)
        out = []
        f = [-1] * k

        def rec(u):
            if u == k:
                out.append(tuple(f))
                return
            for i in range(3):
                ok = True
                for v in cono[u][i]:
                    if v < u and f[v] != i:
                        ok = False
                        break
                if ok:
                    for v in range(u):
                        if u in cono[v][f[v]] and i != f[v]:
                            ok = False
                            break
                if ok:
                    f[u] = i
                    rec(u + 1)
                    f[u] = -1

        rec(0)
        return out

    def pasos(self, a, T, p):
        if getattr(self, "monotonas", False):
            return self.pasos_f(a, T, p, self.firmas_monotonas(T))
        return self.pasos_f(a, T, p, self.firmas(T))

    def pasos_f(self, a, T, p, firmas):
        a2 = list(a)
        a2[p] += 1
        ob = self.obj(a2)
        res = []
        for f in firmas:
            T2 = []
            for t, i in zip(T, f):
                q = list(t)
                q[i] += 1
                T2.append(tuple(q))
            if num_union(T2) == ob:
                res.append(tuple(T2))
        return res

    def pasos_viejo(self, a, T, p):
        a2 = list(a)
        a2[p] += 1
        ob = self.obj(a2)
        res = []
        for f in self.firmas(T):
            T2 = []
            for t, i in zip(T, f):
                q = list(t)
                q[i] += 1
                T2.append(tuple(q))
            if num_union(T2) == ob:
                res.append(tuple(T2))
        return res

    def buscar(self, a, T, meta, orden=None):
        """DFS desde (a, T) hasta los pesos meta. Devuelve la lista de T o None."""
        self.nodos += 1
        if self.nodos > self.limite:
            return None
        if tuple(a) == tuple(meta):
            return [T]
        clave = (tuple(a), frozenset(T))
        if clave in self.muertos:
            return None
        cand = [p for p in range(self.m) if a[p] < meta[p]]
        if self.rng:
            self.rng.shuffle(cand)
        elif orden:
            cand.sort(key=orden)
        for p in cand:
            for T2 in self.pasos(a, T, p):
                a2 = list(a)
                a2[p] += 1
                r = self.buscar(a2, T2, meta, orden)
                if r is not None:
                    return [T] + r
                if self.nodos > self.limite:
                    return None
        self.muertos.add(clave)
        return None


def certificado_unitario(m, big):
    from nps import Buscador, ideal_de
    g = geom.Geo(m, big, [1] * m)
    s = Buscador(g, regla="libre", solo_real=True).buscar()
    G = set(ideal_de(g, s))
    d = m - 3
    return tuple(sorted(x for x in G if sum(x) == d))


if __name__ == "__main__":
    # control: num_union contra num_objetivo en certificados conocidos
    from nps import Buscador, ideal_de
    rng = random.Random(3)
    for m in (5, 6, 7):
        cat = geom.catalogo(m)
        for _ in range(30):
            big = rng.choice(cat)
            a = [rng.randint(1, 4) for _ in range(m)]
            g = geom.Geo(m, big, a)
            s = Buscador(g, regla="libre", solo_real=True).buscar()
            G = set(ideal_de(g, s))
            T = [x for x in G if sum(x) == g.n - 3]
            assert num_union(T) == num_objetivo(g), (m, big, a)
    print("control de numeradores: bien")
    fano = [(0, 1, 2), (0, 3, 4), (0, 5, 6), (1, 3, 5), (1, 4, 6), (2, 3, 6), (2, 4, 5)]
    T0 = certificado_unitario(7, fano)
    print("Fano, certificado unitario:", T0)
    fall = 0
    for a in itertools.product((1, 2), repeat=7):
        c = Camino(7, fano, limite=20000)
        r = c.buscar([1] * 7, T0, a)
        if r is None:
            fall += 1
            print("  sin camino a", a, "nodos", c.nodos, flush=True)
    print("Fano pesos {1,2}: sin camino en", fall, "de 128")
