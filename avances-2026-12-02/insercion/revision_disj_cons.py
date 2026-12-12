"""Construccion del Teorema D, implementada solo desde el texto de disjuntas_INFORME.md, sec. 3.

No lei los programas del autor. Revision hecha por una IA.

Uso:
  python3 revision_disj_cons.py azar N SEMILLA   # instancias al azar
  python3 revision_disj_cons.py exh               # m = 2, sin privados, 8! ordenes
"""
import itertools
import random
import sys
import time
from fractions import Fraction
from revision_disj_verif import chequear, chequear_camara


class Geo:
    """R en posicion general: cuadruplas disjuntas con una fusion cada una, y privados."""

    def __init__(self, cuadruplas, privados):
        self.cuad = cuadruplas  # lista de ((p, q), (r, s))
        self.priv = list(privados)
        self.fus = {}
        for i, (P1, P2) in enumerate(cuadruplas):
            self.fus[frozenset(P1)] = ("A", i)
            self.fus[frozenset(P2)] = ("A", i)

    def pos(self, x, y):
        e = frozenset((x, y))
        if e in self.fus:
            return self.fus[e]
        return ("u", min(x, y), max(x, y))


class Constructor:
    def __init__(self, geo, a, desempate):
        self.g = geo
        self.a = a
        self.key = {x: (-a[x], desempate[x]) for x in a}  # menor = mas pesado
        self.sigma = []
        self.omega = []
        self.log = []

    def pesado(self, x, y):
        return self.key[x] < self.key[y]

    def ordenar(self, xs):
        return sorted(xs, key=lambda x: self.key[x])

    # Paso 0
    def base(self, i):
        P1, P2 = self.g.cuad[i]
        cuatro = list(P1) + list(P2)
        q = self.ordenar(cuatro)[0]
        par_q = P1 if q in P1 else P2
        otro = P2 if q in P1 else P1
        p = par_q[0] if par_q[1] == q else par_q[1]
        r, s = self.ordenar(otro)
        pos = self.g.pos
        self.sigma = [p, q, r, s]
        self.omega = [pos(p, s), pos(q, s), ("A", i), pos(q, r), pos(p, r)]
        self.log.append(("base", i, p))
        return p

    def indice_rango(self, e):
        # Corolario de rango: despues de los r_i (i >= 2) mas pesados que e.
        c = sum(1 for x in self.sigma[1:] if self.pesado(x, e))
        return 1 + c  # indice 0-based donde va e; r_j = sigma[c]

    # INS, con opcion de no agregar f_skip (receta R1)
    def ins(self, e, skip=None):
        pos = self.g.pos
        j0 = self.indice_rango(e)
        rj = self.sigma[j0 - 1]
        B = [pos(x, e) for x in self.sigma[:j0] if x != skip]
        om = B + self.omega
        for t in self.sigma[j0:]:
            if t == skip:
                continue
            f = pos(e, t)
            k = om.index(pos(rj, t))
            om.insert(k, f)
        nuevos = [pos(e, x) for x in self.sigma if x != skip]
        for f in nuevos:
            assert f not in self.omega, ("posicion no nueva", e, f)
        if skip is not None:
            assert pos(e, skip) in self.omega
        self.sigma.insert(j0, e)
        self.omega = om

    def nombres(self, i):
        P1, P2 = self.g.cuad[i]
        al, be, ga, de = self.ordenar(list(P1) + list(P2))
        pareja = {}
        for P in (P1, P2):
            pareja[P[0]] = P[1]
            pareja[P[1]] = P[0]
        tipo = {be: 1, ga: 2, de: 3}[pareja[al]]
        return al, be, ga, de, pareja, tipo

    def adyacente(self, i):
        al, be, ga, de, pareja, tipo = self.nombres(i)
        if tipo == 1:
            return False
        # en la fila actual con alfa y beta agregados: algun punto entre ellos?
        entre = [x for x in self.sigma[1:] if self.pesado(al, x) and self.pesado(x, be)]
        return not entre

    def r1(self, i):
        al, be, ga, de, pareja, tipo = self.nombres(i)
        r = pareja[al]
        otro = [x for x in (al, be, ga, de) if x not in (al, r)]
        pe, ql = self.ordenar(otro)
        self.ins(pe)
        self.ins(r)
        self.ins(ql)
        self.ins(al, skip=r)
        self.log.append(("R1", tipo))

    def r2(self, i):
        pos = self.g.pos
        al, be, ga, de, pareja, tipo = self.nombres(i)
        self.ins(al)
        self.ins(be)
        self.ins(ga)
        ia = self.sigma.index(al)
        assert self.sigma[ia + 1] == be, "no adyacente tras insertar"
        j0 = self.indice_rango(de)
        rj = self.sigma[j0 - 1]
        assert self.sigma.index(ga) <= j0 - 1
        g = lambda x: pos(de, x)
        temprano = [g(x) for x in self.sigma[:ia]]
        tardio = [g(x) for x in self.sigma[ia + 2:j0]]
        om = self.omega[:]
        if tipo == 2:
            A = pos(al, ga)
            assert A == g(be)
            k = om.index(A)
            om[k + 1:k + 1] = tardio + temprano + [g(al)]
        else:
            A = pos(be, ga)
            assert A == g(al)
            k = om.index(pos(al, ga))
            om[k + 1:k + 1] = temprano + [g(be)] + tardio
        for t in self.sigma[j0:]:
            k = om.index(pos(rj, t))
            om.insert(k, g(t))
        self.sigma.insert(j0, de)
        self.omega = om
        self.log.append(("R2", tipo))

    def cuadrupla(self, i):
        if self.adyacente(i):
            self.r2(i)
        else:
            self.r1(i)


