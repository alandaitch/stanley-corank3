# Control del Teorema B: en arreglos degenerados al azar (grilla chica), el numerador de Hilbert de R/I_A
# coincide con la suma de celdas 1 - sum_v y^(n-a(P(v))) + sum_e y^(n-a(P(e))) - beta y^n, y Gamma_A es puro.
import os, sys, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rl import *

def numer_from_hilb(hil, n):
    num = list(hil) + [0] * (n + 4 - len(hil))
    for _ in range(3):
        num = [num[0]] + [num[i] - num[i - 1] for i in range(1, len(num))]
    while num and num[-1] == 0: num.pop()
    return num

def numer_from_cells(apex, w):
    n = sum(w); m = len(apex)
    c = cell_coeffs(apex)
    num = [0] * (n + 1); num[0] = 1
    tot = 1
    for S, k in c.items():
        num[n - sum(w[p] for p in S)] -= k; tot -= k
    num[n] -= tot  # regiones: el numerador se anula en y = 1
    while num and num[-1] == 0: num.pop()
    return num

rng = random.Random(int(sys.argv[1]))
G = int(sys.argv[2])
cnt = {'iguales': 0, 'distintos': 0, 'no puro': 0, 'descartado': 0}
for t in range(int(sys.argv[3])):
    m = rng.randint(3, 7)
    apex = list(set((rng.randint(0, G), rng.randint(0, G)) for _ in range(m)))
    m = len(apex)
    w = [rng.randint(1, 3) for _ in range(m)]
    r = gamma(apex, w)
    if r is None or not r[0]:
        cnt['descartado'] += 1; continue
    if not r[1]: cnt['no puro'] += 1; print('NO PURO', apex, w)
    a, b = numer_from_hilb(r[0], sum(w)), numer_from_cells(apex, w)
    if a == b: cnt['iguales'] += 1
    else: cnt['distintos'] += 1; print('DISTINTO', apex, w, a, b)
print(cnt)
