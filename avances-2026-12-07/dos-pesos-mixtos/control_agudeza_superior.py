"""Comprobación de dos filas y divisores de las reparaciones."""
from itertools import accumulate,combinations
from collections import Counter


def compatibles():
    total=pos=0
    for J in combinations(range(10),4):
        a=[3 if i in J else 2 for i in range(10)]
        for r in range(5):
            b=[6]*4
            b.insert(r,3)
            total+=1
            if all(any(x<=y<=x+3 for y in accumulate(b)) for x in accumulate(a)):
                pos+=1
    assert pos==0
    print('Pares de órdenes de masas',total,'compatibles',pos)


def comprobar(herencia):
    a=[1]*4+[2]*4+[3]*5+[9]
    m=len(a)
    n=sum(a)
    g=12 if herencia else 8
    L=[(i,i+4,8+int(not herencia)+i,13) for i in range(4)]+[(0,1,g),(2,3,g)]
    U=set(combinations(range(m),2))
    for r in L:
        assert set(combinations(r,2))<=U
        U.difference_update(combinations(r,2))
        for j in range(2,len(r)):
            assert a[r[j]]>=2*sum(a[i] for i in r[:j])-3
    L+=sorted(U)
    sitios=[]
    anterior=[]
    for i in range(1,m):
        grupos=[sum(a[j] for j in r if j<i) for r in L if i in r and min(r)<i]
        nuevo=grupos
        if i==12:nuevo=[3,3,2,2,2,3,2,2,2,3] if herencia else [3,1,2]*3+[3,3]
        if i==13:nuevo=[6,6,3,6,3,6] if herencia else [6,6,6,6,3]
        assert sorted(grupos+([3] if i==13 and herencia else []))==sorted(nuevo)
        M=sum(a[:i])
        x=0
        fila=[]
        for j,b in enumerate(nuevo):
            q=x+b
            x=q
            if i==13 and j==0 and herencia:
                x-=3
                assert (x,x) in anterior
            elif j+1<len(nuevo):
                sitios.append((n-M,x,M-q))
            if j+1<len(nuevo):fila.append((x,q))
        assert x==M
        assert all(any(u<=r and s<=v+a[i-1] for r,s in fila) for u,v in anterior)
        anterior=fila
    D={(i,j,k) for x,y,z in sitios for i in range(x) for j in range(y) for k in range(z)}
    H=Counter(map(sum,D))
    P=Counter({0:1})
    for r in L:P[n-sum(a[i] for i in r)]-=1
    for i,b in enumerate(a):P[n-b]+=sum(i in r for r in L)-1
    P[n]=-sum(P.values())
    for i,h in H.items():
        for j,u in enumerate((1,-3,3,-1)):P[i+j]-=h*u
    assert not any(P.values())
    print('Herencia',herencia,'sitios',len(sitios),'divisores',len(D))


if __name__=='__main__':
    assert __debug__
    compatibles()
    for opcion in (False,True):comprobar(opcion)
