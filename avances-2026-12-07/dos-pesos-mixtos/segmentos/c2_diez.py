"""Contraejemplo de diez puntos al patrón C2 para Q arbitrario.

Codex, 13 de diciembre de 2026. Ningún humano revisó este texto.
Solo biblioteca estándar. Uso: python3 c2_diez.py
"""
from collections import Counter
from itertools import combinations
from math import comb


def pares(puntos):
    return set(combinations(sorted(puntos), 2))


def sombra(p):
    return {p[:i] + (a-1,) + p[i+1:] for i, a in enumerate(p) if a}


if not __debug__:
    raise SystemExit('Se requiere Python sin -O.')

# Plano de orden tres. Se quitan los puntos 0, 1 y 2.
plano = [{(i+j) % 13 for j in (0, 1, 3, 9)} for i in range(13)]
assert Counter(p for r in plano for p in pares(r)) == Counter(pares(range(13)))
borrados = {0, 1, 2}
assert all(not borrados <= r for r in plano)
Q = [r - borrados for r in plano]
assert Counter(map(len, Q)) == {2: 3, 3: 6, 4: 4}

# Añadir dos puntos. Se prolonga una terna y un par disjuntos.
rectas = [r.copy() for r in Q]
rectas[Q.index({3, 5, 11})].add(13)
rectas[Q.index({4, 10})].update((13, 14))
libres = pares(range(3, 15))
for r in rectas:
    for par in pares(r):
        libres.remove(par)
rectas.extend(map(set, libres))
T = {13, 14}
assert Counter((len(r-T), len(r&T)) for r in rectas if r-T and r&T) == {
    (3, 1): 1, (2, 2): 1, (1, 1): 13}
print('Vector de la mezcla (10, 2, 1, 1, 0, 0)')

# Filas de borde como múltiplos de w. Se comprueba solo la regla local.
filas = [[2] + [1]*8 + [0], [1]*9 + [0]]
for r in filas:
    assert r[-1] == 0 and all(0 <= r[j] <= 9-j for j in range(10))
    assert all(r[j] - r[j+1] <= 1 for j in range(9))
    assert all(r[j+1] == 1 for j in range(9) if r[j] == 2)
    S = [j for j in range(8) if r[j] == 2]
    K = [j for j in range(8) if r[j] == 1 and r[j+1] > 0]
    print('S =', S, 'K =', K)
assert sum(r.count(1) for r in filas) == 17

# Serie de Q. Tomar las dos caras salvo la unidad de S1 y trasladar el resto.
h = [comb(i+2, 2) - sum(comb(max(i+len(r)-8, 0), 2) for r in Q) for i in range(8)]
residuo = [x - (2*i+1) + int(i == 7) for i, x in enumerate(h)]
assert residuo == [0, 0, 1, 3, 6, 10, 11, 4]
print('Serie residual', residuo[2:])

# Cota exhaustiva. Todos los posibles maximales tienen grado cinco.
puntos = [(x, y, 5-x-y) for x in range(6) for y in range(6-x)]
cuenta = Counter(len(set().union(*c)) for c in combinations(map(sombra, puntos), 4))
assert sum(cuenta.values()) == 5985 and max(cuenta) == 10
print(sum(cuenta.values()), 'cuartetos. Máximo de divisores de grado cuatro', max(cuenta))

# La misma geometría admite entre dos y seis omisiones.
base = [(0, 0, 5), (0, 2, 3), (1, 1, 3), (1, 3, 1), (3, 1, 1)]
extra = [(0, 1, 4), (0, 3, 2), (1, 0, 4), (1, 2, 2)]
for u in range(2, 7):
    capa = set(base + extra[:u-2])
    serie = []
    while capa:
        serie.insert(0, len(capa))
        capa = set.union(*(sombra(p) for p in capa))
    assert serie == [1, 3, 6, 10, 11, 3+u]
    print('Omisiones', u, 'serie', serie)
