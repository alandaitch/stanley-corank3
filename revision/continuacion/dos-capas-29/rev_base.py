# Herramientas propias del revisor. No importa código del autor.
import itertools, pickle, os, random
from collections import Counter

BASE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(BASE, '..', '..', '..'))

# ---------- geometría ----------
class Geo:
    """Espacio lineal ponderado: pesos[p], rectas = lista de frozensets (todas, incluidas las de 2 puntos)."""
    def __init__(self, pesos, rectas_grandes):
        self.pesos = list(pesos)
        P = len(pesos)
        cub = set()
        rectas = []
        for L in rectas_grandes:
            L = frozenset(L)
            rectas.append(L)
            for a, b in itertools.combinations(sorted(L), 2):
                assert (a, b) not in cub, 'par repetido'
                cub.add((a, b))
        for a, b in itertools.combinations(range(P), 2):
            if (a, b) not in cub:
                rectas.append(frozenset((a, b)))
        self.rectas = rectas
        self.n = sum(pesos)
        assert not any(len(L) == P for L in rectas), 'colineal'
    def masa(self, L):
        return sum(self.pesos[p] for p in L)

def hvec_formula(g):
    """h de M (M* = g) por T_N(1,x) = [x^n - 1 - sum_p (x^a-1) - sum_L (x^w - 1 - sum_{p in L}(x^a-1))]/(x-1)^3."""
    n = g.n
    c = [0] * (n + 1)
    c[n] += 1; c[0] -= 1
    for a in g.pesos:
        c[a] -= 1; c[0] += 1
    for L in g.rectas:
        w = g.masa(L)
        c[w] -= 1; c[0] += 1
        for p in L:
            a = g.pesos[p]
            c[a] += 1; c[0] -= 1
    # dividir por (x-1) tres veces (división sintética, coef. de grado alto a bajo)
    for _ in range(3):
        hi = c[::-1]
        q = []
        acc = 0
        for coef in hi:
            acc = acc + coef
            q.append(acc)
        assert q[-1] == 0, 'no divisible'
        q = q[:-1]
        c = q[::-1]
    # c[i] = coef de x^i, grado n-3. h_i = coef de x^{n-3-i}
    return [c[n - 3 - i] for i in range(n - 2)]

def hvec_fuerza_bruta(g):
    """T_N(1,x) sumando sobre subconjuntos generadores. Sólo n chico."""
    elems = []
    for p, a in enumerate(g.pesos):
        elems += [p] * a
    n = len(elems)
    # rango de un conjunto de puntos
    def rango(S):
        S = set(S)
        if len(S) <= 1: return len(S)
        for L in g.rectas:
            if S <= L: return 2
        return 3
    poly = Counter()  # potencias de (x-1)
    for mask in range(1 << n):
        pts = set(elems[i] for i in range(n) if mask >> i & 1)
        if rango(pts) == 3:
            poly[bin(mask).count('1') - 3] += 1
    # expandir sum c_k (x-1)^k
    from math import comb
    coef = [0] * (n - 2)
    for k, ck in poly.items():
        for i in range(k + 1):
            coef[i] += ck * comb(k, i) * (-1) ** (k - i)
    return [coef[n - 3 - i] for i in range(n - 2)]

# ---------- PVE ----------
def cortes(comp):
    s = 0; out = []
    for w in comp[:-1]:
        s += w; out.append(s)
    return out

def check_pve(n, pisos, K=None):
    """pisos: lista de (tau, composicion). Devuelve lista de errores estructurales."""
    err = []
    c = 0
    prev = None
    for s, (t, comp) in enumerate(pisos):
        c += t
        if sum(comp) != n - c: err.append('total piso %d' % (s + 1))
        if len(comp) < 2: err.append('una parte piso %d' % (s + 1))
        if min(comp) < 1: err.append('parte nula piso %d' % (s + 1))
        if prev is not None:
            cs = set(cortes(prev))
            for l in cortes(comp):
                if not any(l <= m <= l + t for m in cs):
                    err.append('ventana piso %d corte %d' % (s + 1, l)); break
        prev = comp
    if K is not None and n - c != K: err.append('W_k != K')
    return err

def ideal_pve(n, pisos):
    G = set()
    c0 = 0
    for t, comp in pisos:
        W = sum(comp)
        for l in cortes(comp):
            for a in range(W - l):
                for b in range(l):
                    for z in range(c0, c0 + t):
                        G.add((a, b, z))
        c0 += t
    return G

def check_ideal(G, d):
    """cierre, pureza de grado d, función de Hilbert."""
    for (a, b, z) in G:
        for q in ((a - 1, b, z), (a, b - 1, z), (a, b, z - 1)):
            if min(q) >= 0 and q not in G: return None, 'no cerrado'
    for (a, b, z) in G:
        if a + b + z < d:
            if (a + 1, b, z) not in G and (a, b + 1, z) not in G and (a, b, z + 1) not in G:
                return None, 'no puro'
        if a + b + z > d: return None, 'grado alto'
    hf = [0] * (d + 1)
    for (a, b, z) in G: hf[a + b + z] += 1
    return hf, 'ok'

def verificar(g, pisos, K):
    e = check_pve(g.n, pisos, K)
    if e: return False, e
    G = ideal_pve(g.n, pisos)
    hf, msg = check_ideal(G, g.n - 3)
    if hf is None: return False, msg
    h = hvec_formula(g)
    if hf != h: return False, 'hilbert %s vs h %s' % (hf, h)
    return True, 'ok'

def catalogo(m):
    d = pickle.load(open(os.path.join(ROOT, 'catalog3_%d.pkl' % m), 'rb'))
    return d

if __name__ == '__main__':
    # validar fórmula contra fuerza bruta
    random.seed(1)
    cat = catalogo(8)
    cnt = 0
    for P in range(4, 7):
        for lines in cat[P]:
            if any(len(L) == P for L in lines): continue
            for _ in range(3):
                pesos = [random.choice([1, 2]) for _ in range(P)]
                if sum(pesos) > 12: continue
                g = Geo(pesos, lines)
                a = hvec_formula(g); b = hvec_fuerza_bruta(g)
                assert a == b, (pesos, lines, a, b)
                cnt += 1
    print('formula = fuerza bruta en', cnt, 'casos')
