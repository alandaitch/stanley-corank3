# Ejemplo concreto del paso falso de HX' (definicion de rho).
from revision_s7_lib import *
r = R_(3); A, B, C, D = [('L', j) for j in range(4)]
pos = {frozenset({0, 1}): A, frozenset({0, 2}): None, frozenset({1, 2}): None}
Lpts = [A, B, C, D]; lines = rectas(3, pos, Lpts)
a = {r[0]: 1, r[1]: 1, r[2]: 8, A: 2, B: 2, C: 2, D: 2}
print("rho de la nota = 2; rho(B) =", max(sum(a[x] for x in ry) for ry in rayos(lines, r, B)))
sig = [r[0], r[2], r[1]]
def ray(u, x): return [ry for ry in rayos(lines, r, u) if x in ry][0]
for nombre, oC, oD in (("ordenes arbitrarios", [r[2], r[0], r[1]], [r[0], r[1], r[2]]),
                       ("ordenes iguales a sigma", [r[0], r[2], r[1]], [r[0], r[2], r[1]])):
    rord = {C: [ray(C, x) for x in oC], D: [ray(D, x) for x in oD]}
    conds, res = armar(3, pos, Lpts, lines, a, A, B, [C, D], [], sig, rord, random.Random(0))
    print(nombre, ": PS(C) =", PS(rord[C], a), "PS(D) =", PS(rord[D], a), "C1,C2,C3 =", conds, "Gamma:", res or "correcto")
