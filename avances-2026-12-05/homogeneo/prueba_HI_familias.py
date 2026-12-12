# Busqueda de contraejemplos con estructura para la Conjetura HI.
# Familias: coloreo por sumas x + y de grupos abelianos, 1-factorizacion GK_2n, arcos de PG(2, q) con una recta L.
# Para cada patron corre la busqueda completa de buscar_sigma.py (con tope de nodos).
# "NO EXISTE" seria un contraejemplo. "CORTADA" significa que no termino.
# Uso: python3 prueba_HI_familias.py LISTA TOPE      (LISTA: chicas | medianas | grandes | nombre suelto)
import sys, random, time, itertools
from buscar_sigma import buscar
from particulas import orden_de_lugares, control_F

def desde_color(k, color):
    """color: dict par (i, j), i < j -> etiqueta. Devuelve bloques y controla que sean emparejamientos."""
    porc = {}
    for (i, j), c in color.items(): porc.setdefault(c, []).append((i, j))
    bloques = [sorted(b) for b in porc.values()]
    for b in bloques:
        pts = [x for e in b for x in e]
        assert len(pts) == len(set(pts)), "no es coloreo propio"
    assert sum(len(b) for b in bloques) == k * (k - 1) // 2
    return bloques

def grupo(ords):
    """Coloreo x + y del grupo Z_{o1} x ... x Z_{or}."""
    els = list(itertools.product(*[range(o) for o in ords])); k = len(els)
    col = {(i, j): tuple((a + b) % o for a, b, o in zip(els[i], els[j], ords)) for i in range(k) for j in range(i + 1, k)}
    return k, desde_color(k, col)

def gk(n):
    """1-factorizacion GK_{2n}: puntos Z_{2n-1} y el infinito (indice 2n-1). Color de {i, j}: i + j. Color de {inf, i}: 2i."""
    m = 2 * n - 1; k = 2 * n; col = {}
    for i in range(m):
        for j in range(i + 1, m): col[(i, j)] = (i + j) % m
        col[(i, m)] = (2 * i) % m
    return k, desde_color(k, col)

# ---- cuerpos finitos chicos ----
IRRED = {4: (2, [1, 1, 1]), 8: (2, [1, 1, 0, 1]), 9: (3, [1, 0, 1]), 16: (2, [1, 1, 0, 0, 1]), 25: (5, [2, 0, 1]), 27: (3, [1, 2, 0, 1])}
class GF:
    def __init__(self, q):
        self.q = q
        if q in IRRED: p, pol = IRRED[q]; m = len(pol) - 1
        else: p, pol, m = q, None, 1
        self.p, self.m = p, m
        self.els = [tuple(reversed(t)) for t in itertools.product(range(p), repeat=m)]  # coeficientes, grado 0 primero
        self.idx = {e: i for i, e in enumerate(self.els)}
        self.add = [[self.idx[tuple((a + b) % p for a, b in zip(x, y))] for y in self.els] for x in self.els]
        def mul(x, y):
            r = [0] * (2 * m)
            for i, a in enumerate(x):
                for j, b in enumerate(y): r[i + j] = (r[i + j] + a * b) % p
            for d in range(2 * m - 1, m - 1, -1):  # reducir con pol monico: x^m = -(pol[0..m-1])
                c = r[d]
                if c:
                    r[d] = 0
                    for t in range(m): r[d - m + t] = (r[d - m + t] - c * pol[t]) % p
            return tuple(r[:m])
        self.mul = [[self.idx[mul(x, y)] for y in self.els] for x in self.els]
        self.neg = [self.idx[tuple((-a) % p for a in x)] for x in self.els]
        self.inv = [None] + [next(j for j in range(q) if self.mul[i][j] == 1) for i in range(1, q)]
        assert self.idx[tuple([1] + [0] * (m - 1))] == 1 and self.idx[tuple([0] * m)] == 0

def plano(q):
    F = GF(q); pts = []
    for a in range(q):
        for b in range(q): pts.append((a, b, 1))
    for a in range(q): pts.append((a, 1, 0))
    pts.append((1, 0, 0))
    def norm(v):
        for t in (2, 1, 0):
            if v[t]:
                iv = F.inv[v[t]]; return tuple(F.mul[iv][c] for c in v)
        raise ValueError
    def cruz(u, v):
        A, M, N = F.add, F.mul, F.neg
        return norm((A[M[u[1]][v[2]]][N[M[u[2]][v[1]]]], A[M[u[2]][v[0]]][N[M[u[0]][v[2]]]], A[M[u[0]][v[1]]][N[M[u[1]][v[0]]]]))
    def en(p, l):
        A, M = F.add, F.mul
        return A[A[M[p[0]][l[0]]][M[p[1]][l[1]]]][M[p[2]][l[2]]] == 0
    return F, pts, norm, cruz, en

