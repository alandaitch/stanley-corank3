# u0 = 1: compara las cadenas pares del D' bicolor OE (filas unitarias) con D' fino (INF, sección 2)
# sobre el tablero perforado: a0 filas de longitud x y una de cada longitud de {1..x-1} menos {R^O_c}.
import pickle, sys
from bisect import bisect_left
from math import comb
from dbic import correr
def dfino(x, rows, ms):
    free = sorted(rows); ms = [m for m in ms if m >= 2]
    if not ms: return []
    J = max(ms) - 1; nu = [0] + [sum(max(0, m - j) for m in ms) for j in range(1, J + 1)]; p = J; cad = []
    while p >= 1 and any(nu[1:p + 1]):
        if len(free) < p + 1: return None
        f = lambda i: free[-(i + 1)]
        o = [min(x, f(p) + p - i) for i in range(p + 1)]
        q = 0
        while q < p and nu[q + 1] >= o[q + 1]: q += 1
        ch = []
        for i in range(1, q + 1): ch.append(o[i]); nu[i] -= o[i]
        if q: del free[len(free) - (q + 1):]
        for i in range(q + 1, p + 1):
            if nu[i] == 0: continue
            for _ in range(2 if i == 1 else 1):
                pos = bisect_left(free, nu[i])
                if pos == len(free): return None
                del free[pos]
            ch.append(nu[i]); nu[i] = 0
        if ch: cad.append(ch)
        p = q
    return cad
tot = igual = 0
for fn in sys.argv[1:]:
    for f in pickle.load(open(fn, "rb")):
        if f["u0"] != 1: continue
        x = f["x"]; mi = [m for m in f["mi"] if m >= 2]
        JO = max(mi) - 1 if mi else 0
        RO = [sum(max(0, m - c) for m in mi) for c in range(1, JO + 1)]
        rows = [x] * f["a0"] + [l for l in range(1, x) if l not in RO]
        tot += 1; igual += dfino(x, rows, f["me"]) == f["ce"]
print("u0=1: corridas", tot, "cadenas pares idénticas al D' fino perforado:", igual)
