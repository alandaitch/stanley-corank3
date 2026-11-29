# Busqueda local (NO exhaustiva): 8 esquinas de grado 124 cuya union de cajas
# tenga la funcion de Hilbert h(Fano, 2^p). Objetivo: sum_j |h_U(j) - h(j)|.
# Uso: python3 cajas.py semilla iteraciones
import sys, random, itertools
import numpy as np
L = [(0,1,3),(1,2,4),(2,3,5),(3,4,6),(4,5,0),(5,6,1),(6,0,2)]
a = [2**p for p in range(7)]; n = 127
K = np.zeros(n+1, dtype=np.int64); K[0] = 1
for l in L: K[n-sum(a[i] for i in l)] -= 1
for p in range(7): K[n-a[p]] += 2
K[n] -= 8
H = K.copy()
for _ in range(3): H = np.cumsum(H)
B = np.array([(j+2)*(j+1)//2 for j in range(n+1)], dtype=np.int64)
def caja(s):  # s = lados (c+1)
    v = np.zeros(n+1, dtype=np.int64)
    for eps in itertools.product((0,1), repeat=3):
        d = sum(e*x for e, x in zip(eps, s))
        if d <= n:
            v[d:] += (-1)**sum(eps) * B[:n+1-d]
    return v
SUB = [T for k in range(1,9) for T in itertools.combinations(range(8), k)]
def hU(C):
    v = np.zeros(n+1, dtype=np.int64)
    for T in SUB:
        s = [min(C[t][i] for t in T) + 1 for i in range(3)]
        v += (-1)**(len(T)+1) * caja(s)
    return v
def costo(C): return int(np.abs(hU(C) - H).sum())
def azar(r):
    x = r.randint(0,124); y = r.randint(0,124-x); return (x, y, 124-x-y)
sem, it = int(sys.argv[1]), int(sys.argv[2])
r = random.Random(sem)
C = [azar(r) for _ in range(8)]; c = costo(C); mejor = (c, list(C))
T0 = 2000.0
for k in range(it):
    D = list(C); i = r.randrange(8)
    if r.random() < 0.3: D[i] = azar(r)
    else:
        x, y, z = D[i]; st = r.choice([1,1,2,3,5,8,13])
        mv = r.choice([(st,-st,0),(-st,st,0),(st,0,-st),(-st,0,st),(0,st,-st),(0,-st,st)])
        q = (x+mv[0], y+mv[1], z+mv[2])
        if min(q) < 0: continue
        D[i] = q
    d = costo(D); T = T0*(1-k/it)+1
    if d <= c or r.random() < np.exp((c-d)/T):
        C, c = D, d
        if c < mejor[0]: mejor = (c, list(C))
    if mejor[0] == 0: break
print("semilla", sem, "mejor costo", mejor[0], sorted(mejor[1]))
