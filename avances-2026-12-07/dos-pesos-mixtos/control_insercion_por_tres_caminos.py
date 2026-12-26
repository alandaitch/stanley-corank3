"""Ensayos de crecimiento sobre particiones de triángulos."""
from collections import Counter
from functools import lru_cache
from itertools import product
from random import Random

E = range(3)
cero = (0,0,0)


def mas(t,i,v):
    return tuple(x+(v if j==i else 0) for j,x in enumerate(t))


def ternas(n):
    for i in range(n+1):
        for j in range(n-i+1):
            yield i,j,n-i-j


def limites(C):
    b,M,d=C
    return tuple(x+M-y for x,y in zip(b,d))


def dentro(C,x,abierto=False):
    return all(l<=w<u if abierto else l<=w<=u for l,w,u in zip(C[0],x,limites(C)))


@lru_cache(None)
def vertices(C):
    b,M,d=C
    p=limites(C)
    n=sum(b)+M
    V=set()
    for i in E:
        j,k=(i+1)%3,(i+2)%3
        for r,s in product((b[j],p[j]),(b[k],p[k])):
            x=[0]*3
            x[i],x[j],x[k]=n-r-s,r,s
            if dentro(C,x):
                V.add(tuple(x))
    return tuple(sorted(V))


def puntos(P,n):
    V={x for x in ternas(n) if not min(x)}
    for C in P:V.update(vertices(C))
    return sorted(V)


def perfil(P):
    f=Counter()
    for _,M,d in P:
        f[M]+=1
        for j in d:
            if j:f[j]-=1
    return f


def verificar(P,n):
    V=puntos(P,n)
    for C in P:
        b,M,d=C
        assert min(b)>=0 and sum(b)+M==n and 0<=min(d)<=max(d)<M
        assert sum(d)-min(d)<=M
        p=limites(C)
        for x in V:
            if x not in vertices(C) and dentro(C,x):
                assert all(x[i]<p[i] for i in E)
    for m in (n-1,n-2):
        for x in ternas(m):
            assert sum(dentro(C,x,True) for C in P)==1


class Caminos:
    def __init__(self,P,n):
        self.P=P
        self.n=n
        self.V=puntos(P,n)
        self.vec={}
        for i in E:
            for v in self.V:
                if not v[i]:continue
                lista=[]
                for C in P:
                    if not dentro(C,v):continue
                    b,M,d=C
                    if not d[i] and limites(C)[i]==v[i]:
                        for u in self.V:
                            if b[i]==u[i] and dentro(C,u):
                                lista.append((u,C))
                    for k in E:
                        if k==i or b[k]!=v[k]:continue
                        for u in self.V:
                            if u[i]<v[i] and u[k]==v[k] and dentro(C,u):
                                lista.append((u,None))
                self.vec[i,v]=lista

    def leg(self,i,v):
        if v[i]==0:
            yield ()
            return
        for u,C in self.vec[i,v]:
            for rest in self.leg(i,u):
                yield ((v,u,C),)+rest

    def inicio(self,i,B):
        b,M,d=B
        if not b[i]:
            yield ()
        elif not M:
            yield from self.leg(i,b)
        else:
            for x in self.V:
                if x[i]==b[i] and dentro(B,x):
                    yield from self.leg(i,x)

    def elegir(self):
        for B in self.P+[(v,0,cero) for v in self.V]:
            for caminos in product(*(self.inicio(i,B) for i in E)):
                yield B,caminos


