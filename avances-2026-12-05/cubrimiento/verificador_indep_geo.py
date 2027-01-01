"""verificador_indep_geo: geometría, lugares y fórmulas de región.

Autor: Claude Opus 5.5 (IA). Ningún humano revisó este código.
Escrito desde las definiciones del pedido. No usa el código del autor.

Fórmulas: árbol propio.
  ('le', lin)      significa lin >= 0, con lin = dict punto -> coeficiente.
  ('and', [...]), ('or', [...]), True, False.
"""
from itertools import combinations

TIPOS = {
    "gp5": [],
    "c3a": [(0, 1, 2)],
    "c3b": [(0, 1, 2), (0, 3, 4)],
    "c4": [(0, 1, 2, 3)],
    "c5": [(0, 1, 2, 3, 4)],
    "gp4": [],
    "k1": [(0, 1, 2)],
    "c4r4": [(0, 1, 2, 3)],
    "gp3": [],
    "c3": [(0, 1, 2)],
    "gp2": [],
    "r1": [],
}
# k = |R| por tipo.
K = {"gp5": 5, "c3a": 5, "c3b": 5, "c4": 5, "c5": 5, "gp4": 4, "k1": 4,
     "c4r4": 4, "gp3": 3, "c3": 3, "gp2": 2, "r1": 1}


def rn(i):
    return "r%d" % i


def rectas_R(tipo):
    """Rectas de R: largas del tipo más pares no contenidos en ellas."""
    largas = [tuple(x) for x in TIPOS[tipo]]
    out = list(largas)
    for p in combinations(range(K[tipo]), 2):
        if not any(set(p) <= set(l) for l in largas):
            out.append(p)
    return out


class Geo:
    """Matroide simple de rango 3 por sus rectas (todas, también las de 2)."""

    def __init__(self, points, lines, Lpts, Rpts):
        self.points = list(points)
        self.lines = [frozenset(l) for l in lines]
        self.L = list(Lpts)
        self.R = list(Rpts)
        for l1, l2 in combinations(self.lines, 2):
            if len(l1 & l2) > 1:
                raise ValueError("rectas se cortan en 2 puntos")
        cub = set()
        for l in self.lines:
            for p, q in combinations(sorted(l), 2):
                if (p, q) in cub:
                    raise ValueError("par cubierto dos veces")
                cub.add((p, q))
        for p, q in combinations(sorted(self.points), 2):
            if (p, q) not in cub:
                raise ValueError("par no cubierto")

    def lines_through(self, j):
        return [l for l in self.lines if j in l]

    def classes(self, Q, j):
        Q = set(Q)
        out = []
        for l in self.lines:
            if j in l:
                c = frozenset((l & Q) - {j})
                if c:
                    out.append(c)
        assert sum(len(c) for c in out) == len(Q) - 1
        return out

    def rank3(self, Q):
        Q = set(Q)
        if len(Q) < 3:
            return False
        return not any(Q <= l for l in self.lines)

    def delete(self, P):
        P = set(P)
        pts = [p for p in self.points if p not in P]
        ls = []
        for l in self.lines:
            m = l - P
            if len(m) >= 2 and m not in ls:
                ls.append(m)
        return Geo(pts, ls, [x for x in self.L if x not in P], self.R)


def geo_desde_cert(tipo, pos, nfree):
    """Arma N = L ∪ R desde los campos pos y nfree. Controla consistencia."""
    rR = rectas_R(tipo)
    setR = set(rR)
    Rpts = [rn(i) for i in range(K[tipo])]
    hosts = ["u%d" % i for i in range(len(pos))]
    free = ["f%d" % j for j in range(nfree)]
    Lpts = hosts + free
    anfitrion = {}
    for i, grupo in enumerate(pos):
        for l in grupo:
            t = tuple(sorted(l))
            if t not in setR:
                raise ValueError("recta %s no es recta de R" % (t,))
            if t in anfitrion:
                raise ValueError("recta con dos anfitriones")
            anfitrion[t] = hosts[i]
        if len(grupo) == 2 and set(grupo[0]) & set(grupo[1]):
            raise ValueError("par de rectas no disjuntas")
        if len(grupo) not in (1, 2):
            raise ValueError("grupo de tamaño raro")
    lines = []
    if len(Lpts) >= 2:
        lines.append(frozenset(Lpts))
    for t in rR:
        s = {rn(i) for i in t}
        if t in anfitrion:
            s.add(anfitrion[t])
        lines.append(frozenset(s))
    cub = set()
    for l in lines:
        for p, q in combinations(sorted(l), 2):
            cub.add((p, q))
    pts = Rpts + Lpts
    for p, q in combinations(sorted(pts), 2):
        if (p, q) not in cub:
            lines.append(frozenset((p, q)))
    return Geo(pts, lines, Lpts, Rpts)


