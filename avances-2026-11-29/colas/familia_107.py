# Familia de la sección 8.3: X = recta M de J+2 puntos más z puntos, z+5 rectas de cuatro y J-5 de tres.
# L0 sin dobles, t = J+2 puntos virtuales, todas las rectas de dos puntos de X como secantes.
# Para cada (J, z) arma X, reparte las secantes y mide el criterio del Teorema 10.7 con el D' del autor.
import sys, os
from math import comb
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, "..", "..", "avances-2026-11-28", "pesos-uno-y-dos"))
sys.path.insert(0, os.path.join(AQUI, "..", "..", "avances-2026-11-28", "dprima-grueso"))
from g0b import pisos_con_cola          # código del autor
from dprima import dprime_chains        # código del autor
from contra_107 import construir, emparejar

print("J  z  x  masa  N_par  x-1  E  Z  suma_de_colas  déficit  pérdida  2J-3")
for J, z in ((17, 12), (18, 12), (19, 12), (20, 12), (18, 13), (25, 13), (30, 14), (39, 14)):
    n4, n3 = z + 5, J - 5
    assert 3*n4 + n3 <= comb(z, 2)
    m, largas, dos = construir(J, z, n4, n3)
    x, t = m, J + 2
    u0 = 2*t
    clases = emparejar(dos, u0)
    assert clases is not None
    E = len(dos)
    Npar = len(largas)
    Z = E + t*x
    sec = [len(y) for y in largas]
    ch, why = dprime_chains(x + t, t, sec)
    fl = pisos_con_cola(x + t, t, ch, orden=True)
    rs = [r for c, r in fl]
    Us = [c.count(1) for c, r in fl]
    vs = [min(a, c) for a, c in zip(rs, [10**9] + rs[:-1])]
    assert sum(Us) == Npar + E + t*x
    print(J, z, x, 2*x + u0, Npar, x - 1, E, Z, sum(vs), Z - sum(vs), sum(Us) - sum(vs), 2*J - 3)
