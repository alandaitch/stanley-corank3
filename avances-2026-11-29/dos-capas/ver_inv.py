# Muestra sistemas de ladrillos del patrón invertido con pocas cadenas (objetivo: menos etiquetas).
import sys, json, random
from base import *
from ladrillos import resolver, armar, disponer
rng = random.Random(int(sys.argv[1]))
cats = {m: catalogo(m) for m in (7, 8, 9)}
vistos = 0
while vistos < int(sys.argv[2]):
    m = rng.choice([8, 9, 9]); lines = rng.choice(cats[m]); pts = list(range(m))
    w = {p: rng.choice([1, 2]) for p in pts}
    masa = lambda L: sum(w[p] for p in L)
    L0 = max(lines, key=masa)
    n, K, sec = perfil(lines, w, L0)
    f = sum(1 for p in pts if w[p] == 1 and p not in L0)
    g = sum(1 for p in pts if w[p] == 2 and p not in L0)
    if f < 2 or g < 2:
        continue
    vistos += 1
    taus = [2]*g + [1]*f
    k = len(taus)
    for nombre, nac in (("sin nacimientos", (1,)), ("con nacimientos", tuple(range(1, k + 1)))):
        tabla, why = resolver(n, K, sec, taus, nacimientos=nac, tl=30, objetivo=lambda b, i, l: 1.0 + 0.01*b)
        print("n", n, "K", K, "f", f, "g", g, "sec", sec, nombre, why)
        if tabla:
            cad = armar(tabla)
            print("   cadenas (nacimiento, etiquetas):", cad)
            for t, comp in disponer(n, K, taus, cad):
                print("    ", t, sorted(comp, reverse=True))
