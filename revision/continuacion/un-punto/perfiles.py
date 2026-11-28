"""Reverifica los perfiles finales guardados (a=4: 18; a=5: 2) con código propio.

Para cada perfil (rayos, longitudes exteriores, peso a):
  - calcula K, k, J y las necesidades firmadas;
  - corre D'' propio;
  - convierte las cadenas en un ideal y verifica cierre, pureza y función de
    Hilbert contra el polinomio del perfil (válido hasta grado n-3).
El polinomio del perfil: (1-y)^3 H = 1 - sum_L y^{n-w_L} + (d-1) y^{n-a} + O(y^{n-1}).
"""
import re, sys
from math import comb
from nucleo import dprime, chains_to_ideal, verify_ideal, Falla

def profile_h(rays, ext, a):
    W = sum(rays); n = W + a
    num = [0]*(n+1); num[0] = 1
    for g in rays:
        num[n-(g+a)] -= 1
    for l in ext:
        num[n-l] -= 1
    num[n-a] += len(rays)-1
    d = n-3
    # dividir por (1-y)^3 hasta grado d
    return [sum(num[j]*comb(i-j+2, 2) for j in range(i+1)) for i in range(d+1)]

def needs(rays, ext, a):
    W = sum(rays); n = W+a
    ws = sorted([g+a for g in rays]+list(ext), reverse=True)
    K = ws[0]; k = n-K; sec = ws[1:]; J = sec[0]-2
    d = len(rays)
    beta = [sum(1 for x in sec if x >= j+2) - (d-1)*(a >= j+2) for j in range(1, J+1)]
    R = [sum(beta[i:]) for i in range(J)]
    return n, K, k, J, R, beta

def check(rays, ext, a):
    n, K, k, J, R, beta = needs(rays, ext, a)
    assert min(beta) >= 0 and J < k
    ch = dprime(K, k, R, poda=True)
    I = chains_to_ideal(n, k, ch)
    h = profile_h(rays, ext, a)
    ok, why = verify_ideal(I, h)
    return ok, why, (n, K, k, J, len(I))

def main():
    out = []
    base = '../../../continuacion-ponderada/'
    tot = 0; bad = 0
    for line in open(base+'geometry/presupuesto_cuatro.log'):
        m = re.match(r'perfil .*grupos ([\d ]+); rectas (.*)', line.strip())
        if not m:
            continue
        rays = [int(x) for x in m.group(1).split()]
        ext = []
        for tok in m.group(2).split():
            l, c = tok.split('x'); ext += [int(l)]*int(c)
        # completar las rectas ordinarias que el registro omite (pares restantes)
        W = sum(rays)
        rest = comb(W, 2)-sum(comb(g, 2) for g in rays)-sum(comb(l, 2) for l in ext)
        assert rest >= 0
        ext += [2]*rest
        ok, why, info = check(rays, ext, 4)
        tot += 1; bad += (not ok)
        out.append('a=4 rayos=%s ext=%s ordinarias=%d -> %s %s' % (rays, m.group(2), rest, why, info))
    for rays, ext in [([7, 7, 7, 7, 7, 7, 2, 1], [5]*1+[6]*27+[7]*20+[8]*1),
                      ([7, 7, 7, 7, 7, 7, 2, 1], [6]*30+[7]*17+[8]*2)]:
        W = sum(rays)
        rest = comb(W, 2)-sum(comb(g, 2) for g in rays)-sum(comb(l, 2) for l in ext)
        assert rest >= 0
        ext = ext+[2]*rest
        ok, why, info = check(rays, ext, 5)
        tot += 1; bad += (not ok)
        out.append('a=5 rayos=%s ordinarias=%d e=%d -> %s %s' % (rays, rest, len(ext), why, info))
    out.append('perfiles=%d fallidos=%d' % (tot, bad))
    print('\n'.join(out))

if __name__ == '__main__':
    main()