def aplicar(P,B,caminos,a):
    b,M,d=B
    visitados={B}
    Q=[(b,M+a,d)]
    pesos=[M] if M else []
    for i,L in enumerate(caminos):
        for v,u,C in L:
            s=v[i]-u[i]
            pesos.append(s)
            if C:
                assert C not in visitados
                visitados.add(C)
                Q.append((C[0],s+a,mas(C[2],i,a)))
            else:
                k=next(m for m in E if u[m]==v[m])
                Q.append((mas(v,i,-s),s+a,mas(mas(cero,i,a),k,s)))
    for C in P:
        if C in visitados:continue
        V=vertices(C)
        m=len(V)
        x=tuple(map(sum,zip(*V)))
        bajas=[j for j in E if x[j]<m*b[j]]
        if not bajas:
            h=next(j for j in E if x[j]>m*limites(B)[j])
        elif len(bajas)==2:
            h=next(j for j in E if j not in bajas)
        else:
            i=bajas[0]
            j,k=(i+1)%3,(i+2)%3
            v,u,D=next(t for t in caminos[i] if m*t[1][i]<=x[i]<=m*t[0][i])
            assert x[j]*(v[i]-u[i]) != v[j]*(x[i]-m*u[i])+u[j]*(m*v[i]-x[i])
            h=j if x[j]*(v[i]-u[i])>v[j]*(x[i]-m*u[i])+u[j]*(m*v[i]-x[i]) else k
        Q.append((mas(C[0],h,a),C[1],C[2]))
    return Q,pesos


def comprobar(P,n,B,W,a):
    Q,pesos=aplicar(P,B,W,a)
    assert sum(pesos)==n
    f=perfil(P)
    f[a]+=1-len(pesos)
    for g in pesos:
        f[g]-=1
        f[g+a]+=1
    assert f==perfil(Q)
    verificar(Q,n+a)
    return Q


def ensayar():
    r=Random(83)
    total=Counter()
    for n in range(2,7):
        P=[(cero,n,cero)]
        for B,W in Caminos(P,n).elegir():
            comprobar(P,n,B,W,2)
            total["iniciales"]+=1
    for _ in range(180):
        n=r.randint(2,6)
        P=[(cero,n,cero)]
        for j in range(4):
            t=Caminos(P,n)
            opciones=[]
            for k,op in enumerate(t.elegir()):
                if k<5:
                    opciones.append(op)
                elif (z:=r.randrange(k+1))<5:
                    opciones[z]=op
                if k>=3000:break
            assert opciones
            a=r.randrange(1,5)
            for B,W in opciones:
                Q=comprobar(P,n,B,W,a)
                total["pruebas"]+=1
                total["piezas centrales"]+=int(B[1]>0)
                total["por pieza"]+=sum(C is not None for L in W for v,u,C in L)
                total["tres caminos"]+=int(all(W))
            P=Q
            n+=a
    print(sorted(total.items()))


if __name__=='__main__':
    ensayar()


def fano():
    A=[1,2,1,2,2,1,3]
    L=[(0,1,2),(0,3,4),(1,3,5),(2,4,5),(0,5,6),(1,4,6),(2,3,6)]
    P=[(cero,4,cero)]
    x=(3,2,4)
    acciones=[
        (((0,0,4),0,cero),((),(),(((0,0,4),(0,1,3),None),
            ((0,1,3),(0,2,2),None),((0,2,2),(0,4,0),None)))),
        (((0,0,4),2,cero),((),(),(((2,0,4),(3,0,3),None),
            ((3,0,3),(6,0,0),None)))),
        (((0,0,4),4,cero),((),(),(((2,2,4),(2,3,3),None),
            ((2,3,3),(2,6,0),None)))),
        ((x,0,cero),(((x,(0,5,4),None),),((x,(5,0,4),None),),
            ((x,(3,6,0),((3,2,0),4,cero)),)))]
    for h,(B,W) in enumerate(acciones,3):
        n=sum(A[:h])
        assert (B,W) in Caminos(P,n).elegir()
        P=comprobar(P,n,B,W,A[h])
        g=[sum(A[i] for i in t if i<h) for t in L if h in t]
        assert sorted(g)==sorted(aplicar_pesos(B,W))
        print("Fano", h, "grupos", sorted(g), "piezas", len(P))
    f=Counter(sum(A[i] for i in t) for t in L)
    for a in A:f[a]-=2
    assert f==perfil(P)
    V=[x for x in puntos(P,sum(A)) if min(x)>0]
    H=[sum(any(all(i<j for i,j in zip(u,v)) for v in V) for u in ternas(g))
       for g in range(sum(A)-2)]
    print("Fano", len(V), H)


def aplicar_pesos(B,W):
    return ([B[1]] if B[1] else [])+[x[i]-y[i] for i,ruta in enumerate(W)
                                      for x,y,C in ruta]


if __name__=='__main__':
    fano()
