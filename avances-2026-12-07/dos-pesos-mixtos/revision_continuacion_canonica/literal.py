# Control literal, sin el marco en C++: listas de bloques y fuerza bruta. Uso: literal.py K
# Lemas M, M' y A como estan escritos, y el ejemplo de la seccion 6 de CONTINUACION_CANONICA.md.
import os, sys
from itertools import combinations_with_replacement as cr
_v = sys.argv; sys.argv = ['x', '-1']
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'revision_pareja_liviana')); sys.dont_write_bytecode = True
from literal import cuenta, pref, le, modos, continua, destinos, origenes, huecos, parejas, tiene, partible
sys.argv = _v
mas = lambda *u: tuple(map(sum, zip(*u))); AB, EF = cuenta((1, 3)), cuenta((5, 7))
def plano(S): return [r for b in S for r in b]
def hip(S, j, extra):                       # (M0), (M1), (M2) para la pareja en j, j+1
    s = plano(S); N = len(s); p = j + 1; l = sorted(extra + (9,), reverse=True)
    if not any(r >= 1 for r in s[p:]): return None
    W = cuenta(l[:p - 2]); return le(W, cuenta(s[:p - 2])), le(mas(W, EF), cuenta(s[:p]))
def hipp(S, q, extra):
    s = plano(S); T = s[q + 1:]; l = sorted(extra + (9,), reverse=True)
    if not any(r >= 1 for r in s[:q - 1]): return False
    W = cuenta(l[:len(T)]); return le(W, cuenta(T)) and le(mas(W, EF), mas(cuenta(T), cuenta(s[q - 1:q + 1])))
def YC(S, j, extra):
    p = j + 1; l = sorted(extra + (9,), reverse=True); fin = 0
    for b in reversed(S):
        if max(b) >= 1: break
        fin += len(b)
    c = len(plano(S)) - fin; s = [(x,) for x in l]; return tuple(s[:p - 2] + [(5, 7)] + s[p - 2:c - 3] + [(1, 3)] + s[c - 3:])
def YA(Y, p):                               # Y numeral
    r, m, cola = [], 0, []
    for b in Y:
        if m < p - 1: r.append(b); m += len(b)
        elif b != (1, 3): cola += b
    return tuple(r + [(1, 3)] + [(x,) for x in sorted(cola)])
def main(K):
    n = dict(origenes=0, conts=0, M=0, M_parejas=0, Mp=0, Mp_parejas=0, A=0, A_parejas=0); mal = 0
    for extra in cr((0, 2, 4, 6, 8), K):
        for S in origenes((1, 3, 5, 7) + extra):
            Q = parejas(S)
            if not Q: continue
            n['origenes'] += 1; pS = pref(S); N = K + 4
            for j, i in Q:
                h = hip(S, j, extra)
                if h and all(h):
                    n['M'] += 1; mal += not continua(pS, pref(YC(S, j, extra)), N) or not tiene(S, extra)
                    for _, k in Q:
                        if k != i: n['M_parejas'] += 1; mal += not partible(S, k, extra)
                if hipp(S, j, extra):
                    n['Mp'] += 1; mal += not tiene(S, extra)
                    for _, k in Q:
                        if k != i: n['Mp_parejas'] += 1; mal += not partible(S, k, extra)
            for Y, pY in destinos(extra):
                if not continua(pS, pY, N): continue
                n['conts'] += 1; (h1, p1), (h2, p2) = huecos(Y)
                if p2 != (1, 3): continue
                y = plano(Y); s = plano(S)
                for j, i in Q:
                    p = j + 1
                    if not h1 + 2 <= p <= h2: continue
                    if not all(modos(pS, pY, m)[1] for m in pS if max(h1, 1) <= m <= p - 2): continue
                    if not le(cuenta(s[:p]), mas(cuenta(y[:p - 1]), AB)): continue
                    n['A'] += 1; mal += not continua(pS, pref(YA(Y, p)), N)
                    for q, k in Q:
                        if q + 1 <= p - 2: n['A_parejas'] += 1; mal += not partible(S, k, extra)
    print('literal K=%d' % K, n, 'fallas=%d' % mal, flush=True)
def ejemplo():
    e = (0, 0, 2); S = ((1,), (2, 5), (0, 0), (3,), (7,)); Y = ((0,), (0,), (5, 7), (9,), (2,), (1, 3)); Z = ((1, 3), (9,), (5, 7), (2,), (0,), (0,)); pS, pY, pZ = pref(S), pref(Y), pref(Z)
    print('ejemplo: huecos Y', huecos(Y), 'Y2', huecos(Z)); print('  continua Y=%s Y2=%s' % (continua(pS, pY, 7), continua(pS, pZ, 7)))
    print('  modos (I, II) por lugar: Y', {m: modos(pS, pY, m) for m in pS}); print('  modos (I, II) por lugar: Y2', {m: modos(pS, pZ, m) for m in pS})
    print('  (M1), (M2) para p=5:', hip(S, 4, e)); E = tuple(a - b for a, b in zip(cuenta((0, 0, 5, 7)), cuenta((1, 2, 5)))); Qv = cuenta((0, 0))
    print('  E=%s (A2)=%s' % (E, le(Qv, mas(E, AB)))); u = cuenta((0,)); print('  K1 completa: E<=1_u %s, E+1_x>=1_u %s' % (le(E, u), le(u, mas(E, cuenta((9,))))))
    print('  partibles:', [partible(S, i, e) for _, i in parejas(S)])
    for u, v in ((2, 5), (5, 2)): T = ((1,), (u,), (v,), (0, 0), (3,), (7,)); print('  {2,5} partida como %d,%d: Y continua=%s, Y2 continua=%s' % (u, v, continua(pref(T), pY, 7), continua(pref(T), pZ, 7)))
    T = ((1,), (2, 5), (0,), (0,), (3,), (7,)); print('  {0,0} partida: Y continua=%s, Y2 continua=%s' % (continua(pref(T), pY, 7), continua(pref(T), pZ, 7)))
    F = tuple(a - b for a, b in zip(cuenta((1, 3)), cuenta((1,)))); print('  en Y2, E=%s, E<=1_2: %s' % (F, le(F, cuenta((2,)))))
ejemplo()
for k in range(int(sys.argv[1]) + 1): main(k)
