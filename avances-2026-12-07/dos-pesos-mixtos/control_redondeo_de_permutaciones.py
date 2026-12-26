"""Comprimir intervalos y comprobar todos los prefijos."""
from collections import Counter
from fractions import Fraction as F
from itertools import accumulate, combinations_with_replacement, product


def sumas(x):
    return tuple(accumulate(x,initial=0))


def menores(x,y):
    return all(a<=b for a,b in zip(sumas(x),sumas(y)))


def mayoriza(y,x):
    assert len(x)==len(y) and sum(x)==sum(y)
    return menores(sorted(y),sorted(x))


def elegir(x,y,t,neg=False):
    if neg:return [-d for d in elegir([-a for a in x],[-b for b in y],t)]
    R=max(y)-min(y)
    assert mayoriza(y,x) and 0<=t<=R
    alpha=min(y)+t
    L=[(u,u,u,u) for u in sorted(y)]
    emit=[]
    for i,a in enumerate(x):
        j=next(j for j,m in enumerate(L) if m[0]>=a)
        q,lo,r,U=L.pop(j)
        if q==a:emit.append(U)
        else:
            assert j>0
            p,l,hi,u=L.pop(j-1)
            assert l<=p<a<q<=r and hi<=lo
            w=p+q-a
            beta=max(l,min(r,alpha))
            if w-u<r-beta:emit.append(U)
            else:emit.append(u);u=U
            assert l-beta<=w-u<r-beta
            L.insert(j-1,(w,l,r,u))
        assert all(A[2]<=B[1] for A,B in zip(L,L[1:]))
        assert mayoriza([m[0] for m in L],x[i+1:])
        E=sum(emit)-sum(x[:i+1])
        assert E==sum(m[0]-m[3] for m in L)
        assert -t<=E<=R-t and (t==R or E<R-t)
    assert sorted(emit)==sorted(y)
    return emit


def recortar(x,y):
    s=sorted(x)
    D=max(b-a for a,b in zip(sumas(s),sumas(sorted(y))))
    def tope(V):
        a=sorted(V,reverse=True)
        return max(F(u-D,j) for j,u in enumerate(sumas(a)) if j)
    U=tope(x)
    L=-tope([-v for v in x])
    z=[min(U,max(L,v)) for v in x]
    assert L<=U and mayoriza(y,z)
    return z,D


def formal():
    h=Counter()
    for k in range(1,6):
        for y in combinations_with_replacement(range(4),k):
            R=max(y)-min(y)
            for x in product(range(4),repeat=k):
                if sum(y)!=sum(x):continue
                z,D=recortar(x,y)
                dif=[a-b for a,b in zip(sumas(z),sumas(x))]
                l,u=-min(dif),max(dif)
                assert l+u<=D
                for t in set([0,R,F(R,2)]):
                    elegir(z,y,t)
                    h['redondeos']+=1
                if D==0:h['comparables']+=1
                h['listas']+=1
                for c in range(4):
                    if c<l:continue
                    g=max(c+u,R+l+u-1)
                    # g puede redondearse hacia arriba.
                    g=-(-g//1)
                    orden=elegir(z,y,min(R,c-l))
                    assert all(0<=c+a-b<=g for a,b in zip(sumas(orden),sumas(x)))
                    h['pasos']+=1
    print('Listas y prefijos',sorted(h.items()))


def cadenas(m):
    L=[]
    a=[j+1 for j in range(4*m) for _ in range(m)]
    usados=set()
    for j in range(m):
        p=[]
        for r in range(m):
            tipo=[(0,1),(2,3)] if r<j else [(0,3),(1,2)]
            for d,e in tipo:
                for i in range(m):
                    x=(4*r+d)*m+i
                    y=(4*r+e)*m+(i+j)%m
                    assert (x,y) not in usados
                    usados.add((x,y))
                    p.append(a[x]+a[y])
        assert len(p)*2==len(a) and sum(p)==sum(a)
        if j:assert mayoriza(p,L[-1]) and sorted(p)!=sorted(L[-1])
        L.append(p)
    g=2*(max(a)-min(a))-1
    tot=0
    for bits in product((0,1),repeat=m-1):
        W=L[0]
        for b,V in zip(bits,L[1:]):
            A=elegir(W,V,0,b)
            assert all(0<=(-1 if b else 1)*(x-y)<=g for x,y in zip(sumas(A),sumas(W)))
            W=A
        tot+=1
    print('Grupos',m,'pares',len(usados),'signos',tot)


if __name__=='__main__':
    assert __debug__
    formal()
    for j in range(2,7):cadenas(j)
