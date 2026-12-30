"""Control de PMQC1. Python 3.10 o posterior con aserciones."""
from itertools import combinations,combinations_with_replacement
from math import gcd
from pathlib import Path
from collections import defaultdict,Counter

def vector(t,g,L,F):
    if L=='C':
        h,*m=map(int,F)
        assert t==1 and h>=1 and len(m) in (6,11)
        assert all(0<=v<2**h for v in m)
        H=5*h
        R=[g+3-y%5 for y in range(H)]
        q=[0]*9
        for v in m:
            V=[0 if v>>(y%h)&1 else R[y]+1 for y in range(H)]
            for i in range(2):
                for y in reversed(range(H)):
                    V[y]=min(V[y],V[(y+1)%H]+1)
            assert max(V)<=8
            for z in V:q[z]+=1
            R=V
        U=[1]+[5]*(len(m)//5)
        c=5
    else:
        U=list(map(int,L))
        if g==0:
            assert U==[5,5] and t>=2
            c=t
        else:
            assert U==[t,5] or (t==1 and U in ([5,1],[1,5,5],[5,1,5],[5,5,1]))
            c=5
        D=c+4-1
        q=[0]*(D+1)
        H=len(F)
        assert H and H%c==0
        A=[c-1+x for s in U for x in reversed(range(s))]
        R=A+[99]
        for y in reversed(range(H)):
            R[-1]=g+3-y%5 if g else 99
            m=int(F[y],16)
            assert 0<=m<1<<sum(U)
            for x in reversed(range(sum(U))):
                z=0 if m>>x&1 else 1+min(R[x],R[x+1])
                assert z<=D
                R[x]=z
                q[z]+=1
        assert R[:-1]==A
    for s in U:
        for i in range(c):
            for j in range(s):
                q[i+j]-=H//c
    assert sum(q)==0 and all(q[j]==(j+1)*q[0] for j in range(t))
    return (q[0],*q[t:-1]),H*sum(U)
def det(L):
    A = [list(row) for row in L]
    n = len(L)
    prev = sign = 1
    for k in range(n-1):
        if A[k][k] == 0:
            j = next((i for i in range(k+1,n) if A[i][k]), None)
            if j is None:
                return 0
            A[j],A[k] = A[k],A[j]
            sign = -sign
        for i in range(k+1,n):
            for j in range(k+1,n):
                val = A[i][j]*A[k][k]-A[i][k]*A[k][j]
                assert val % prev == 0
                A[i][j] = val//prev
        prev = A[k][k]
    return sign*A[-1][-1]


def certificar():
    L=defaultdict(list)
    celdas=n=0
    for li in Path('piezas_pesos_menores_que_cinco.txt').read_text().splitlines():
        t,g,A,*F=li.split()
        t,g=int(t),int(g)
        v,z=vector(t,g,A,F)
        celdas+=z
        L[t,g].append(v)
        n+=1
    assert set(L)=={(t,g) for t in range(1,5) for g in (0,6,7,8) if t+g>1}
    for (t,g),V in sorted(L.items()):
        d=len(V[0])
        m=gcd(*(det(T) for T in combinations(V,d)))
        assert m and (g or m==1)
        for T in combinations(V,d-1):
            D=[det(T+(r,)) for r in V]
            assert not any(D) or min(D)<0<max(D)
        print('Grupo',t,g,'dimensión',d,'piezas',len(V),'índice',m)
    print('Total de piezas',n,'celdas',celdas)

def clases():
    n=j=0
    for L in combinations_with_replacement(range(1,11),6):
        if L[0]>4 or L[-3]<=5 or sum(x%5!=0 for x in L)<3:
            continue
        n+=1
        if any(U[0]<=4 and sum(U)>=10 and sum(U)%5==0
               for r in range(1,7) for U in combinations(L,r)):
            continue
        j+=1
        assert sum(x%5==0 for x in L)>=2
    print('Listas',n,'con segunda opción',j)

def rectangulo(u,b):
    H=b+u
    if u==3:
        W=11
        T=H+15
        p={(3,3),(6,5),(11,3),(11,H)}
        y=5
        h=b-2
        # Alturas de tres y cuatro, ancho cuatro
        while h:
            d=3 if h%3==0 else 4
            assert h>=d
            y+=d
            p.add((4,y))
            h-=d
        assert y==H
        for x,d in [(3,5),(6,5),(11,3)]:
            p.update((x,y) for y in range(H+d,T+1,d))
    else:
        W=14
        T=H+36
        p={(5,4),(9,5),(14,4),(14,H)}
        y=5
        while y<T:
            h=T-y
            d=4 if y==5 or h%4==0 else 5
            assert h>=d
            y+=d
            p.update([(4,y),(8,y)])
        for y in range(H,T,6):
            p.update([(12,y+4),(14,y+6)])
    marcas={(x,y+i) for x,y in p for i in (0,T)}
    q=Counter()
    fila=[9999]*(W+2)
    for y in range(2*T,0,-1):
        for x in range(W,0,-1):
            z=0 if (x,y) in marcas else 1+min(fila[x],fila[x+1])
            q[z]+=1
            fila[x]=z
    assert max(q)<=b+3 and q[0]==len(marcas)
    assert all(q[j]==q[0]*(j+1) for j in range(u))
    for j in range(u+4,b+4):
        def R(t):return sum(0<=j-i<b for i in range(t))
        assert q[j]==2*(2*R(5)-R(u)),(u,b,j,q[j])
    return 2*T*W

if __name__=='__main__':
    certificar()
    clases()
    print('Celdas auxiliares',sum(rectangulo(u,b) for u in (3,4) for b in range(8,201)))
