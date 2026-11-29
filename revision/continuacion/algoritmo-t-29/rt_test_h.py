# Control de h_dual contra enumeracion directa en espacios chicos (subconjuntos de PG(2,8)).
import sys, os, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rt_lib import *
pts, lines, idx = pg2_8()
random.seed(1)
bad = 0; tot = 0
for trial in range(60):
    m = random.randint(4, 7)
    S = random.sample(range(73), m)
    sub = restrict(lines, S)
    # rango 3
    if any(set(S) <= L for L in sub): continue
    p = S[0]
    for a in (1, 2, 3):
        tot += 1
        if h_dual(S, sub, p, a) != h_brute(S, sub, p, a): bad += 1
print("casos", tot, "discrepancias", bad)
