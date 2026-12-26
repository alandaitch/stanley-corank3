"""Revisión independiente del flujo de coste mínimo por caminos aumentantes."""
from collections import Counter
from itertools import accumulate
from control_interpolacion_general import conteo,factible


class Red:
    def __init__(self,n):
        self.n=n
        self.arcos=[]
    def arco(self,a,b,c,k):
        i=len(self.arcos)
        self.arcos.extend([[a,b,c,k],[b,a,0,-k]])
        return i
    def caminos(self,s=None):
        D=[0 if s is None or i==s else None for i in range(self.n)]
        parent=[None]*self.n
        for _ in range(self.n):
            mod=False
            for i,(a,b,c,k) in enumerate(self.arcos):
                if c and D[a] is not None and (D[b] is None or D[b]>D[a]+k):
                    D[b]=D[a]+k
                    parent[b]=i
                    mod=True
            if not mod:return D,parent
        raise AssertionError('ciclo negativo')
    def resolver(self,s,t,M):
        while M:
            _,P=self.caminos(s)
            x=t
            while x!=s:
                i=P[x]
                assert i is not None and self.arcos[i][2]>0
                self.arcos[i][2]-=1
                self.arcos[i^1][2]+=1
                x=self.arcos[i][0]
            M-=1
        return self.caminos()[0]
    def flujo(self,i):
        return self.arcos[i^1][2]


def comprobar(A,B,matriz):
    v=A[:]
    for t in zip(*matriz):
        v=[x+y for x,y in zip(v,t)]
        assert v[0]==0 and all(y-x in (0,1) for x,y in zip(v,v[1:]))
    assert v==B


def suavizar(A,B,Z):
    while True:
        cambios=0
        for r in range(1,len(Z)):
            u,v=Z[r-1],Z[r]
            sig=A[r]-A[r-1]
            for a,(i,j) in enumerate(zip(u,v)):
                if i!=j:
                    if i!=sig:
                        u[a],v[a]=v[a],u[a]
                        cambios+=1
                    sig=1-sig
        if not cambios:break
    comprobar(A,B,Z)


def prueba(A,B,m,c):
    n=len(A)
    h=len(c)-1
    d=[b-a for a,b in zip(A,B)]
    assert sum(c)==m*n and sum(k*v for k,v in enumerate(c))==sum(d)
    W=conteo(d,m,h)
    assert min(c[1:-1])>=W and factible(d,m,c)
    s,t=n+h,n+h+1
    G=Red(t+1)
    arcos={}
    exceso=[]
    u=[2*(2*m*a*a+a) for a in range(1,m+1)]
    for r,y in enumerate(d):
        G.arco(s,r,y,0)
        for a in range(m):
            for k in range(h):
                arcos[r,a,k]=G.arco(r,n+k,1,u[a])
    for k in range(h):
        G.arco(n+k,t,sum(c[k+1:]),0)
        if k<h-1:exceso.append(G.arco(n+k,n+k+1,sum(d)+1,-1))
    pot=G.resolver(s,t,sum(d))
    assert all(G.flujo(i)==0 for i in exceso)
    delta=[pot[n+k]-pot[n+k+1] for k in range(h-1)]
    assert min(delta)>=1
    grupos={}
    for a in range(m):
        for k in range(h):
            precio=u[a]-pot[n+k]
            grupos.setdefault(precio,[]).append((a,k))
    for k,bajo in enumerate(delta):
        if bajo==1:
            vistos=set()
            for a in range(m):
                precio=u[a]-pot[n+k]
                for par in grupos[precio]+grupos[precio+1]:
                    if par[0]!=a:
                        assert par[1] not in vistos
                        vistos.add(par[1])
            assert len(vistos)<=h-2
    fin=[[0]*m for _ in d]
    l=0
    for precio,E in sorted(grupos.items()):
        z=len(E)
        assert len(set(a for a,k in E))==z
        V=[x+min(y,l) for x,y in zip(A,d)]
        U=[x+min(y,l+z) for x,y in zip(A,d)]
        Z=[[G.flujo(arcos[r,a,k]) for a,k in E] for r in range(n)]
        cargas=list(map(sum,zip(*Z)))
        for fila,x,y in zip(Z,V,U):
            assert sum(fila)==y-x
        suavizar(V,U,Z)
        assert cargas==list(map(sum,zip(*Z)))
        for r,fila in enumerate(Z):
            for (a,k),v in zip(E,fila):
                assert not v or fin[r][a]==k
                fin[r][a]+=v
        l+=z
    comprobar(A,B,fin)
    assert Counter(x for row in fin for x in row)==Counter(dict(enumerate(c)))
    return sum(len(E)>1 for E in grupos.values()),min(delta),W


def ejemplo(m,h,repetir):
    d=list(range(m*h+1))
    if repetir:d+=list(range(m*h,-1,-1))
    A=list(accumulate([0]+[int(x>y) for x,y in zip(d,d[1:])]))
    B=[x+y for x,y in zip(A,d)]
    w=conteo(d,m,h)
    z,j=divmod(m*len(d)-w*(h-1),2)
    assert not j
    return A,B,[z]+[w]*(h-1)+[z]


if __name__=='__main__':
    assert __debug__
    for m,h in [(3,3),(4,3),(4,4),(5,5),(5,7),(6,4),(4,6)]:
        for repetir in (False,True):
            A,B,c=ejemplo(m,h,repetir)
            grupos,gap,W=prueba(A,B,m,c)
            print('m',m,'H',h,'n',len(A),'empates',grupos,'brecha',gap,'W',W)
