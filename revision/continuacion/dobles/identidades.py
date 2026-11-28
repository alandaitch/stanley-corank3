"""Control 8: identidades y cotas del material, contra geometrías auténticas.

- R_1 de HISTOGRAMAS (fórmula con a, G, I, e, g_h);
- área: 2R_1+R_2+...+R_J = Kk + C(k,2) - b'  (b' = e-1+c con tres dobles);
- una doble: e >= k-1 y e >= J(J-1);
- dos dobles: b' = e y e + s >= U (rango), e >= (J-3)(J+1) si J >= 17;
- I(I-V) <= V e (e-1).
"""
import os, sys, random
from math import comb
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from nucleo import *
from barrido_geometrias import geometrias


def main():
    rng = random.Random(4242)
    n_ok = 0
    for nombre, pts, lines in geometrias(rng, 1500):
        if len(pts) < 6 or not rango3(pts, lines):
            continue
        for t in (1, 2, 3):
            for _ in range(4):
                D = frozenset(rng.sample(pts, t))
                w = {p: (2 if p in D else 1) for p in pts}
                P = parametros(pts, lines, w)
                J, k, K, R, A = P['J'], P['k'], P['K'], P['R'], P['A']
                mass = lambda L: sum(w[p] for p in L)
                sec = [L for L in lines if L != A]
                e = sum(1 for L in lines if not (L & D))
                deg = {p: sum(1 for L in lines if p in L) for p in D}
                bprima = len(sec) - sum(deg[p] - 1 for p in D)
                if J >= 1:
                    assert 2 * R[0] + sum(R[1:]) == K * k + comb(k, 2) - bprima
                V = sum(1 for p in pts if w[p] == 1)
                puras = [L for L in lines if not (L & D)]
                I = sum(len(L) for L in puras)
                if e:
                    assert I * (I - V) <= V * e * (e - 1)
                if t == 1 and 1 <= J < k:
                    assert e >= k - 1 and e >= J * (J - 1), (nombre, e, k, J)
                if t == 2:
                    assert bprima == e
                if t == 3 and J >= 1:
                    c = int(any(D <= L for L in lines))
                    assert bprima == e - 1 + c
                    a = len(A & D); G = K - 2 * a
                    multi = [L for L in sec if len(L & D) >= 2]
                    tt = 3 if c else 2
                    form = 3 * V - a * G - G * (a == 0) - 2 * (e - (a == 0)) + I + \
                        sum((tt - 1) * (2 - (len(L) - len(L & D))) for L in multi)
                    assert R[0] == form, (nombre, R[0], form)
                n_ok += 1
    print('identidades verificadas en', n_ok, 'elecciones ponderadas')


if __name__ == '__main__':
    main()
