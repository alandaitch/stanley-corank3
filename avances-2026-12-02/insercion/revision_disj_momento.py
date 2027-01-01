"""Prueba literal de "privados en cualquier momento": un privado entra en medio de una receta.

Variante 1: en R1, entre INS(r) e INS(ql). Variante 2: en R2, entre INS(gamma) y delta.
Revision hecha por una IA.
"""
import random
import revision_disj_cons as RC

orig_r1, orig_r2 = RC.Constructor.r1, RC.Constructor.r2


def r1_medio(self, i):
    al, be, ga, de, pareja, tipo = self.nombres(i)
    r = pareja[al]
    pe, ql = self.ordenar([x for x in (al, be, ga, de) if x not in (al, r)])
    self.ins(pe); self.ins(r)
    if self.pend:
        self.ins(self.pend.pop())
    self.ins(ql); self.ins(al, skip=r)
    self.log.append(("R1", tipo))


def r2_medio(self, i):
    # inserta alfa, beta, gamma; luego un privado; luego delta segun R2
    al, be, ga, de, pareja, tipo = self.nombres(i)
    ins_orig = self.ins
    cuenta = [0]

    def ins_wrap(e, skip=None):
        ins_orig(e, skip)
        cuenta[0] += 1
        if cuenta[0] == 3 and self.pend:
            ins_orig(self.pend.pop())
    self.ins = ins_wrap
    try:
        orig_r2(self, i)
    finally:
        del self.ins


def correr(nom, attr, fn, N=1500, semilla=21):
    setattr(RC.Constructor, attr, fn)
    rnd = random.Random(semilla)
    mal = tot = 0
    ej = None
    for k in range(N):
        m = rnd.choice([1, 2, 3])
        geo, a, des, base_i, items = RC.instancia(rnd, m, rnd.randint(1, 3), RC.FAMILIAS[k % 6])
        quads = [it for it in items if it[0] == "Q"]
        privs = [it[1] for it in items if it[0] == "P"]
        c = RC.Constructor(geo, a, des)
        libre = c.base(base_i)
        c.pend = privs[:]
        try:
            for _, i in quads:
                c.cuadrupla(i)
            for x in c.pend:
                c.ins(x)
            fF, fNA = RC.chequear(c.sigma, c.omega, geo.pos, a)
            bad = bool(fF or fNA)
        except (AssertionError, ValueError):
            bad = True
        tot += 1
        mal += bad
        if bad and ej is None:
            ej = (c.log, c.sigma, a)
    print(f"{nom}: fallas = {mal} de {tot}. Ejemplo: {ej}")
    setattr(RC.Constructor, attr, {"r1": orig_r1, "r2": orig_r2}[attr])


correr("Privado entre INS(r) e INS(ql) en R1", "r1", r1_medio)
correr("Privado entre INS(gamma) y delta en R2", "r2", r2_medio)
