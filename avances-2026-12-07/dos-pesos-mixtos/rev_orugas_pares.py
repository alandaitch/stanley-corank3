"""Comparación de prefijos independiente para Orugas pares."""

from itertools import product
from rev_estrellas import contacto, cortes, cubre


def control(n):
    a,d,r,m = [],[],[],[]
    for j in range(2*n):
        resto = "SL"*((2*n-j-1)//2)
        x = "X"*j
        a.append("C"+x+("B" if j%2 else "CL")+resto)
        d.append(resto+("C" if j%2 else "SB")+x+"B")
        r.append(resto+("C" if j%2 else "SB")+x)
        for q in (a,d,r):
            w = q[-1]
            assert w.count("X") == j
            assert cortes(w)[-1] == (4*n-(q is r),2*n-(q is r))
            assert all(2*b-t == -min(t%4,4-t%4) for t,b in
                       cortes(w.replace("L","BB").replace("S","CC")))
        assert contacto(r[-1])
        assert a[-1][-1] in "LB"
        for w in (a[-1][1:],d[-1][:-1],r[-1]):
            assert w.count("B")+w.count("C") == 1
    for i in range(n+1):
        m.append("XX"*i+"SL"*(n-i))
    casos = 0
    for w,v in product(r,a+d+m):
        assert cubre(w,v)
        casos += 1
    for w,v in product(a+d,a+d):
        assert cubre(w,v) and cubre(w,v,-1)
        casos += 2
    for w,v in product(m,a+d):
        assert cubre(w,v,-1)
        casos += 1
    for j,w in enumerate(m):
        for v in m[j:]:
            assert cubre(w,v)
            casos += 1
    return casos


if __name__=="__main__":
    assert cubre("XXB","LSL")
    print(1+sum(control(n) for n in range(1,4)), "comparaciones")
