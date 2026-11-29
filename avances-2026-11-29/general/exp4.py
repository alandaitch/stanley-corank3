"""Experimento 4: tipos de caras de U_{3,4}. Mide en que pesos vale cada tipo.

Un tipo es una lista de caras. Cada cara es una particion ordenada (X|Y|Z) de los puntos.
Para pesos a, la cara da el monomio (a(X)-1, a(Y)-1, a(Z)-1).
El tipo vale en a si la clausura de sus monomios tiene la funcion de Hilbert h(a).
"""
import itertools
import geom_local  # noqa: F401
import geom
from pelar import todos_T, pelable, clausura

m = 4
base = [1, 2, 4, 8]
g0 = geom.Geo(m, [], base)
h0 = geom.hvec_recursivo(g0)
sols = todos_T(h0)

def deco(e):
    s = e + 1
    return frozenset(i for i in range(4) if s >> i & 1)

tipos = set()
for T in sols:
    caras = []
    ok = True
    for t in T:
        parts = [deco(e) for e in t]
        if sum(len(p) for p in parts) != 4 or len(set().union(*parts)) != 4:
            ok = False
        caras.append(tuple(parts))
    if ok:
        tipos.add(frozenset(caras))
print("tipos con particiones:", len(tipos), "de", len(sols))

def vale(tipo, a):
    g = geom.Geo(m, [], a)
    h = geom.hvec_recursivo(g)
    T = [tuple(sum(a[i] for i in p) - 1 for p in cara) for cara in tipo]
    G = clausura(T)
    d = g.n - 3
    hh = [0] * (d + 1)
    for mm in G:
        hh[sum(mm)] += 1
    return hh == h

pruebas = [p for p in itertools.permutations([1, 2, 4, 8])] + \
          [p for p in itertools.permutations([3, 5, 6, 7])] + \
          [p for p in itertools.permutations([1, 3, 9, 27])][:24] + [(1, 1, 1, 1), (2, 2, 2, 2), (1, 1, 2, 2), (5, 5, 5, 6)]
univ = 0
hist = {}
tot_univ = set()
for tipo in tipos:
    k = sum(1 for a in pruebas if vale(tipo, list(a)))
    hist[k] = hist.get(k, 0) + 1
    if k == len(pruebas):
        tot_univ.add(tipo)
print("pruebas:", len(pruebas), "histograma de pesos validos por tipo:", sorted(hist.items()))
print("tipos universales en las pruebas:", len(tot_univ))
# cuantos universales son pelables
nombres = "ABCD"
def fmt(tipo):
    return " | ".join("(" + ",".join("".join(nombres[i] for i in sorted(p)) for p in c) + ")" for c in sorted(tipo, key=lambda c: [sorted(p) for p in c]))
np_univ = []
for tipo in tot_univ:
    T = [tuple(sum(base[i] for i in p) - 1 for p in cara) for cara in tipo]
    if pelable(g0, clausura(T)) is None:
        np_univ.append(tipo)
print("universales no pelables:", len(np_univ))
for t in np_univ[:10]:
    print("  ", fmt(t))
