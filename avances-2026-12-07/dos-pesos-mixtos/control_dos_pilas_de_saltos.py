"""Ensambla tablas enteras con ambos extremos y corrige el tramo binario."""
from collections import Counter
from itertools import product
from random import Random


def extremos(n,S):
    return [sum(x>=n-r for x in S) for r in range(n)]


def insertar(n,S,A):
    # El soporte del incremento se calcula de dos maneras.
    U = S.copy()
    columna = [0]*n
    limite = 0
    for a in A[::-1]:
        L=R=a
        while L in S:
            L-=1
        while R in S:
            R+=1
        assert limite<=L and R<n
        if limite:
            assert limite<L
        limite=R
        p=L+R-a
        if L<R:
            U.remove(p)
        if L:
            U.add(L)
        U.add(R)
        for i in range(1,n):
            columna[n-i]+=int(i<=L or p<i<=R)
    diff=[y-x for x,y in zip(extremos(n,S),extremos(n,U))]
    assert columna==diff
    assert [sum(x>=i for x in columna) for i in range(1,max(columna)+1)]==A
    return U,columna


def intermedio(n,izq,der,b):
    # Primero se construye una matriz 0/1 de márgenes prescritos.
    restante=[r-x-y for r,(x,y) in enumerate(zip(izq,der))]
    assert min(restante)>=0 and sum(restante)==sum(b)
    assert n*max(restante)<=2*sum(restante)
    c=[]
    for t in b:
        indices=sorted(range(n),key=lambda i:-restante[i])[:t]
        col=[0]*n
        for i in indices:
            restante[i]-=1
            col[i]=1
        c.append(col)
    assert not any(restante)
    # Alternar los desacuerdos solo entre filas que violan la condición.
    while True:
        for i in range(1,n):
            d=izq[i]-izq[i-1]
            delta=d
            for v in c:
                delta+=v[i]-v[i-1]
                if delta not in (0,1):
                    break
            else:
                continue
            for v in c:
                if v[i]!=v[i-1]:
                    v[i-1],v[i]=d,1-d
                    d=1-d
            break
        else:
            assert [sum(t) for t in c]==b
            return c


def tabla(n,lados,rnd):
    pilas=[]
    bordes=[]
    for lado in lados:
        S=set()
        c=[]
        h=0
        for A in lado:
            assert all(x-y>h for x,y in zip([n]+A,A))
            S,a=insertar(n,S,A)
            c.append(a)
            h+=len(A)
        pilas.append(c)
        bordes.append(extremos(n,S))
    total=sum(sum(t) for c in pilas for t in c)
    b=[]
    falta=n*(n-1)//2-total
    assert falta>=0
    while falta:
        x=n//2 if rnd is None else rnd.randint(1,n//2)
        b.append(min(falta,x))
        falta-=b[-1]
    c=intermedio(n,*bordes,b)
    fila=[0]*n
    for t in pilas[0]+c+pilas[1][::-1]:
        fila=[x+y for x,y in zip(fila,t)]
        assert all(v-u in (0,1) for u,v in zip(fila,fila[1:]))
    assert fila==list(range(n))


def altura_dos():
    cuentas=Counter()
    for n in range(3,15):
        for y in product(*(range(min(x,n-2*x)+1) for x in range(1,(n+1)//2))):
            columnas=[[i+j,j] for i,j in enumerate(y,1) if j]
            lados=[columnas[::2],columnas[1::2]]
            tabla(n,lados,None)
            cuentas[n]+=1
            cuentas["exceso"]+=int(len(columnas)*3>n)
    print("Altura dos",dict(cuentas))


def mas_alturas():
    rnd=Random(381)
    cuentas=Counter()
    for n in range(10,51):
        for _ in range(15):
            lados=[[],[]]
            limite=n
            while limite>=3:
                i=rnd.randrange(2)
                g=1+sum(len(A) for A in lados[i])
                if 3*g>n:
                    break
                h=rnd.randint(2,min(n//g-1,limite-1,8))
                F=[h+1]*g
                while sum(F)<n:
                    F.append(min(n-sum(F),rnd.randint(1,h+1)))
                A=[sum(max(0,x-j) for x in F) for j in range(1,h+1)]
                lados[i].append(A)
                limite-=h+1
            tabla(n,lados,rnd)
            cuentas[max(len(A) for L in lados for A in L)]+=1
    print("Altura máxima de las tablas adicionales",dict(sorted(cuentas.items())))


def cotas():
    # Pregunta separable por x. Se evalúan los extremos de los tramos
    # en y donde la cantidad de saltos mayores que j permanece fija.
    total=0
    for n in range(3,76):
        for j in range(n):
            suma=grandes=0
            for x in range(1,(n+1)//2):
                fin=min(x,n-2*x)
                casos=[fin]+[a for a in (j,j-x) if 1<=a<=fin]
                def q(y):
                    return int(y>j)+int(x+y>j)
                grandes+=q(fin)
                suma+=max([0]+[2*(x+2*y)-n*q(y) for y in casos])
            assert grandes<=n-1-j
            assert suma<=n*j
            total+=1
    print("Pares (n,j) con ambas desigualdades",total)


if __name__=='__main__':
    assert __debug__
    altura_dos()
    mas_alturas()
    cotas()
