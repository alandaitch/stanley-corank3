"""Control de la formula de cajas por actividad externa:
H_N(y) = sum_{T terna no colineal} y^{D(T)} [a_p][a_q][a_r],
D(T) = masa de las clases c fuera de T que son externamente pasivas respecto de T
(orden fijo de los puntos; las copias de una clase van juntas)."""
import random, itertools
from collections import defaultdict

def Tn(j): return (j + 1) * (j + 2) // 2 if j >= 0 else 0

def hvec(m, lines, a):
    n = sum(a); d = [sum(1 for L in lines if p in L) for p in range(m)]
    return [Tn(t) - sum(Tn(t - n + sum(a[p] for p in L)) for L in lines)
            + sum((d[p] - 1) * Tn(t - n + a[p]) for p in range(m)) for t in range(n - 2)]

def linea_de(lines, x, y):
    for L in lines:
        if x in L and y in L: return L
    return None

def h_cajas(m, lines, a):
    n = sum(a); H = defaultdict(int)
    for T in itertools.combinations(range(m), 3):
        p, q, r = T
        if linea_de(lines, p, q) is not None and r in linea_de(lines, p, q): continue
        D = 0
        for c in range(m):
            if c in T: continue
            # circuito fundamental de c respecto de la base T (por clases)
            circ = None
            for u, v in ((p, q), (p, r), (q, r)):
                L = linea_de(lines, u, v)
                if L is not None and c in L: circ = (c, u, v); break
            if circ is None: circ = (c, p, q, r)
            activo = c == min(circ)
            if not activo: D += a[c]
        # producto de [a_p][a_q][a_r]
        for i in range(a[p]):
            for j in range(a[q]):
                for k in range(a[r]):
                    H[D + i + j + k] += 1
    return [H[t] for t in range(n - 2)]

FANO = [(0,1,3),(1,2,4),(2,3,5),(3,4,6),(4,5,0),(5,6,1),(6,0,2)]
def lineas_completas(m, triples):
    L = [set(t) for t in triples]
    for x, y in itertools.combinations(range(m), 2):
        if not any(x in l and y in l for l in L): L.append({x, y})
    return [tuple(sorted(l)) for l in L]

rng = random.Random(3); ok = 0; tot = 0
casos = [(7, lineas_completas(7, FANO)), (5, lineas_completas(5, [])), (6, lineas_completas(6, [(0,1,2),(2,3,4)])),
         (9, lineas_completas(9, [(0,1,2),(3,4,5),(6,7,8),(0,3,6),(1,4,7),(2,5,8),(0,4,8),(1,5,6),(2,3,7),(0,5,7),(1,3,8),(2,4,6)])),
         (7, lineas_completas(7, [(0,1,2,3),(0,4,5),(1,4,6)]))]
for m, lines in casos:
    for _ in range(30):
        a = [rng.randint(1, 4) for _ in range(m)]
        perm = list(range(m)); rng.shuffle(perm)
        lines_p = [tuple(sorted(perm[x] for x in L)) for L in lines]
        a_p = [0] * m
        for i in range(m): a_p[perm[i]] = a[i]
        tot += 1
        ok += hvec(m, lines_p, a_p) == h_cajas(m, lines_p, a_p)
print('coinciden', ok, 'de', tot)
