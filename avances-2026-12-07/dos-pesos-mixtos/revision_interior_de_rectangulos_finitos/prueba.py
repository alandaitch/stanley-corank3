"""Revisión de ICRF1. Perfiles por sumas de coordenadas y reparación por triángulos."""
from collections import Counter
import z3


def caja(p,q,i=0):
    return Counter(i+x+y for x in range(p) for y in range(q))


def ele(p,q,r,s,t):
    u=t-r
    v=s-p
    assert u>0 and v>0 and p>u and r>v and u+v==q
    return Counter(x+y for x in range(p) for y in range(r) if x<u or y<v)


def cono(a,b):
    L=a+b
    D=L-2
    R=caja(a,b)
    RR=caja(a,a)
    perfiles=[RR,ele(2*a,b,b,L,L)]
    assert perfiles[0]+perfiles[1]==R+R
    for i in range(1,a//2+1):
        perfiles.append(RR+RR+caja(i,a-i,a))
        perfiles.append(RR+RR+RR+RR-caja(i,i,a))
        perfiles.append(RR-caja(i,i,2*a-2*i))
    for j in range(2*a+1,L):
        p=(2*L-j)//2
        q=2*L-j-p
        assert a<=p<=q<=2*a
        perfiles.extend((caja(a,j-a),ele(j,p,q,L,L)))
    dual={i:z3.Real(f'w{i}') for i in [0,*range(a,D+1)]}
    soporte=z3.Solver()
    def evaluar(P):
        assert max(P)<=D and all(P[i]==(i+1)*P[0] for i in range(a))
        return sum(v*P[i] for i,v in dual.items())
    soporte.add(evaluar(R)==0,z3.Or(*[v!=0 for v in dual.values()]))
    for P in perfiles:
        soporte.add(evaluar(P)<=0)
    assert soporte.check()==z3.unsat


def parche(a,b):
    D=a+b-2
    L=a*(15+10*(D//a))
    K=3*D
    def margen(x,y):
        return min(x,y,L-1-x,L-1-y)
    marcas=set()
    iniciales=set()
    cubiertas=set()
    tab={(x,y) for x in range(L) for y in range(L)}
    def trasladar(x,y,t):
        return {(x-i,y-j) for i in range(t+1) for j in range(t+1-i)}
    def insertar(x,y):
        tri=trasladar(x,y,a-1)
        assert tri<=tab and tri.isdisjoint(iniciales)
        marcas.add((x,y))
        iniciales.update(tri)
        cubiertas.update(trasladar(x,y,D))
    for x,y in tab:
        if margen(x,y)<=K and (x+1)%a==(y+1)%a==0:
            insertar(x,y)
        # Retícula de rectángulos de ancho a y altura b con cizallamiento por fila.
        if margen(x,y)>K+a and (y-1)%b==0 and (x+(y-1)//b+1)%a==0:
            insertar(x,y)
    antes=len(marcas)
    for x,y in sorted(tab-cubiertas):
        if (x,y) not in cubiertas:
            insertar(x+a-1,y+a-1)
    assert tab<=cubiertas
    for x,y in tab:
        if margen(x,y)<=D:
            assert ((x,y) in marcas)==((x+1)%a==(y+1)%a==0)
    return len(marcas)-antes,len(tab)


if __name__=='__main__':
    assert __debug__
    t=0
    for a in range(2,14):
        for b in range(a+1,2*a+1):
            cono(a,b)
            t+=1
    print('Conos sin soporte no nulo',t)
    cuenta=[parche(a,b) for a in range(2,9) for b in range(2*a-1,2*a+2)]
    print('Parches',len(cuenta),'celdas',sum(n for m,n in cuenta),'inserciones',sum(m for m,n in cuenta))