def lugar(geo, l):
    """Lugar de la clase de la recta l en geo."""
    Ls = [p for p in l if p in geo.L]
    if Ls:
        assert len(Ls) == 1
        return Ls[0]
    return str(tuple(["v"] + sorted(p for p in l if p in geo.R)))


def etapas_pila(geo, sigma):
    """Por etapa: (centro, vivos, lista de (lugar, clase))."""
    out = []
    for s in range(1, len(sigma) + 1):
        c = sigma[s - 1]
        Q = set(geo.points) - set(sigma[:s - 1])
        cl = []
        for l in geo.lines_through(c):
            k = frozenset((l & Q) - {c})
            if k:
                cl.append((lugar(geo, l), k))
        out.append((c, Q, cl))
    return out


def ordenar_por(cl, omega):
    pos = {x: i for i, x in enumerate(omega)}
    for lg, _ in cl:
        if lg not in pos:
            raise KeyError("lugar %s ausente de omega" % lg)
    return [k for lg, k in sorted(cl, key=lambda t: pos[t[0]])]


# ---------- fórmulas ----------

def lin(*terms):
    """terms: (coef, conjunto de puntos)."""
    d = {}
    for c, S in terms:
        for p in S:
            d[p] = d.get(p, 0) + c
    return {p: v for p, v in d.items() if v != 0}


def ge0(d):
    """d >= 0 con todos los pesos > 0: simplifica casos triviales."""
    if all(v >= 0 for v in d.values()):
        return True
    if all(v <= 0 for v in d.values()):
        return False  # hay algún negativo y ninguno positivo
    return ("le", d)


def AND(xs):
    out = []
    for x in xs:
        if x is False:
            return False
        if x is True:
            continue
        out.append(x)
    if not out:
        return True
    return out[0] if len(out) == 1 else ("and", out)


def OR(xs):
    out = []
    for x in xs:
        if x is True:
            return True
        if x is False:
            continue
        out.append(x)
    if not out:
        return False
    return out[0] if len(out) == 1 else ("or", out)


def prefijos(clases, propios=True):
    """Listas de puntos de los prefijos no vacíos (propios o todos)."""
    out, acc = [], []
    tope = len(clases) - 1 if propios else len(clases)
    for k in range(tope):
        acc = acc + list(clases[k])
        out.append(list(acc))
    return out


def entre(lp, l, delta_pts, mult=1):
    """lp <= l <= lp + mult*delta."""
    a = ge0(lin((1, l), (-1, lp)))
    b = ge0(lin((1, lp), (mult, delta_pts), (-1, l)))
    return AND([a, b])


def lema4(prev, nxt, delta, mult=1, propios=True):
    """Todo corte propio l' de nxt tiene corte l de prev con l'<=l<=l'+delta."""
    C = prefijos(prev, propios)
    return AND([OR([entre(lp, l, [delta], mult) for l in C])
                for lp in prefijos(nxt, propios)])


def region_pila(filas, sigma, mult=1):
    """filas: lista de 5 listas ordenadas de clases."""
    return AND([lema4(filas[s - 1], filas[s], sigma[s], mult)
                for s in range(1, len(sigma))])


def filas_om(geo, sigma, omega):
    return [ordenar_por(cl, omega) for _, _, cl in etapas_pila(geo, sigma)]


def eval_f(f, a):
    if f is True or f is False:
        return f
    t = f[0]
    if t == "le":
        return sum(v * a[p] for p, v in f[1].items()) >= 0
    if t == "not":
        return not eval_f(f[1], a)
    if t == "and":
        return all(eval_f(x, a) for x in f[1])
    return any(eval_f(x, a) for x in f[1])


def to_z3(f, V):
    import z3
    if f is True:
        return z3.BoolVal(True)
    if f is False:
        return z3.BoolVal(False)
    t = f[0]
    if t == "le":
        return z3.Sum([v * V[p] for p, v in f[1].items()]) >= 0
    if t == "not":
        return z3.Not(to_z3(f[1], V))
    xs =[to_z3(x, V) for x in f[1]]
    return z3.And(xs) if t == "and" else z3.Or(xs)


# ---------- construcciones ----------

