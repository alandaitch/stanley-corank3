# Control literal, sin el marco en C++. Fuerza bruta con listas de bloques. Uso: literal.py K
# Comprueba L, L', C y C' como estan escritos, y el testigo contra L con {e,f}.
import sys
from itertools import permutations
from functools import lru_cache
T = range(1, 10)
def cuenta(X): return tuple(sum(1 for r in X if r < t) for t in T)
def pref(D):
    d, X = {0: cuenta(())}, []
    for b in D: X += b; d[len(X)] = cuenta(X)
    return d
def le(u, v): return all(a <= b for a, b in zip(u, v))
def modos(pS, pY, m): return (m in pY and le(pY[m], pS[m]), m + 1 in pY and le(pS[m], pY[m + 1]))
def continua(pS, pY, N): return all(any(modos(pS, pY, m)) for m in pS if 0 < m < N)
@lru_cache(None)
def destinos(extra): return [(Y, pref(Y)) for Y in sorted(set(permutations([(1, 3), (5, 7), (9,)] + [(z,) for z in extra])))]
def origenes(letras):
    vistos = set()
    def rec(q, S):
        if not q: vistos.add(S); return
        for a in set(q):
            r = list(q); r.remove(a); rec(tuple(r), S + ((a,),))
            for b in set(r):
                if b >= a and (a, b) not in ((1, 3), (5, 7)): s = list(r); s.remove(b); rec(tuple(s), S + ((a, b),))
    rec(tuple(letras), ()); return vistos
def huecos(Y):
    h, m = [], 1
    for b in Y:
        if len(b) == 2: h.append((m, b))
        m += len(b)
    return h
def parejas(S):
    r, m = [], 1
    for i, b in enumerate(S):
        if len(b) == 2: r.append((m, i))
        m += len(b)
    return r
@lru_cache(None)
def tiene(S, extra):
    p = pref(S); N = max(p); return any(continua(p, q, N) for _, q in destinos(extra))
def partible(S, i, extra):
    a, b = S[i]; return any(tiene(S[:i] + ((u,), (v,)) + S[i + 1:], extra) for u, v in ((a, b), (b, a)))
def main(K):
    from itertools import combinations_with_replacement as cr
    n = dict(origenes=0, conts=0, L=0, L_parejas=0, Lp=0, Lp_parejas=0, C=0, Cp=0, ef_no_partibles=0); mal = 0
    for extra in cr((0, 2, 4, 6, 8), K):
        for S in origenes((1, 3, 5, 7) + extra):
            Q = parejas(S)
            if not Q: continue
            n['origenes'] += 1; pS = pref(S); N = K + 4; pt = {}
            def P(i):
                if i not in pt: pt[i] = partible(S, i, extra)
                return pt[i]
            for Y, pY in destinos(extra):
                if not continua(pS, pY, N): continue
                n['conts'] += 1; (h1, p1), (h2, p2) = huecos(Y); sirve = {m: modos(pS, pY, m) for m in pS}; pide = [m for m in pS if 0 < m < N]
                for x in pS:
                    if h1 + 1 <= x <= h2 - 1 and sirve[x][0]:
                        n['L'] += p2 == (1, 3)
                        for j, i in Q:
                            if j < x + 1: continue
                            if p2 == (1, 3): n['L_parejas'] += 1; mal += not P(i)
                            else: n['ef_no_partibles'] += not P(i)
                    if p1 == (1, 3) and h1 <= x <= h2 - 2 and sirve[x][1]:
                        n['Lp'] += 1
                        for j, i in Q:
                            if j + 1 <= x: n['Lp_parejas'] += 1; mal += not P(i)
                Z = tuple((5, 7) if b == (1, 3) else (1, 3) if b == (5, 7) else b for b in Y); pZ = pref(Z)
                for k, prim, a, b in ((0, (1, 3), h1, h2 - 2), (1, (5, 7), h1 + 1, h2 - 1)):
                    if p1 == prim and all(sirve[m][k] for m in pide if a <= m <= b):
                        n['Cp' if k else 'C'] += 1
                        mal += not (continua(pS, pZ, N) and all(modos(pS, pZ, m)[k] for m in pS if sirve[m][k]))
    print('literal K=%d' % K, n, 'fallas=%d' % mal, flush=True)
def testigo():
    S, Y = ((1,), (2,), (5,), (7, 8), (3,)), ((1, 3), (2,), (8,), (5, 7), (9,)); e = (2, 8); pS, pY = pref(S), pref(Y)
    print('testigo {e,f}: S=125[78]3 Y=[13]28[57]9 continua=%s I(2)=%s [78] partible=%s destinos=%d' % (continua(pS, pY, 6), modos(pS, pY, 2)[0], partible(S, 3, e), len(destinos(e))))
testigo()
for k in range(int(sys.argv[1]) + 1): main(k)
