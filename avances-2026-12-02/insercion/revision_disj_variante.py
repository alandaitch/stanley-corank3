"""Relectura: variante R2 tipo 2 con temprano antes de tardio. Revision hecha por una IA."""
import random
import revision_disj_cons as RC

orig = RC.Constructor.r2


def r2_var(self, i):
    pos = self.g.pos
    al, be, ga, de, pareja, tipo = self.nombres(i)
    if tipo != 2:
        return orig(self, i)
    self.ins(al); self.ins(be); self.ins(ga)
    ia = self.sigma.index(al)
    j0 = self.indice_rango(de)
    rj = self.sigma[j0 - 1]
    g = lambda x: pos(de, x)
    temprano = [g(x) for x in self.sigma[:ia]]
    tardio = [g(x) for x in self.sigma[ia + 2:j0]]
    om = self.omega[:]
    k = om.index(pos(al, ga))
    om[k + 1:k + 1] = temprano + tardio + [g(al)]
    for t in self.sigma[j0:]:
        om.insert(om.index(pos(rj, t)), g(t))
    self.sigma.insert(j0, de)
    self.omega = om
    self.log.append(("R2v", tipo))


RC.Constructor.r2 = r2_var
rnd = random.Random(41)
tot = mal = usos = 0
for k in range(3000):
    inst = RC.instancia(rnd, rnd.choice([1, 2, 3]), rnd.randint(0, 3), RC.FAMILIAS[k % 6])
    c, fF, fNA, okc, info = RC.evaluar(*inst)
    tot += 1
    usos += sum(1 for e in c.log if e[0] == "R2v")
    mal += bool(fF or fNA or not okc)
print(f"Variante temprano antes de tardio (tipo 2): instancias = {tot}, usos R2v = {usos}, fallas = {mal}")
