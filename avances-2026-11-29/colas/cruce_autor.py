# Cruce de base.py (D' y pisos propios) con el código del autor (dprime_chains, pisos_con_cola).
# El autor usa la variante "recorte": quita los niveles altos con necesidad cero antes de cada ronda.
# El informe define la variante "literal". Este programa compara ambas con el código del autor.
import sys, os, random
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, "..", "..", "avances-2026-11-28", "pesos-uno-y-dos"))
sys.path.insert(0, os.path.join(AQUI, "..", "..", "avances-2026-11-28", "dprima-grueso"))
from g0b import pisos_con_cola          # código del autor
from dprima import dprime_chains        # código del autor
from base import *

n = 0
dist = {"literal": 0, "recorte": 0}
ejemplo = []
def cruzar(m, L, L0):
    global n
    K, x, sec, b, bext = datos(m, L, L0)
    cha, why = dprime_chains(m, K, sec)
    n += 1
    for var in ("literal", "recorte"):
        ch = dprima(m, K, sec, variante=var)
        if ch != cha:
            dist[var] += 1
            if var == "literal" and len(ejemplo) < 1:
                ejemplo.append((m, K, sorted(sec, reverse=True), ch, cha))
            continue
        for orden in (False, True):
            fl = pisos(m, K, ch, orden=orden)
            fa = pisos_con_cola(m, K, cha, orden=orden)
            if [(c, r) for c, r, U in fl] != [(c, r) for c, r in fa]:
                dist[var] += 1

for m, L in catalogo(4, int(sys.argv[1])):
    big = max(len(y) for y in L)
    for L0 in L:
        if len(L0) == big:
            cruzar(m, L, L0)
rng = random.Random(1)
for it in range(int(sys.argv[2])):
    q, sub, r = azar(rng, qs=(3, 5, 7, 11), nmin=6, nmax=45)
    if r is None:
        continue
    m, L = r
    big = max(len(y) for y in L)
    cruzar(m, L, rng.choice([y for y in L if len(y) == big]))
print("casos cruzados:", n)
print("diferencias de la variante literal con el autor:", dist["literal"])
print("diferencias de la variante recorte con el autor:", dist["recorte"])
for e in ejemplo:
    print("ejemplo: puntos %d, K %d, rectas %s" % e[:3])
    print("   literal:", e[3])
    print("   autor:  ", e[4])