class Invalida(Exception):
    pass


def nombres_a_set(c):
    return frozenset(c)


def construir(geo, cons, mult=1, sin=None):
    """Devuelve (fórmula, datos para la biblioteca).

    datos: ('pila', etapas) o ('3ejes', etapas3) con clases frozenset.
    sin: conjunto de condiciones a omitir (control negativo).
    """
    sin = sin or set()
    fam = cons["familia"]
    sigma = cons["sigma"]
    if sorted(sigma) != sorted(geo.R):
        raise Invalida("sigma no es permutación de R")
    if fam == "OM":
        filas = filas_om(geo, sigma, cons["omega"])
        st = [(sigma[s], filas[s]) for s in range(len(sigma))]
        return region_pila(filas, sigma, mult), ("pila", st)
    if fam == "P1":
        et = etapas_pila(geo, sigma)
        filas = []
        for (c, Q, cl), fila in zip(et, cons["filas"]):
            dada = [nombres_a_set(x) for x in fila]
            if sorted(map(sorted, dada)) != sorted(map(sorted, [k for _, k in cl])):
                raise Invalida("filas P1 no coinciden con las clases")
            filas.append(dada)
        st = [(sigma[s], filas[s]) for s in range(len(sigma))]
        return region_pila(filas, sigma, mult), ("pila", st)
    if fam == "D":
        P, Z, X = cons["P"], cons["Z"], cons["X"]
        if sorted(Z + X) != sorted(P) or len(set(P)) != len(P):
            raise Invalida("Z ∪ X != P")
        if not set(P) <= set(geo.L):
            raise Invalida("P fuera de L")
        G2 = geo.delete(P)
        if len(G2.L) < 2:
            raise Invalida("N'' con menos de 2 puntos de L")
        filas = filas_om(G2, sigma, cons["om2"])
        conds = []
        if "base" not in sin:
            conds.append(region_pila(filas, sigma, mult))
        Rset = set(geo.R)

        def rayos_ok(u, rayos):
            dados = [frozenset(r) for r in rayos]
            reales = [frozenset(l & Rset) for l in geo.lines_through(u)
                      if l & Rset]
            if sorted(map(sorted, dados)) != sorted(map(sorted, reales)):
                raise Invalida("rayos de %s no coinciden" % u)
            return dados
        RZ = [rayos_ok(u, r) for u, r in zip(Z, cons["rayos_Z"])]
        RX = [rayos_ok(u, r) for u, r in zip(X, cons["rayos_X"])]
        if len(RZ) != len(Z) or len(RX) != len(X):
            raise Invalida("cantidad de rayos")
        # C1: Lema 4 entre puntos seguidos, sumas prefijas no vacías
        if "C1" not in sin:
            for U, RR in ((Z, RZ), (X, RX)):
                for i in range(len(U) - 1):
                    conds.append(lema4(RR[i], RR[i + 1], U[i + 1], mult,
                                       propios=False))

        def c23(rayos, primera):
            cs = []
            for s in range(1, len(sigma) + 1):
                Cs = sigma[:s]
                fs = filas[s - 1][0] if primera else filas[s - 1][-1]
                Ms = prefijos(rayos, propios=False)
                cs.append(OR([AND([ge0(lin((1, M), (-1, Cs))),
                                   ge0(lin((1, Cs), (mult, fs), (-1, M)))])
                              for M in Ms]))
            return AND(cs)
        if X and "C2" not in sin:
            conds.append(c23(RX[-1], True))
        if Z and "C3" not in sin:
            conds.append(c23(RZ[-1], False))
        # certificado de 3 ejes
        st3 = []
        Q = set(geo.points)
        for u, rr in zip(Z, RZ):
            Lviv = frozenset((set(geo.L) & Q) - {u})
            st3.append((u, 2, (0, 1), list(rr) + [Lviv]))
            Q.discard(u)
        for u, rr in zip(X, RX):
            Lviv = frozenset((set(geo.L) & Q) - {u})
            st3.append((u, 0, (2, 1), list(rr) + [Lviv]))
            Q.discard(u)
        for s in range(len(sigma)):
            st3.append((sigma[s], 1, (2, 0), filas[s]))
        return AND(conds), ("3ejes", st3)
    raise Invalida("familia desconocida %s" % fam)


def camara(orden):
    """Lista de (mayor, menor) por pares seguidos."""
    o = [rn(int(c)) for c in orden]
    return [(o[i], o[i + 1]) for i in range(len(o) - 1)]
