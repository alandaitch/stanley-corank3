"""Revisión independiente de RECTAS_MIXTAS y RECTAS_BBB."""

from itertools import product
from rev_bb_giros import agregar, cortes, tramos


def proyecciones(c,p,q):
    # p = beta, q = gamma. La base se sobrestima por la cota de grado.
    base = {(i*q,j*q,(c-i-j)*q) for i in range(1,c) for j in range(1,c-i)}
    cuenta = 0
    def caras(cajas, d, minimo, indice):
        nonlocal cuenta
        for m in range(minimo,3*q+1):
            for x,y,z in cajas:
                assert any(max(x,z) <= m+i*q <= d-y for i in range(indice+1)), (x,y,z,m,p,q,c)
            cuenta += 1
    if c>=2:
        for u in tramos(c-2):
            a = agregar(base,"S"+u,"x","z",p,q)
            caras(a,p+c*q,p+q,c-2)
            for v in tramos(c-1):
                agregar(a,v+"X","y","z",p,q)
                agregar(a,v+"BC","y","z",p,q)
            for v in tramos(c):
                agregar(a,v+"B","y","z",p,q)
    if 2*p<=3*q:
        a = agregar(base,"C"*c,"x","z",p,q)
        b = agregar(a,"C"*(c-1)+"X","z","y",p,q)
        caras(b,2*p+c*q,2*p,c-1)
        for u in tramos(c):
            agregar(b,"B"+u+"B","y","z",p,q)
        agregar(b,"B"+"C"*(c-1)+"BC","y","z",p,q)
    if 3*p<=4*q:
        a = agregar(base,"C"*c,"y","z",p,q)
        b = agregar(a,"C"*c+"B","z","y",p,q)
        d = agregar(b,"C"*c+"L","x","y",p,q)
        caras(d,3*p+c*q,3*p-q,c)
        for i in range(c+1):
            agregar(d,"B"+"C"*i+"B"+"C"*(c-i)+"B","y","z",p,q)
    return cuenta


def ventanas(c,p,q):
    cuenta = 0
    def paso(x,y):
        nonlocal cuenta
        w = cortes(x.replace("L","BB").replace("S","CC"),p,q)
        t = cortes(y,p,q)
        assert t[-1]-w[-1]==p and all(any(m <= j <= m+p for j in t) for m in w), (x,y,p,q)
        cuenta += 1
    if 2*p<=3*q:
        for b in range(3,12-c):
            for v,w in product(tramos(c),tramos(b-2,"B","L")):
                paso("X"+"C"*(c-1)+"B"*(b-2),"L"+v+w)
        for s,(u,v) in enumerate([("B","L"),("X","L"),("X","XB"),("X","XX")]):
            for w in tramos(c-s):
                paso("B"+"C"*c+"B",u+w+v)
        for a in (c,c-1):
            x = "B"+"C"*a+"B"+"C"*(c-a)
            for i in range(a+1):
                paso(x,"C"*i+"B"+"C"*(a-i)+"L"+"C"*(c-a))
            if a>0:
                paso(x,"X"+"C"*(a-1)+"L"+"C"*(c-a))
    if 3*p<=4*q:
        for s,(u,v) in enumerate([("B","LB"),("X","LB"),("X","XL"),("X","XXB")]):
            for w in tramos(c-s):
                paso("B"+"C"*c+"BB",u+w+v)
        for w in tramos(c-4):
            paso("BCCB"+"C"*(c-2)+"B","XX"+w+"XX")
        for i in range(c+1):
            paso("B"+"C"*c+"BB","C"*i+"BB"+"C"*(c-i)+"L")
        for i,j,k in product(range(c+1),repeat=3):
            if i+j+k<=c:
                x = "B"+"C"*(i+j)+"B"+"C"*(c-i-j)+"B"
                y = "C"*i+"B"+"C"*j+"L"+"C"*k+"B"+"C"*(c-i-j-k)
                paso(x,y)
        if c>=5:
            for w in tramos(c-5):
                paso("C"*(c-5)+"CBCLCCBC",w+"XXXXX")
    return cuenta


if __name__ == "__main__":
    pesos = [(p,q) for q in range(2,6) for p in range(q+1,2*q+1)]
    print(sum(proyecciones(c,p,q) for p,q in pesos for c in range(1,8)), "controles de caras")
    print(sum(ventanas(c,p,q) for p,q in pesos for c in range(1,7)), "ventanas")
