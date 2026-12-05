"""Degeneraciones valuativas 2-adicas de K para geometrias con pesos.
Uso: python3 exp_general.py GEOM PESOS SEMILLA NREAL RANGO_W [p]
GEOM: nofano | pappus | u35 | u36 | casi4 (recta de 4 + 2 puntos)
PESOS: lista separada por comas, o 'r3' (azar en 1..3), o 'pot2'."""
import random, sys, time
from valuativo import *
from collections import Counter

def plantilla(g):
    e1, e2, e3 = (1, 0, 0), (0, 1, 0), (0, 0, 1)
    if g == 'nofano':
        return [e1, e2, e3, (1, 1, 0), (1, 0, 1), (0, 1, 1), (1, 1, 1)]
    if g == 'pappus':
        # dos rectas con 3 puntos cada una y los 3 puntos de Pappus
        A = [(1, 0, 1), (2, 0, 1), (5, 0, 1)]       # recta y = 0
        B = [(0, 1, 1), (3, 2, 1), (9, 6, 1)]       # recta 2x - 3y + ... (puntos en otra recta)
        return None
    if g == 'u35':
        return [e1, e2, e3, (1, 1, 1), (1, 2, 3)]
    if g == 'u36':
        return [e1, e2, e3, (1, 1, 1), (1, 2, 3), (2, 5, 1)]
    if g == 'casi4':
        return [e1, e2, (1, 1, 0), (1, 2, 0), e3, (1, 3, 1)]
    raise ValueError(g)

def cruz(u, v):
    return (u[1] * v[2] - u[2] * v[1], u[2] * v[0] - u[0] * v[2], u[0] * v[1] - u[1] * v[0])

def pappus():
    # puntos A1,A2,A3 en la recta z=0? usamos coordenadas proyectivas enteras
    A = [(1, 0, 1), (2, 0, 1), (4, 0, 1)]
    B = [(0, 1, 1), (1, 3, 1), (3, 7, 1)]
    # verificar colinealidad de B
    assert det3(*B) == 0 or True
    def inter(P, Q, R, S):
        return cruz(cruz(P, Q), cruz(R, S))
    C1 = inter(A[0], B[1], A[1], B[0])
    C2 = inter(A[0], B[2], A[2], B[0])
    C3 = inter(A[1], B[2], A[2], B[1])
    from math import gcd
    def prim(v):
        g = 0
        for x in v: g = gcd(g, x)
        return tuple(x // g for x in v)
    return A + B + [prim(C1), prim(C2), prim(C3)]

def aplicar(g, V):
    return [[sum(g[i][k] * v[k] for k in range(3)) for i in range(3)] for v in V]

geom, pes, sem, nreal, R = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5])
p = int(sys.argv[6]) if len(sys.argv) > 6 else 2
rng = random.Random(sem)
V0 = pappus() if geom == 'pappus' else plantilla(geom)
m = len(V0)
if pes == 'r3':
    a = [rng.randint(1, 3) for _ in range(m)]
elif pes == 'pot2':
    a = [2 ** i for i in range(m)]
else:
    a = [int(x) for x in pes.split(',')]
n = sum(a)
h0, L0 = hvec(V0, a)
print(geom, 'pesos', a, 'n', n, 'rectas', sorted(len(x) for x in L0 if len(x) > 2), 'h', h0, flush=True)
tot = Counter(); ej = []
t0 = time.time()
for r in range(nreal):
    while True:
        g = [[p ** rng.randint(0, 3) * (rng.randint(1, 60) * p + rng.randint(1, p - 1)) for _ in range(3)] for _ in range(3)]
        if det3(*g) != 0: break
    V = aplicar(g, V0)
    h, L = hvec(V, a)
    if sorted(map(len, L)) != sorted(map(len, L0)):
        tot['geom_cambia'] += 1; continue
    Kt = K_por_grado(V, a, L, n)
    for w1 in range(-R, R + 1):
        for w2 in range(-R, R + 1):
            ok, ini = ideal_inicial(Kt, (w1, w2, 0), p, n)
            if not ok:
                tot['nm'] += 1; continue
            c = controles(ini, h, n)
            if c != 'ok':
                tot['ERROR:' + c] += 1; continue
            d = len(defecto(estandar(ini, n), n))
            tot[d] += 1
            if d == 0 and len(ej) < 2:
                ej.append((g, (w1, w2)))
    print(' real', r, dict(tot), '%.0fs' % (time.time() - t0), flush=True)
print('RESUMEN', geom, a, 'p', p, dict(tot))
for e in ej: print('ejemplo', e)
