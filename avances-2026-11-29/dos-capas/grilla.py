# Grilla 2 x 3 de dobles con dos unidades z1 (filas) y z2 (columnas). Recta terminal: dos dobles.
# 1) Arma la geometría y calcula h. 2) Verifica dos pilas escritas a mano contra h.
# 3) Enumera el caso "capa gruesa con el perfil de N0" y muestra que no anida.
import itertools
from base import *
d = {(r, c): 3*r + c for r in range(2) for c in range(3)}    # dobles 0..5
z1, z2 = 6, 7
lines = [frozenset([d[(r, 0)], d[(r, 1)], d[(r, 2)], z1]) for r in range(2)]
lines += [frozenset([d[(0, c)], d[(1, c)], z2]) for c in range(3)]
lines += [frozenset([z1, z2])]
lines += [frozenset([d[(0, c)], d[(1, c2)]]) for c in range(3) for c2 in range(3) if c != c2]
w = {p: 2 for p in range(6)}; w[z1] = w[z2] = 1
G = Geo(range(8), lines, w)          # controla que sea un espacio lineal de rango tres
L0 = frozenset([d[(0, 0)], d[(1, 1)]])
n, K, sec = perfil(lines, w, L0)
h = target_h(G)
print("n", n, "K", K, "masas secundarias", sec)
print("h", h)
pilas = {
    "dc (finos abajo)": [(1, [6, 4, 3]), (1, [6, 4, 2]), (2, [4, 2, 3, 1]), (2, [4, 2, 2]), (2, [2, 2, 2]), (2, [2, 2])],
    "inv (gruesos abajo), perfil real": [(2, [5, 3, 2, 2]), (2, [5, 3, 2]), (2, [3, 3, 2]), (2, [3, 2, 1]), (1, [2, 2, 1]), (1, [2, 2])],
}
for nombre, fl in pilas.items():
    an = all(nested_ok(fl[i][1], fl[i+1][1], fl[i+1][0]) for i in range(len(fl) - 1))
    print(nombre, "| anidada:", an, "| ideal:", check_ideal(stack_ideal(fl), h)[1])
# Perfil de N0 en la capa gruesa: las partes finas son 6,6,4,4,4 y una unidad (ver RESULTADO).
hay = False
for piso1 in ([6, 6, 1], [4, 4, 4, 1]):
    piso2 = [4, 4, 4] if piso1[0] == 6 else [6, 6]
    for a in set(itertools.permutations(piso1)):
        for b in set(itertools.permutations(piso2)):
            if nested_ok(list(a), list(b), 1):
                hay = True
print("capa fina con el perfil real y dos pisos anidados:", "existe" if hay else "no existe")
