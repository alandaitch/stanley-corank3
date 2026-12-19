"""Control independiente de BB_GIROS mediante anchuras de cajas y proyecciones.

Se usan cajas con extremos superiores excluidos. La base dilatada se
sobrestima con todos los máximos posibles de la cota por grado.
"""

from itertools import product
from math import comb


def tramos(c, u="C", v="S"):
    if c == 0:
        yield ""
    if c >= 1:
        for x in tramos(c-1,u,v):
            yield u+x
    if c >= 2:
        for x in tramos(c-2,u,v):
            yield v+x


def cortes(x,p,q):
    w = dict(B=p,C=q,L=2*p,S=2*q,X=p+q)
    t = [0]
    for a in x:
        t.append(t[-1]+w[a])
    return t


def agregar(base,x,eje,prefijo,p,q):
    a = "xyz".index(eje)
    b = "xyz".index(prefijo)
    d = 3-a-b
    t = cortes(x,p,q)
    salida = set()
    for caja in base:
        assert any(caja[b] <= m and caja[d] <= t[-1]-m for m in t), (caja,x,eje,prefijo,p,q)
        v = list(caja)
        v[a] += p
        salida.add(tuple(v))
    for m in t[1:-1]:
        v = [0,0,0]
        v[a],v[b],v[d] = p,m,t[-1]-m
        salida.add(tuple(v))
    return salida


def cara(cajas,x,total,p,q):
    t = cortes(x,p,q)
    for _,b,d in cajas:
        assert any(d <= m <= total-b for m in t), (b,d,total,x)


def giros(c,p,q):
    base = {(i*q,j*q,(c-i-j)*q) for i in range(1,c) for j in range(1,c-i)}
    total = 0
    for giro,cond in [(1,""),(1,"S0"),(1,"S1"),(2,"")]:
        bajo = set()
        for x in tramos(c):
            if cond=="S0" and not x.endswith("S"):
                continue
            bajo.update(agregar(base,x,"x","y",p,q))
        alto = set()
        for u in ("B","X"):
            for x in tramos(c-(u=="X")):
                if cond=="S1" and not x.endswith("S"):
                    continue
                if giro==1:
                    alto.update(agregar(bajo,u+x,"x","y",p,q))
                else:
                    alto.update(agregar(bajo,x+u,"y","z",p,q))
        cara(alto,"C"*c,c*q+2*p,p,q)
        objetivos = []
        if giro==2:
            objetivos += ["X"+v+"X" for v in tramos(c-2)]
            objetivos += ["X"+v+"BC" for v in tramos(c-2)]
            objetivos += ["X"+v+"B" for v in tramos(c-1)]
        elif cond=="S0":
            if c>=3:
                objetivos += [v+"L"+z for v in tramos(c-2) for z in ("CC","S")]
        elif cond=="S1":
            if c>=2:
                objetivos += [v+"L" for v in tramos(c)]
        else:
            objetivos += [v+"BB" for v in tramos(c)]
            objetivos += [v+z for v in tramos(c-1) for z in ("BBC","XB")]
        for x in objetivos:
            agregar(alto,x,"z","y",p,q)
            total += 1
    z0 = agregar(base,"C"*c,"z","x",p,q)
    z1 = agregar(z0,"C"*c+"B","y","z",p,q)
    z2 = agregar(z1,"C"*c+"L","x","z",p,q)
    cara(z2,"C"*c+"B",c*q+3*p,p,q)
    for a in range(4):
        ini,fin = [("B","BB"),("X","BB"),("X","BX"),("X","XX")][a]
        for x in tramos(c-a):
            agregar(z2,ini+x+fin,"z","y",p,q)
            total += 1
    return total


def ventanas(b,c,p,q):
    total = 0
    def revisar(x,y):
        nonlocal total
        a = cortes(x.replace("L","BB").replace("S","CC"),p,q)
        t = cortes(y,p,q)
        assert a[-1]+p == t[-1] == b*p+c*q, (x,y)
        assert all(any(m <= j <= m+p for j in t) for m in a), (x,y,p,q)
        total += 1
    for k in range(3,min(b-1,c)+1):
        d,e = b-k-1,c-k
        x = "X"*(k-2)+"C"*e+"B"*d+"XX"
        for u,v in product(tramos(e+k%2),tramos(d+1-k%2,"B","L")):
            revisar(x,"LS"*((k-2)//2)+"L"*(k%2)+u+v+"SL")
    if c>=2 and b>=3:
        d,e = b-3,c-2
        if d==0:
            for u in tramos(c):
                revisar("X"+"C"*e+"X","L"+u+"B")
        elif e>0:
            for v,u in product(tramos(d-1,"B","L"),tramos(e)):
                revisar("XC"+"B"*d+"C"*(e-1)+"X","LS"+v+u+"L")
    if b==3 and c>=3:
        for v in tramos(c-3):
            revisar("C"*(c-2)+"LS","X"+v+"XX")
    return total


def oferta(b):
    for j in range(b-2):
        cupo = sum((a-(a>=b-j))//2 for a in range(3,b))
        if b>=4:
            demanda = (comb(b,2)-j)//3
            if b<6:
                demanda = min(demanda,b-3)
            assert cupo>=demanda, (b,j)


if __name__ == "__main__":
    pesos = [(3,2),(4,3),(5,4),(6,4)]
    print(sum(giros(c,p,q) for p,q in pesos for c in range(1,9)), "destinos de proyección")
    print(sum(ventanas(b,c,p,q) for p,q in pesos for b in range(3,11)
              for c in range(1,12-b)), "ventanas")
    for b in range(3,11):
        oferta(b)
