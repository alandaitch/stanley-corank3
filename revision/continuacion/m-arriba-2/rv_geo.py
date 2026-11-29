# Geometrías propias: planos PG(2,q) primos, subconjuntos, catálogo.
import itertools, pickle, os
from rv_nucleo import completar_rectas, h_conteo, h_formula, perfil

BASE = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..'))

def pg_puntos(q):
    pts = []
    for a in range(q):
        for b in range(q):
            pts.append((1, a, b))
    for b in range(q):
        pts.append((0, 1, b))
    pts.append((0, 0, 1))
    return pts

def pg_rectas(q):
    pts = pg_puntos(q)
    idx = {p: i for i, p in enumerate(pts)}
    rectas = []
    for L in pg_puntos(q):
        rectas.append(frozenset(i for i, p in enumerate(pts)
                                if (L[0] * p[0] + L[1] * p[1] + L[2] * p[2]) % q == 0))
    return pts, rectas

def restringir(rectas, sub):
    sub = set(sub)
    out = set()
    for L in rectas:
        M = frozenset(L & sub)
        if len(M) >= 2:
            out.add(M)
    return list(out)

class Geo:
    def __init__(self, puntos, rectas, peso):
        # puntos: lista de ids; rectas: frozensets (todas, incluidas las de 2)
        self.idx = {p: i for i, p in enumerate(puntos)}
        self.np = len(puntos)
        self.rectas = [frozenset(self.idx[p] for p in L) for L in rectas]
        self.peso = [peso[p] for p in puntos]
        self.n = sum(self.peso)
    def masa(self, L):
        return sum(self.peso[p] for p in L)
    def h(self):
        return h_conteo(self.np, self.rectas, self.peso)
    def perfil(self, L0):
        K = self.masa(L0)
        sec = [self.masa(L) for L in self.rectas if L != L0]
        return perfil(self.n, K, sec)

def catalogo(k):
    d = pickle.load(open(os.path.join(BASE, 'catalog3_%d.pkl' % k), 'rb'))
    return d
