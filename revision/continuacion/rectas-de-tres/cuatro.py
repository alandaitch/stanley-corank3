"""Control propio del contraejemplo de R1 con rectas de 4 puntos (sección 8).

1. Para cada primer centro y cada desempate R1, busca órdenes de bloques anidados.
2. Controla la pila con orden libre del registro del autor: centros, masas, anidamiento e ideal contra h.
"""
import json
import sys
from comun import Geo, h_vector, gamma, verificar_ideal, anidada, pisos, todos_r1, buscar_ordenes

m = 10
R = [(1, 2, 8, 9), (3, 6, 7, 9), (4, 5, 7, 8)]
vectores = {
    "reducidos": [18, 15, 11, 12, 16, 17, 14, 13, 10, 19],
    "originales": [1229, 1178, 1065, 1069, 1198, 1225, 1144, 1120, 1012, 1237],
}
geo = Geo(m, R)
out = {}
for nombre, a in vectores.items():
    res = {}
    for p in range(m):
        r = []
        for o in todos_r1(geo, a, p):
            P = pisos(geo, o)
            masas = [[sum(a[x] for x in B) for B in Bs] for Bs in P]
            taus = [a[c] for c in o]
            comps = buscar_ordenes(masas, taus)
            if comps is not None:
                assert anidada(comps, taus)
            r.append("si" if comps else "no")
        res[p] = r
        print(nombre, "primer centro", p, r, flush=True)
    out[nombre] = res

# pila con orden libre (registro del autor), pesos reducidos
a = vectores["reducidos"]
pila = [[0, [19, 17, 16, 15, 14, 13, 12, 11, 10]], [1, [40, 17, 16, 14, 13, 12]], [2, [29, 17, 16, 14, 13, 12]],
        [3, [46, 16, 17, 10]], [4, [40, 19, 14]], [5, [23, 19, 14]], [6, [32, 10]], [7, [19, 10]]]
orden = [c for c, _ in pila]
comps = [tuple(cm) for _, cm in pila]
P = pisos(geo, orden)
for (c, cm), Bs in zip(pila, P):
    assert sorted(cm) == sorted(sum(a[x] for x in B) for B in Bs), (c, cm)
taus = [a[c] for c in orden]
n = sum(a)
assert anidada(comps, taus)
h = h_vector(geo, a)
G = gamma(n, taus, comps)
ok = verificar_ideal(G, n, h)
print("pila libre:", ok, "tamaño", len(G), "suma h", sum(h))
out["pila_libre"] = str(ok)
json.dump(out, open("cuatro.json", "w"), indent=1)
