"""Control propio de PLAR1. Python 3.10 o posterior."""
from collections import Counter
from random import Random
from itertools import product

if not __debug__:
    raise ValueError("Se requieren aserciones")
tot = Counter()
azar = Random(733468)


def periodo(a,b,T,marcas):
    """Mínimo por todos los destinos en el cilindro."""
    q = Counter()
    for i,filas in enumerate(marcas):
        assert filas
        for t in filas:
            for r in filas:
                if r!=t:
                    assert (r-t)%T>=a
        for t in range(T):
            v=min(a*(i-j)+(t-y)%T
                  for j in range(i+1) for y in marcas[j])
            assert v<b
            q[v]+=1
    tot["periodos"]+=1
    tot["celdas_periodicas"]+=sum(q.values())*a
    return q


def pulsos(a,b):
    for j in range(1,b//a):
        for s in [-1,1]:
            marcas=[{0,b}]*(b//a-j)+[{b-a,b}]
            for h in range(1,j+1):
                if s==1:
                    marcas.append({2*b-a*h,2*b-a})
                else:
                    marcas.append({b,b-a*h-a})
                    if h==1:
                        marcas[-1].add(b-a)
            q=periodo(a,b,2*b,marcas)
            for x in range(b):
                assert q[x]==2*len(marcas)+s*((x//a==j)-(x<a))


def perdidas(a,l):
    T=2*l-a
    M=7
    marcas=[{0,l-a}]+[{j*(l-a)%T} for j in range(1,M)]
    q=periodo(a,l,T,marcas)
    for x in range(l):
        assert q[x]==2*M-(x>=l-a)-(M-1)*(x<a)


def dividir(n,p):
    v=n%p
    assert n>=v*(p+1)
    return [p+1]*v+[p]*(n//p-v)


def edades(w,h,M,a,D):
    A=[[10**8]*(h+2) for i in range(w+2)]
    q=Counter()
    for i in range(w,0,-1):
        for j in range(h,0,-1):
            z=0 if (i,j) in M else 1+min(A[i+1][j],A[i][j+1])
            A[i][j]=z
            q[z]+=1
    assert max(q)<=D
    assert all(q[j]==(j+1)*len(M) for j in range(a))
    assert all(A[x][h]<a for x in range(1,w+1))
    tot["bloques"]+=1
    tot["celdas_finitas"]+=w*h
    return A


def esquina(a,l):
    q,r=divmod(l,a)
    wts=[azar.randint(-100,100) for _ in range(a+l-1)]
    def F(x):
        return sum((x-i-1)*wts[i] for i in range(x-1))
    suma=0
    for p,h,u,v in [(2*a,q*a-r,a-r,a-r),(a,(q-1)*a,r,a-r)]:
        H=a+h
        L=a+p
        M=set()
        w=L+2*a
        for base in [0,2*l]:
            M.update([(L,base+H),(a+u,base+a+v)])
            t=base+a+v
            for y in dividir(h-v,a):
                t+=y
                M.add((a,t))
            t=base+H
            for y in dividir(2*l-H-a,a)+[a]:
                t+=y
                for x in range(a,L+1,a):
                    M.add((x,t))
            assert t==base+2*l
        for x in range(L+a,w+1,a):
            for y in range(a,a+4*l+1,l):
                M.add((x,y))
        for x in range(a,L+1,a):
            M.add((x,4*l+a))
        A=edades(w,4*l+a,M,a,a+l-2)
        parcial=0
        for x in range(1,L+1):
            for y in range(1,4*l+1):
                z=1+(y-1)%(2*l)
                if a<x<=L and a<z<=H and (x>a+u or z>a+v):
                    assert A[x][y]==L+H-x-z
                    parcial+=wts[A[x][y]]
                else:
                    assert A[x][y]<4*a
        valor=F(p+h-u)+F(p+h-v)-F(p+h-u-v)-F(p)-F(h)
        assert parcial==2*valor
        suma+=valor
    assert suma==2*(F((q+1)*a)-F((q-1)*a))-F(2*a)-F(a)-F(l)+F(l-a)
    tot["cancelaciones"]+=1

def largo(a,s):
    H=s+2
    marcas={(a,a+1),(2*a,a+1),(3*a,a),(3*a,H)}
    t=a+1
    for d in dividir(H-t,a+1):
        marcas.add((a,t+a))
        t+=d
        marcas.add((2*a-1,t))
    assert t==H
    for x in (a,2*a,3*a):
        marcas.add((x,H+a+1))
    A=edades(3*a,H+a+1,marcas,a,s)
    for x,y in product(range(1,3*a+1),range(1,H+a+2)):
        if x>=2*a and a+1<=y<=H and (x,y)!=(2*a,a+1):
            assert A[x][y]==3*a+H-x-y
        else:
            assert A[x][y]<=2*a
    tot["piezas_largas"]+=1


for a in range(2,10):
    for b in range(a,6*a+1):
        pulsos(a,b)
    for l in range(2*a,6*a):
        perdidas(a,l)
    for r in range(1,a):
        esquina(a,10*a*a+r)
    for z in range(2,a+1):
        largo(a,10*a*a+a-2+z)
for k in sorted(tot):
    print(k,tot[k])
print("Sin diferencias.")
