"""Pares de columnas por particiones, incluida la versión sin geometría."""
from itertools import combinations_with_replacement
from collections import Counter


def grupos(n, limite):
    if n == 0:
        yield ()
    for x in range(1, min(n, limite)+1):
        for y in grupos(n-x, x):
            yield (x,)+y


def perfil(p):
    return sorted(i for x in p for i in range(x))


def verificar(n, cuenta):
    filas = [(p[0], perfil(p)) for p in grupos(n, n) if p[0]>1]
    for (a, x), (b, y) in combinations_with_replacement(filas, 2):
        rho = n+1-a-b
        if rho < 1:
            continue
        d = [i-r-s for i, (r, s) in enumerate(zip(x,y))]
        S = sum(d)
        assert min(d)>=0 and n*max(d)<=2*S
        for i, j in enumerate(d):
            assert 2*sum(d[:i]) >= (i-1)*j
            assert 2*sum(d[i+1:]) >= (n-1-i)*(j+rho-1)
        cuenta["pares"] += 1
        W = [sum(max(0, z-i) for z in d) for i in range(2*S//n+2)]
        for i, (v,w) in enumerate(zip(W,W[1:])):
            assert (i+2)*v <= 2*S-n*i+i*w
            assert 2*(2*S+n)*v <= (2*S-n*i)*(2*S+n-n*i)
            cuenta["topes"] += 1
        if max(d)>rho+1:
            cuenta["inversiones grandes"] += 1


if __name__ == "__main__":
    c = Counter()
    for n in range(4,19):
        verificar(n,c)
    print(sorted(c.items()))