def arco(q, tipo, recta):
    """R = conica (o hiperovalo si tipo = 'hiper' y q par) menos los puntos de L. Color de un par: punto de su recta en L."""
    F, pts, norm, cruz, en = plano(q)
    con = [p for p in pts if F.add[F.mul[p[1]][p[1]]][F.neg[F.mul[p[0]][p[2]]]] == 0]  # y^2 = x z
    if tipo == "hiper":
        assert F.p == 2; con.append(norm((0, 1, 0)))  # nucleo de y^2 = xz en caracteristica 2
    con = sorted(set(con))
    # recta: buscar una exterior, tangente o secante
    rectas = sorted(set(cruz(a, b) for a in pts for b in pts if a < b))
    def cortes(l): return sum(en(p, l) for p in con)
    quiero = {"exterior": 0, "tangente": 1, "secante": 2}[recta]
    L = next(l for l in rectas if cortes(l) == quiero)
    R = [p for p in con if not en(p, L)]; k = len(R); col = {}
    for i in range(k):
        for j in range(i + 1, k): col[(i, j)] = cruz(cruz(R[i], R[j]), L)
    return k, desde_color(k, col)

FAMILIAS = {
    "chicas": [("Z9", lambda: grupo([9])), ("Z3xZ3", lambda: grupo([3, 3])), ("Z10", lambda: grupo([10])), ("Z2xZ5", lambda: grupo([2, 5])),
               ("GK10", lambda: gk(5)), ("Z11", lambda: grupo([11])), ("Z12", lambda: grupo([12])), ("Z2xZ6", lambda: grupo([2, 6])),
               ("GK12", lambda: gk(6)), ("hiperovalo PG(2,8) recta exterior", lambda: arco(8, "hiper", "exterior")),
               ("conica PG(2,9) recta exterior", lambda: arco(9, "conica", "exterior")), ("conica PG(2,11) exterior", lambda: arco(11, "conica", "exterior")),
               ("conica PG(2,11) tangente", lambda: arco(11, "conica", "tangente")), ("conica PG(2,13) secante", lambda: arco(13, "conica", "secante"))],
    "medianas": [("Z13", lambda: grupo([13])), ("GK14", lambda: gk(7)), ("Z14", lambda: grupo([14])), ("conica PG(2,13) exterior", lambda: arco(13, "conica", "exterior")),
                 ("Z15", lambda: grupo([15])), ("Z2xZ2xZ4", lambda: grupo([2, 2, 4])), ("Z4xZ4", lambda: grupo([4, 4])), ("Z2^4", lambda: grupo([2, 2, 2, 2])),
                 ("GK16", lambda: gk(8)), ("Z16", lambda: grupo([16])), ("Z2xZ8", lambda: grupo([2, 8]))],
    "grandes": [("hiperovalo PG(2,16) exterior", lambda: arco(16, "hiper", "exterior")), ("conica PG(2,16) exterior", lambda: arco(16, "conica", "exterior")),
                ("Z17", lambda: grupo([17])), ("GK18", lambda: gk(9)), ("Z3^2xZ2", lambda: grupo([3, 3, 2]))],
}

if __name__ == "__main__":
    lista, tope = sys.argv[1], int(sys.argv[2]); semilla = int(sys.argv[3]) if len(sys.argv) > 3 else 1
    fams = FAMILIAS.get(lista) or [f for v in FAMILIAS.values() for f in v if f[0] == lista]
    for nombre, f in fams:
        t0 = time.time(); k, bloques = f(); rng = random.Random(semilla)
        sigma, nodos = buscar(k, bloques, rng, tope)
        if sigma is not None:
            om = orden_de_lugares(k, bloques, sigma); assert om is not None and control_F(k, bloques, sigma, om)
            r = "HALLADO sigma = %s" % (sigma,)
        elif nodos > tope: r = "CORTADA por tope"
        else: r = "NO EXISTE ORDEN (busqueda completa): CONTRAEJEMPLO"
        print("%s: k = %d, %d lugares, tamanos %s; %s; nodos %d (%.0f s)" % (nombre, k, len(bloques), sorted((len(b) for b in bloques), reverse=True)[:6], r, nodos, time.time() - t0), flush=True)
