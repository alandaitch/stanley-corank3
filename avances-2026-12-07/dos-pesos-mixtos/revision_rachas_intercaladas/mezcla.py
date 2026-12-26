"""Dos planos de Fano sin ternas mixtas. Construcción y comparación de series."""
from collections import Counter
from functools import lru_cache
from itertools import combinations,permutations

F=('014','023','056','125','136','246','345')

def grupos(a,i):
    R=[tuple(a[int(t)] for t in L if int(t)<i) for L in F if str(i) in L]
    return sorted(g for g in R if g)

def crece(A,B,g):
    return all(any(x<=u and v<=q+g for u,v in B[:-1]) for x,q in A[:-1])


@lru_cache(None)
def racha(a,r,s):
    def elegir(i,antes,libre):
        if i==s:return ()
        g=a[i-1]
        L=[sum(G) for G in grupos(a,i)]
        for p in [None]+([x for x,q in antes[:-1] if x==q] if libre else []):
            for z in permutations(L+([g] if p else [])):
                b=[]
                x=q=0
                for h in z:
                    v=x+h
                    u=p if p and v==p+g else v
                    if u<=x or v<=q:break
                    b.append((u,v))
                    x,q=u,v
                if len(b)!=len(z) or x!=sum(a[:i]) or q!=x:continue
                if i>r and not crece(antes,b,g):continue
                resto=elegir(i+1,b,libre and p is None)
                if resto is not None:return (tuple(b),)+resto
        return None
    R=elegir(r,(),True)
    assert R is not None
    return R

def unir(letras,pesos,orden):
    A=[tuple(p for l,p in zip(letras,pesos) if l==c) for c in (0,1)]
    local={}
    for c,a in enumerate(A):
        J=[i for i,l in enumerate(letras) if l==c]
        r=3
        while r<7:
            s=r+1
            while s<7 and J[s]==J[s-1]+1:s+=1
            for i,V in enumerate(racha(a,r,s),r):
                local[J[i],c]=V
            r=s
    def detalle(i,c,j):
        if (i,c) in local:return local[i,c]
        L=list(A[c][:j])
        if (i+1,c) in local:
            # Prepare las sueltas en el orden de los rayos siguientes.
            z=list(A[c][:j+int(letras[i]==c)])
            p=0
            L=[]
            for x,q in local[i+1,c]:
                assert x==q
                G=next(G for G in grupos(A[c],j+int(letras[i]==c)) if sum(G)==x-p and all(w in z for w in G))
                for w in G:
                    z.remove(w)
                    if letras[i]!=c or w!=pesos[i]: L.append(w)
                p=x
            assert not z
        return tuple((sum(L[:k]),)*2 for k in range(1,len(L)+1))
    anterior=[]
    P=Counter({0:1})
    heredadas=0
    n=sum(pesos)
    for i in range(1,len(letras)):
        B=[]
        M=0
        for c in orden:
            j=letras[:i].count(c)
            V=detalle(i,c,j)
            B.extend((M+x,M+q) for x,q in V)
            M+=sum(A[c][:j])
        assert B[-1]==(M,M)
        assert M==sum(pesos[:i])
        g=pesos[i-1]
        assert crece(anterior,B,g)
        x=q=0
        S=Counter({0:1})
        for u,v in B:
            assert u>x and v>q and u<=v
            S[M-v+x]-=1
            if u<M:S[M-v+u]+=1
            if v>u:
                heredadas+=1
                assert (u,v-g) in anterior[:-1]
            x,q=u,v
        for d,m in S.items():
            P[n-M-pesos[i]+d]+=m
            P[n-M+d]-=m
        anterior=B
    P[0]-=1
    H=Counter({0:1})
    for w in pesos:H[n-w]+=len(pesos)-2-3
    for c in orden:
        for L in F:H[n-sum(A[c][int(i)] for i in L)]-=1
    for w in A[0]:
        for z in A[1]:H[n-w-z]-=1
    H[n]=-sum(H.values())
    assert H==P
    return heredadas

if __name__=='__main__':
    total=Counter()
    for J in combinations(range(14),7):
        L=tuple(int(i in J) for i in range(14))
        for O in ((0,1),(1,0)):
            total[unir(L,tuple(range(4,18)),O)]+=1
    print('Intercalaciones',sorted(total.items()))
