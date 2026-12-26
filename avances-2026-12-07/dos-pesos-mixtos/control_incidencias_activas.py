"""Órdenes de anticadenas y comparaciones de incidencia. Python 3.10+."""
from collections import Counter
from fractions import Fraction
from itertools import combinations, permutations, product

I=range(3)

def domina(p,b):
    return all(p[i]>b[i] for i in I)

def datos(P):
    # Cada forma se indica mediante los índices de sus sitios, o -1 para cero.
    h=len(P)
    def evalua(B):
        return tuple(0 if r<0 else P[r][i] for i,r in enumerate(B))
    def ausente(b):
        return not any(domina(p,b) for p in P)
    F={}
    for b0 in product(range(-1,h),repeat=3):
        b=evalua(b0)
        if ausente(b) and not any(a and ausente(b[:i]+(a-1,)+b[i+1:]) for i,a in enumerate(b)):
            F[b0]=b
    assert len(F)==2*h+1
    E={}
    A=set()
    for r,p in enumerate(P):
        for i in I:
            q=max((j for j,v in enumerate(P) if all(v[t]>p[t] for t in I if t!=i)),
                  key=lambda j:P[j][i],default=-1)
            C=tuple(q if k==i else r for k in I)
            c=evalua(C)
            E[r,i]=C
            menores=[B for B,b in F.items() if all(b[k]<=c[k] for k in I)]
            assert len(menores)==2
            lados=set()
            for B in menores:
                j,=[k for k in I if B[k]!=C[k]]
                assert i!=j and C[j]==r
                lados.add(j)
                A.add((r,i,j,B[j]))
            assert len(lados)==2
    return set(F),E,A

def cambios():
    cuenta=Counter()
    for h in range(1,5):
        orden=tuple(range(1,h+1))
        for Y,Z in product(permutations(orden),repeat=2):
            P=tuple(zip(orden,Y,Z))
            if any(domina(q,p) for p,q in combinations(P,2)):
                continue
            F,E,A=datos(P)
            cuenta['órdenes']+=1
            for l in I:
                perm=sorted(range(h),key=lambda r:P[r][l])
                for u,v in zip(perm,perm[1:]):
                    j,k=sorted(set(I)-{l},key=lambda r:P[u][r]-P[v][r],reverse=True)
                    if not(P[u][j]>P[v][j] and P[u][k]<P[v][k]):
                        continue
                    B=list(P)
                    for r,s in [(u,v),(v,u)]:
                        B[r]=P[r][:l]+(P[s][l],)+P[r][l+1:]
                    f,e,a=datos(B)
                    bloqueado=any(q[l]>P[v][l] and q[j]>P[v][j] and q[k]>P[u][k] for q in P)
                    if bloqueado:
                        assert F==f and E==e and A==a
                        cuenta['con bloqueador']+=1
                    else:
                        assert (v,k,l,u) in A and (u,j,l,v) in a
                        cuenta['sin bloqueador']+=1
    print(sorted(cuenta.items()))

def ejemplo(c):
    a=[513-2**(i+1) for i in range(6)]
    z=[a[(i+1)%3]+a[i+3] for i in I]
    n=sum(a)
    P=[tuple(z)]
    for i in I:
        j,k=(i+1)%3,(i+2)%3
        for p in [(z[i]+a[k],c-z[i],n-c-a[k]),(a[j],n-c-a[j]+a[3+j],c-a[3+j])]:
            P.append(p[-i:]+p[:-i])
    return P

def intervalo():
    P=ejemplo(1712)
    Q=ejemplo(1713)
    _,_,A=datos(P)
    assert len(A)==42
    lo,hi=-10**6,10**6
    hist=Counter()
    for r,i,j,b in A:
        def margen(S):
            return S[r][j]-(S[b][j] if b!=-1 else 0)
        v=margen(P)
        d=margen(Q)-v
        assert v>0
        hist[d]+=1
        if d>0: lo=max(lo,1712-Fraction(v,d))
        if d<0: hi=min(hi,1712-Fraction(v,d))
    print("Pendientes",sorted(hist.items()),"intervalo",lo,hi)
    assert (lo,hi)==(1511,1932)

if __name__=='__main__':
    cambios()
    intervalo()
