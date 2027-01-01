"""Control independiente de los espesores. Python 3.10+."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations,product
from math import factorial
from platform import python_version


def rango(A):
    # Elimine filas por fracciones exactas.
    p={}
    for row in A:
        t=list(map(F,row))
        for k in range(len(t)):
            x=t[k]
            if not x:
                continue
            if k in p:
                t=[a-x*b for a,b in zip(t,p[k])]
            else:
                p[k]=[z/x for z in t]
                break
    return len(p)


def geometria(m,grandes):
    L=[tuple(x) for x in grandes]
    L+=[p for p in combinations(range(m),2) if not any(set(p)<=set(r) for r in L)]
    f=[sum(i in r for r in L) for i in range(m)]
    h=1-m+sum(len(r)-1 for r in L)
    return L,f,h


def rangos_formales(m,grandes):
    L,f,h=geometria(m,grandes)
    K=max(map(len,L))
    t=[1]+[x-1 for x in f]
    hist=Counter()
    def fila(R,i):
        return tuple(int(k in R)-int(i==0 or i==k+1) for k in range(m))
    def rec(j,D):
        if j==len(L):
            assert sum(t)==h
            D=D+[fila((),i) for i,b in enumerate(t) if b]
            hist[rango(D)]+=1
            return
        for i,b in enumerate(t):
            if b:
                t[i]-=1
                rec(j+1,D+[fila(L[j],i)])
                t[i]+=1
    rec(0,[])
    assert min(hist)>=m-K
    print('Rangos formales',m,grandes,sorted(hist.items()))


def numerador(S):
    out=Counter()
    for k in range(1,len(S)+1):
        for U in combinations(S,k):
            c=tuple(map(min,zip(*U)))
            for j in range(4):
                for I in combinations(c,j):
                    out[sum(I)]+=(-1)**(1+k+j)
    return out


def capas(S,n):
    H=sorted({z for x,y,z in S}|{0},reverse=True)
    b=[u-v for u,v in zip(H,H[1:])]
    G=[]
    V=[[] for p in S]
    edades=[]
    for j,u in enumerate(H[:-1]):
        M=n-u
        X=[i for i,p in enumerate(S) if p[2]>=u]
        Y=[i for i in X if not any(i!=l and S[i][0]<=S[l][0] and S[i][1]<=S[l][1] for l in X)]
        Z=sorted(Y,key=S.__getitem__)
        A=[M-S[i][0]-S[i][1] for i in Z]
        edades.append([x for x in A if x])
        for i in Z:
            V[i].append(j)
        G.append([M-x-y for x,y in zip([0]+[S[i][0] for i in Z],[S[i][1] for i in Z]+[0])])
        assert all(w>0 for w in G[-1]) and sum(G[-1])==M+sum(A)
    return b,G,V,edades


def ejemplo(P,Q,R,J,Z):
    assert min(P,Q,J)>0 and Z>=0 and R>J+Z
    a=(P,Q,R-J,J,J+Z)
    n=sum(a)
    L,f,h=geometria(5,[(0,2,3),(1,2,4)])
    assert h==4
    C=(P+R-J,Q+J+Z,J) if Z else (P+J,Q+R-J,J)
    S=[(P,Q,R+Z+J),(P,Q+R,Z+J),C,(P+R+Z,Q,J)]
    assert all(sum(p)==n and min(p)>0 for p in S) and len(set(S))==h
    perfil=Counter({0:1,n:-h})
    perfil.subtract(n-sum(a[i] for i in r) for r in L)
    perfil.update(n-a[i] for i in range(5) for t in range(f[i]-1))
    assert numerador(S)==perfil
    b,G,V,edades=capas(S,n)
    if Z:
        assert b==[R,Z,J]
        assert G==[[P,Q],[P,Q+R],[P+Z,R-J,J+Z,Q]]
        assert edades==[[],[],[Z]]
    else:
        assert b==[R,J]
        assert G==[[P,Q],[P,J,R-J,Q]]
        assert edades==[[],[]]
    D,E=[],[]
    fuentes,salidas,usados=[],[],[]
    B=n-sum(b)
    assert B==P+Q
    def camino(I,t,*filas):
        # Use un índice de sitio o una tupla de puntos.
        puntos=() if isinstance(I,int) else I
        vida=V[I] if isinstance(I,int) else []
        assert not puntos or puntos in L
        fuentes.append(I)
        salidas.append(t)
        D.append([int(i in puntos)-int(i==t or t==-1) for i in range(5)])
        E.append([filas.count(i)-int(i in vida)-int(t==-1) for i in range(len(b))])
        masa=sum(a[j] for j in puntos)+sum(b[j] for j in vida)
        for j in filas:
            masa-=b[j]
            usados.append((j,masa))
        assert masa==(B if t==-1 else a[t])
        assert sum(x*y for x,y in zip(D[-1],a))==sum(x*y for x,y in zip(E[-1],b))
    j=len(b)-1
    camino((0,1),-1)
    camino((0,2,3),0,0)
    camino((1,2,4),1,*([1,0] if Z else [0]))
    camino((0,4),0,*([j,1] if Z else [j]))
    camino((1,3),1,j)
    camino((3,4),4 if Z else 3,j)
    camino(0,2,j)
    for i,t in enumerate(([4,3,3] if Z else [3,4,4]),start=1):
        camino(i,t)
    assert Counter(fuentes)==Counter(L+list(range(h)))
    assert Counter(salidas)==Counter([-1]+[p for p in range(5) for _ in range(f[p]-1)])
    assert Counter(usados)==Counter((j,u) for j,g in enumerate(G) for u in g)
    assert rango(D)==3==rango([d+e for d,e in zip(D,E)])
    assert rango(E)==len(b)
    assert sorted(a[2:])!=sorted(b)
    return b,a


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Active las aserciones')
    print('Python',python_version())
    for m,grandes in [(3,[]),(4,[]),(4,[(0,1,2)]),(5,[(0,2,3),(1,2,4)])]:
        rangos_formales(m,grandes)
    total=Counter()
    for P,Q,J,Z in product(range(1,5),range(1,5),range(1,6),range(6)):
        for R in range(J+Z+1,J+Z+8):
            b,a=ejemplo(P,Q,R,J,Z)
            total[len(b)]+=1
    print('Dos versiones. Ensayos por cantidad de espesores',sorted(total.items()))
    A=factorial(5)*5**5
    C=2*A+1
    for Z in [0,C]:
        b,a=ejemplo(C**3,C**4,C**2,1,Z)
        assert min(abs(sum(x*y for x,y in zip(v,b))) for v in product(range(-40,41),repeat=len(b)) if any(v))>0
        print('Espesores sin relaciones hasta 40',b,'pesos',a)