def construir(geo, a, desempate, base_i, orden_items):
    c = Constructor(geo, a, desempate)
    libre = c.base(base_i)
    for kind, v in orden_items:
        if kind == "P":
            c.ins(v)
        else:
            c.cuadrupla(v)
    # forma: primer punto libre, resto decreciente (orden refinado)
    resto = c.sigma[1:]
    assert all(c.pesado(resto[k], resto[k + 1]) for k in range(len(resto) - 1))
    todas = {geo.pos(x, y) for x, y in itertools.combinations(c.sigma, 2)}
    assert set(c.omega) == todas and len(c.omega) == len(todas)
    return c, libre


def pesos_familia(rnd, fam, pts, cuad, priv):
    n = len(pts)
    if fam == "uniforme":
        return {x: Fraction(rnd.randint(1, 10**6), 1000) for x in pts}
    if fam == "empates":
        return {x: rnd.randint(1, 3) for x in pts}
    if fam == "pot2":
        return {x: 2 ** rnd.randint(0, 12) for x in pts}
    if fam == "privpesados":
        a = {x: rnd.randint(1, 20) for x in pts}
        for x in priv:
            a[x] = rnd.randint(1000, 2000)
        return a
    if fam == "cuadpesada":
        a = {x: rnd.randint(1, 10) for x in pts}
        if cuad:
            i = rnd.randrange(len(cuad))
            for P in cuad[i]:
                for x in P:
                    a[x] = rnd.randint(10**5, 10**5 + 10)
        return a
    if fam == "escala":
        return {x: rnd.choice([0, 1, 2, 10, 100]) for x in pts}
    raise ValueError(fam)


FAMILIAS = ["uniforme", "empates", "pot2", "privpesados", "cuadpesada", "escala"]


def instancia(rnd, m, npriv, fam):
    pts = list(range(4 * m + npriv))
    rnd.shuffle(pts)
    cuad = []
    for i in range(m):
        q4 = pts[4 * i:4 * i + 4]
        cuad.append(((q4[0], q4[1]), (q4[2], q4[3])))
    priv = pts[4 * m:]
    geo = Geo(cuad, priv)
    a = pesos_familia(rnd, fam, pts, cuad, priv)
    des = {x: rnd.random() for x in pts}
    base_i = rnd.randrange(m)
    items = [("Q", i) for i in range(m) if i != base_i] + [("P", x) for x in priv]
    rnd.shuffle(items)
    return geo, a, des, base_i, items


def evaluar(geo, a, des, base_i, items):
    c, libre = construir(geo, a, des, base_i, items)
    fF, fNA = chequear(c.sigma, c.omega, geo.pos, a)
    orden = c.ordenar([x for x in c.sigma if x != libre])
    okc, info = chequear_camara(c.sigma, c.omega, geo.pos, orden, libre)
    return c, fF, fNA, okc, info


def azar(N, semilla):
    rnd = random.Random(semilla)
    t0 = time.time()
    tot = fallas_num = fallas_cam = 0
    recetas = {}
    porm = {}
    primer = None
    for k in range(N):
        m = rnd.choice([1, 2, 3])
        npriv = rnd.randint(0, 3)
        fam = FAMILIAS[k % len(FAMILIAS)]
        inst = instancia(rnd, m, npriv, fam)
        c, fF, fNA, okc, info = evaluar(*inst)
        tot += 1
        porm[(m, npriv)] = porm.get((m, npriv), 0) + 1
        for e in c.log:
            if e[0] in ("R1", "R2"):
                recetas[e] = recetas.get(e, 0) + 1
        mal = bool(fF or fNA)
        fallas_num += mal
        fallas_cam += (not okc)
        if (mal or not okc) and primer is None:
            primer = (inst, c.sigma, c.omega, fF[:3], fNA[:3], info, c.log)
    print(f"Azar semilla {semilla}: instancias = {tot}, fallas numericas = {fallas_num}, "
          f"fallas en camara = {fallas_cam}, tiempo = {time.time() - t0:.1f} s")
    print("  recetas:", dict(sorted(recetas.items())))
    print("  (m, privados):", dict(sorted(porm.items())))
    if primer:
        print("  PRIMERA FALLA:", primer)


def exhaustivo():
    t0 = time.time()
    cuad = [((0, 1), (2, 3)), ((4, 5), (6, 7))]
    geo = Geo(cuad, [])
    tot = fnum = fcam = 0
    recetas = {}
    primer = None
    des = {x: x for x in range(8)}
    for perm in itertools.permutations(range(1, 9)):
        a = {x: perm[x] for x in range(8)}
        for base_i in (0, 1):
            items = [("Q", 1 - base_i)]
            c, fF, fNA, okc, info = evaluar(geo, a, des, base_i, items)
            tot += 1
            for e in c.log:
                if e[0] in ("R1", "R2"):
                    recetas[e] = recetas.get(e, 0) + 1
            mal = bool(fF or fNA)
            fnum += mal
            fcam += (not okc)
            if (mal or not okc) and primer is None:
                primer = (perm, base_i, c.sigma, c.omega, fF[:3], fNA[:3], info)
    print(f"Exhaustivo m = 2 sin privados: ordenes = 40320, x 2 bases = {tot} filas, "
          f"fallas numericas = {fnum}, fallas en camara = {fcam}, tiempo = {time.time() - t0:.1f} s")
    print("  recetas:", dict(sorted(recetas.items())))
    if primer:
        print("  PRIMERA FALLA:", primer)


if __name__ == "__main__":
    if sys.argv[1] == "azar":
        azar(int(sys.argv[2]), int(sys.argv[3]))
    else:
        exhaustivo()
