"""Control numérico de PREFIJOS_DOBLES. Python 3 sin dependencias."""
from collections import Counter
from math import comb
from bisect import bisect_left


def area(k,K):
    return k*K+comb(k,2)


def demandas(m):
    M=max(m)
    return [sum((h-1-i)*a for h,a in m.items() if h>=i+2)
            for i in range(1,M-1)]


def apto(k,K,m,R):
    M=max(m)
    E=sum(m.values())
    if not (M<=min(K,k+1) and E>=max(k+K-1,(K-1)*(M-1)+1)):
        return False
    assert area(k,K)==E+sum(R)+R[0]
    for i,d in enumerate(R,1):
        b=sum(a for h,a in m.items() if h>=i+2)
        if d-k>comb(b,2)-i*b:
            return False
    return True


def resolver(k,K,R,s,C):
    J=len(R)
    assert 1<=s<=J<=min(k-1,K-2)
    w=K-s-2
    r=max([0]+[i for i,d in enumerate(R[:s],1) if d>=2*k-i])
    v=K-r-2
    F=list(range(1,k))+[k]*K
    lam=[min(d,k if i<=s else k-max(0,i-v)) for i,d in enumerate(R,1)]
    for x in lam:
        j=bisect_left(F,x)
        assert F[j]==x
        F.pop(j)
    F.pop(bisect_left(F,lam[0]))
    cadenas=[lam]
    D=[d-x for d,x in zip(R,lam)]
    C['pagos']+=1
    C['r<s']+=int(r<s)
    C['s>r>0']+=int(s>r>0)
    C['especiales']+=int(any(x<k and d>x for x,d in zip(lam,R)))
    C['primera corta']+=int(lam[s-1]<k)
    while any(D):
        while D[-1]==0:
            D.pop()
        assert all(x>y for x,y in zip(D,D[1:]))
        p=len(D)
        assert len(F)>p
        f=F[-1:-p-2:-1]
        u=[min(k,f[p]+p-i) for i in range(p+1)]
        h=r if len(cadenas)==1 else 0
        if len(cadenas)==1:
            assert h<=p and all(x>=k-i for i,x in enumerate(u))
            assert all(f[i]>=k-max(0,i-w) for i in range(h+1))
        if h:
            assert f[0]-f[1]<=1
            for i in range(1,h):
                assert D[i-1]>=f[i]
            if D[h-1]<f[h]:
                C['pago especial parcial']+=1
            u[:h+1]=f[:h+1]
        x=[min(a,b) for a,b in zip(u[1:],D)]
        q=max([h]+[i for i,a in enumerate(x,1) if a==u[i]])
        assert h==q or all(x[i-1]==u[i] for i in range(h+1,q+1))
        if q:
            del F[-q-1:]
        for i in range(q,p):
            F.pop(bisect_left(F,x[i]))
            if i==0:
                F.pop(bisect_left(F,x[0]))
        cadenas.append(x)
        D=[a-b for a,b in zip(D,x)]
    for l in cadenas:
        assert all(1<=a<=k for a in l)
        assert all(a>b or a==b==k for a,b in zip(l,l[1:]))
    assert R==[sum(l[i] for l in cadenas if i<len(l)) for i in range(J)]
    pedidos=sorted([x for l in cadenas for x in [l[0]]+l],reverse=True)
    assert all(x<=min(k,k+K-1-i) for i,x in enumerate(pedidos))
    assert sum(F)+sum(pedidos)<=area(k,K)
    mu=(cadenas[1] if len(cadenas)>1 else [])+[0]*J
    for i,d in enumerate(R[:s],1):
        assert lam[i-1]==min(k,d)
        assert mu[i-1]>=min(max(0,d-k),k-max(0,i-w))
    return cadenas


def ventanas(k,K,cadenas,P,S,C):
    def torre(T):
        return [x for h in sorted(T,reverse=True) for x in reversed(range(h))]
    def piso(T,u):
        return sum(x>=u for x in T)
    A=torre(S)
    B=torre(P)
    assert min(len(A),len(B))>=k
    orden=[0]+list(range(2,len(cadenas)))+[1]
    bars=[len(cadenas[a])+1 for a in orden]
    bars[1:1]=[1]*(k+K-1-sum(bars))
    for j in range(1,k+1):
        C['pisos']+=1
        assert len(bars)>=2 and sum(bars)==k+K-j
        assert bars[0]>=A[j-1] and bars[-1]>=B[j-1]
        esperado=sorted(piso(l,j)+1 for l in cadenas if l[0]>=j)
        assert sorted(x for x in bars if x>1)==esperado
        cortes=set()
        h=0
        for x in bars[:-1]:
            h+=x
            cortes.add(h)
        if j>1:
            assert all(x in previo or x+1 in previo for x in cortes)
        previo=cortes
        if j==k:
            break
        vivos=iter(a for a in orden if cadenas[a][0]>=j)
        pierden=[i for i,w in enumerate(bars) if w>=2 and j in cadenas[next(vivos)]]
        if pierden:
            for i in reversed(pierden):
                bars[i]-=1
                if i!=pierden[-1]:
                    bars.insert(i+1,1)
        else:
            bars.remove(1)


def perfiles(h,b):
    if h==2:
        yield {2:b}
        return
    for a in range(b//comb(h,2)+1):
        for m in perfiles(h-1,b-a*comb(h,2)):
            if a:
                m[h]=a
            yield m


if __name__=='__main__':
    C=Counter()
    for K in range(3,8):
        for k in range(2,11):
            for m in perfiles(K,area(k,K)):
                if max(m)<3:
                    continue
                R=demandas(m)
                C['listas iniciales']+=1
                if not apto(k,K,m,R):
                    continue
                C['listas aptas']+=1
                for s in range(1,len(R)+1):
                    resolver(k,K,R,s,C)
    print('Perfiles numéricos K=3..7, k=2..10')
    for a in sorted(C):
        print(a,C[a])
    C=Counter()
    for m in range(3,43):
        k,K=m*m-2,m+1
        F={m+1:m*(m-1)-1,m:2*m,m-1:1}
        R=demandas(F)
        assert apto(k,K,F,R) and R[m-3]==2*k+2
        L=resolver(k,K,R,m-2,C)
        if m<=18:
            ventanas(k,K,L,[m]*(m-1)+[m-1],[m]*m,C)
    print('Perfiles proyectivos m=3..42, ventanas hasta m=18')
    for a in sorted(C):
        print(a,C[a])
