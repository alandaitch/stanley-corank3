"""Ejemplos a mano (D, E) con traza de D_s(P), y controles negativos de la construccion.

Revision hecha por una IA.
"""
import random
import sys
from revision_disj_verif import chequear, chequear_camara
import revision_disj_cons as RC


def nombre(p):
    if p[0] == "A":
        return "A" if p[1] == 1 else "A0"
    return f"u{p[1]}{p[2]}"


def traza(geo, a, items, titulo):
    des = {x: x for x in a}
    c, libre = RC.construir(geo, a, des, 0, items)
    print(f"== {titulo}  recetas: {c.log}")
    print("sigma =", c.sigma)
    print("omega =", " ".join(nombre(p) for p in c.omega))
    rango = {p: k for k, p in enumerate(c.omega)}
    sg = c.sigma
    n = len(sg)
    for s in range(n - 1):
        cs = [0] * len(c.omega)
        for t in range(s + 1, n):
            cs[rango[geo.pos(sg[s], sg[t])]] += a[sg[t]]
        for t in range(s + 2, n):
            cs[rango[geo.pos(sg[s + 1], sg[t])]] -= a[sg[t]]
        pref, acc = [0], 0
        for v in cs:
            acc += v
            pref.append(acc)
        na = []
        for t in range(s + 2, n):
            k = rango[geo.pos(sg[s], sg[t])]
            na.append(f"{sg[t]}@{nombre(c.omega[k])}:{pref[k]}+{a[sg[t]]}")
        print(f"  {sg[s]}->{sg[s+1]} cota {a[sg[s+1]]}: D = {pref[1:]}  NA: {' '.join(na)}")
    fF, fNA = chequear(c.sigma, c.omega, geo.pos, a)
    orden = c.ordenar([x for x in c.sigma if x != libre])
    okc, _ = chequear_camara(c.sigma, c.omega, geo.pos, orden, libre)
    print(f"  fallas F = {len(fF)}, fallas NA = {len(fNA)}, camara cerrada ok = {okc}")


def ejemplos():
    a = {0: 1, 1: 20, 2: 12, 3: 4}
    # R1, tipo 2 no adyacente: alfa=4 (18), beta=6 (11), gamma=5 (8), delta=7 (6). El punto 2 (12) queda entre.
    geo = RC.Geo([((0, 1), (2, 3)), ((4, 5), (6, 7))], [])
    traza(geo, {**a, 4: 18, 6: 11, 5: 8, 7: 6}, [("Q", 1)], "R1 tipo 2 no adyacente")
    # R2 tipo 2: beta=6 (15), adyacente
    traza(geo, {**a, 4: 18, 6: 15, 5: 8, 7: 6}, [("Q", 1)], "R2 tipo 2")
    # R2 tipo 3: pares {4,7}, {5,6}
    geo3 = RC.Geo([((0, 1), (2, 3)), ((4, 7), (5, 6))], [])
    traza(geo3, {**a, 4: 18, 6: 15, 5: 8, 7: 6}, [("Q", 1)], "R2 tipo 3")


def negativos(N=600, semilla=3):
    """Variantes rotas de la regla: deben fallar. Muestra que el control detecta errores."""
    orig_ady = RC.Constructor.adyacente
    orig_r2 = RC.Constructor.r2
    orig_r1 = RC.Constructor.r1

    def siempre_r1(self, i):
        return False

    def r1_orden_malo(self, i):
        al, be, ga, de, pareja, tipo = self.nombres(i)
        r = pareja[al]
        pe, ql = self.ordenar([x for x in (al, be, ga, de) if x not in (al, r)])
        self.ins(r)
        self.ins(pe)
        self.ins(ql)
        self.ins(al, skip=r)
        self.log.append(("R1", tipo))

    def r1_con_f(self, i):
        # R1 pero sin la excepcion: A* aparte no existe, asi que A se mueve al lugar de f_r
        al, be, ga, de, pareja, tipo = self.nombres(i)
        r = pareja[al]
        pe, ql = self.ordenar([x for x in (al, be, ga, de) if x not in (al, r)])
        self.ins(pe); self.ins(r); self.ins(ql)
        A = self.g.pos(al, r)
        self.omega.remove(A)
        rj = self.sigma[self.indice_rango(al) - 1]
        self.omega.insert(self.omega.index(self.g.pos(rj, r)), A)
        self.ins(al, skip=r)
        self.log.append(("R1", tipo))

    variantes = [
        ("R1 siempre (tambien adyacente)", "adyacente", siempre_r1),
        ("R1 con orden r, pe, ql", "r1", r1_orden_malo),
        ("R1 moviendo A al lugar de f_r", "r1", r1_con_f),
    ]
    for nom, attr, fn in variantes:
        setattr(RC.Constructor, attr, fn)
        rnd = random.Random(semilla)
        mal = 0
        for k in range(N):
            m = rnd.choice([2, 3])
            inst = RC.instancia(rnd, m, rnd.randint(0, 2), RC.FAMILIAS[k % 6])
            try:
                c, fF, fNA, okc, info = RC.evaluar(*inst)
                mal += bool(fF or fNA or not okc)
            except AssertionError:
                mal += 1
        print(f"Negativo '{nom}': fallas = {mal} de {N}")
        RC.Constructor.adyacente = orig_ady
        RC.Constructor.r2 = orig_r2
        RC.Constructor.r1 = orig_r1


if __name__ == "__main__":
    ejemplos()
    negativos()
