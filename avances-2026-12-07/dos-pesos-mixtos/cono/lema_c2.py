"""Lema C2 con n <= 9: caso más duro, K1 y K2 = complementos de S1 y S2 (CONO.md, §4.3).

d = n - 3. Unidades: cara z = 0: (j, d - j, 0); cara y = 0: (j, 0, d - j); esquina (d, 0, 0).
A = monomios de grado d con y >= 1 y z >= 1. Se borran las unidades de S1 y S2 y L3 - |U| puntos de A.
H3 >= 1 pone una D abajo: |U| >= 1.
Pureza: todo monomio de grado d - 1 conserva un sucesor.
S1 y S2 no tienen columnas vecinas (una D abajo pide w a la derecha).
La esquina: d en S1 si y solo si d en S2 (si no, choca con K = complemento).
Para cada (S1, S2) calcula el máximo de puntos de A que se pueden borrar (cobertura mínima exacta).
Compara con L3 - |U| para L3 = empaque de ternas D(n), el peor caso.
Si el máximo no alcanza, ningún G_Q^0 cumple C2 en ese caso: C2 es falso con n en {6, 7, 9}.
Uso: python3 lema_c2.py
"""
import os as _os, sys as _sys  # los módulos de la mezcla están en ../segmentos
_sys.path.insert(0, _os.path.join(_os.path.dirname(_os.path.abspath(__file__)), '..', 'segmentos'))
from itertools import combinations

EMPAQUE = {4: 1, 5: 2, 6: 4, 7: 7, 8: 8, 9: 12, 10: 13}


def sin_vecinas(d):
    out = []
    for mask in range(1 << (d + 1)):
        if mask & (mask >> 1) == 0:
            out.append({j for j in range(d + 1) if mask >> j & 1})
    return out


for n in range(4, 10):
    d = n - 3
    mus = [(x, y, d - 1 - x - y) for x in range(d) for y in range(d - x)]
    A = [(x, y, d - x - y) for x in range(d + 1) for y in range(1, d + 1 - x) if d - x - y >= 1]
    idx = {p: i for i, p in enumerate(mus)}
    cubre = []
    for p in A:
        b = 0
        for i, (x, y, z) in enumerate(mus):
            if (p[0] - x, p[1] - y, p[2] - z) in ((1, 0, 0), (0, 1, 0), (0, 0, 1)):
                b |= 1 << i
        cubre.append(b)
    todos = (1 << len(mus)) - 1
    peor = None
    casos = malos = 0
    for S1 in sin_vecinas(d):
        for S2 in sin_vecinas(d):
            if (d in S1) != (d in S2):
                continue
            borradas = {(j, d - j, 0) for j in S1} | {(j, 0, d - j) for j in S2}
            U = len(borradas)
            if U > EMPAQUE[n] or U == 0:
                continue
            cub = 0
            for i, (x, y, z) in enumerate(mus):
                for s in ((x + 1, y, z), (x, y + 1, z), (x, y, z + 1)):
                    if (s[1] == 0 or s[2] == 0) and s not in borradas:
                        cub |= 1 << i
            falta = todos & ~cub
            mc = None
            for k in range(0, len(A) + 1):
                for comb in combinations(range(len(A)), k):
                    b = 0
                    for c in comb:
                        b |= cubre[c]
                    if b & falta == falta:
                        mc = k
                        break
                if mc is not None:
                    break
            casos += 1
            libre = len(A) - mc
            ok = EMPAQUE[n] - U <= libre
            if not ok:
                malos += 1
            if peor is None or libre - (EMPAQUE[n] - U) < peor[0]:
                peor = (libre - (EMPAQUE[n] - U), sorted(S1), sorted(S2), U, libre)
    print(f'n={n}: |A|={len(A)}, empaque {EMPAQUE[n]}, casos {casos}, fallan {malos}; '
          f'peor holgura {peor[0]} con S1={peor[1]}, S2={peor[2]}, |U|={peor[3]}, borrables en A={peor[4]}', flush=True)
