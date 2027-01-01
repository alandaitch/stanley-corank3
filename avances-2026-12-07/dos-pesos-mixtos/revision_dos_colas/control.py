"""Control por geometrías proyectivas y tres perfiles sintéticos."""
from collections import Counter
from math import comb,isqrt
from pathlib import Path
from random import Random
import runpy

base=Path(__file__).resolve().parents[1]
orig=base/'revision_prefijos_dobles'
if not orig.is_dir():
    orig=base.parent/'rev_prefijos_dobles'/'revision_prefijos_dobles'
previo=runpy.run_path(str(orig/'control.py'))


def torre(n,k,F,tag,completos):
    C=Counter(i for h in F for i in range(h))
    sobrantes=C.copy()
    cuenta=tag+[0]*n
    A=[]
    for j in range(max(C),1,-1):
        while sobrantes[j] and (j-1<=completos or len(A)<cuenta[j-1]):
            A.extend(range(j,-1,-1))
            for h in range(j+1):
                sobrantes[h]-=1
        A.extend([j]*sobrantes[j])
        sobrantes[j]=0
    A.extend([1,0]*sobrantes[1]+[0]*(sobrantes[0]-sobrantes[1]))
    assert Counter(A)==C
    altura=[n-j-1-x for j,x in enumerate(A)]
    assert min(altura)>=0
    for j,(x,y) in enumerate(zip(altura,altura[1:]+[0])):
        assert x>=y
        if x>y and x+j<n-1:
            assert j<k and n-1-j-x==1+sum(u>j for u in tag)
    return A


def pilas(n,k,P,S,L,b,r,marcas,ajustar):
    a,q=torre(n,k,P,L[1],r),torre(n,k,S,L[0],b)
    orden=[0]+[None]*(n-1-sum(len(l)+1 for l in L))+list(range(2,len(L)))+[1]
    perfil=Counter()
    vivos=list(map(len,L))
    ultimos=set()
    porfin=ajustar
    for j in range(1,k+1):
        assert all(x is None for x in orden[1:1+marcas[j]])
        z=min(porfin,marcas[j]//2)
        porfin-=z
        v=[1+vivos[x] if x is not None else 1 for x in orden]
        v[1:2*z+1]=[2]*z
        assert len(v)>1 and sum(v)==n-j
        assert v[0]>=q[j-1] and v[-1]>=a[j-1]
        perfil.update(v)
        cortes=set()
        t=0
        for x in v[:-1]:
            t+=x
            cortes.add(t)
        if j>1:
            assert all(x in ultimos or x+1 in ultimos for x in cortes)
        ultimos=cortes
        if j==k:
            break
        bajas=[u for u,x in enumerate(orden) if x is not None and L[x][vivos[x]-1]==j]
        if not bajas:
            orden.remove(None)
        for pos in reversed(bajas):
            x=orden[pos]
            vivos[x]-=1
            if vivos[x]==0:
                orden[pos]=None
            if pos!=bajas[-1]:
                orden.insert(pos+1,None)
    assert not porfin
    return perfil


def correr(ej,cuenta):
    if not ej:return
    n,K,sec,A,d,P,S=ej
    k=n-K
    J=sec[0]-2
    def U(i,F):
        return sum(max(0,h-i-1) for h in F)
    R=[0]+[U(i,sec) for i in range(1,J+2)]
    D=[R[i]-U(i,P) for i in range(J+2)]
    Y=[D[i]-U(i,S) for i in range(J+2)]
    b=max(i for i in range(J+2) if i==0 or D[i]>=k)
    s=max(P+S)-2
    if not 2<=b<s:return
    for i in range(b+1,J+1):
        c=sum(h>i+1 for h in S)
        if c and Y[i]<(i+1)*min(c-1,(Y[i+1]+i+1)//(i+2)):return
    F=list(range(1,k))+[k]*(K-1-b)
    cola0=[x for x in D[b+1:] if x]
    cola1=[U(i,P) for i in range(b+1,J+1) if U(i,P)]
    X,Z=len(cola0),len(cola1)
    C=0
    marcas=[0]*(k+1)
    for t in sorted(cola0+cola1):
        f=min(u for u in F if u>=t)
        F.remove(f)
        C+=f-t
        for j in range(t+1,f+1):
            marcas[j]+=1
    assert C<=X*Z and all(u!=k for u in cola0+cola1)
    assert all(F[-1-i]>=min(k,n-s-2-i) for i in range(b+1))
    B=D[1]-D[2]
    W=b*(X+Z)+comb(b,2)
    delta=max(0,(isqrt(k+b*B)+W+C-len(sec)+1)//2)
    assert 5*delta<=B
    assert not delta or 2*delta<=C-X-Z
    resto=[r-k for r in R[1:b+1]]
    resto[0]-=delta
    L=[[k]*b+cola0]
    while any(resto):
        while not resto[-1]:
            resto.pop()
        p=len(resto)
        assert all(v>w for v,w in zip(resto,resto[1:]))
        assert len(F)>p
        f=F[::-1][:p+1]
        u=f if len(L)==1 else [min(k,f[p]+p-i) for i in range(p+1)]
        v=[min(x,y) for x,y in zip(resto,u[1:])]
        r=next((i for i,(x,y) in enumerate(zip(v,u[1:])) if x<y),p)
        if r:
            del F[-r-1:]
        for j in range(r,p):
            for _ in range(2 if j==0 else 1):
                F.remove(min(x for x in F if x>=v[j]))
        if len(L)==1:
            especial=r
            L.append(v+cola1)
        else:
            L.append(v)
        resto=[a-z for a,z in zip(resto,v)]
    for u in L:
        assert all(x>y or x==y==k for x,y in zip(u,u[1:]))
    perfil=pilas(n,k,P,S,L,b,especial,marcas,delta)
    assert perfil==Counter(x for h in sec for x in range(1,h))
    cuenta['casos']+=1
    if C:cuenta['con espera']+=1
    if D[2]<k or (max(P)>b+2):cuenta['nuevos por P']+=1
    if delta:print('Perfil adicional',K,k,b,X,Z,C,delta)


def main():
    rnd=Random(4551)
    for p in [5,7,11,13]:
        U,T=previo['geometria'](p)
        cuenta=Counter()
        for _ in range(1200):
            Q=set(rnd.sample(U,rnd.randint(p+2,len(U))))
            correr(previo['datos'](Q,T),cuenta)
        print(p,dict(sorted(cuenta.items())))
    for K,k,b,q in [(80,681,8,6215),(80,820,10,5982),(100,1050,10,9785)]:
        E=(K-1)**2+1
        B=[K,K]+[b+2]*q+[2]*(E-q-2)
        assert sum(comb(h,2) for h in B)==K*k+comb(k,2)
        n=K+k
        P=[K]+[1]*(k-K)
        correr((n,K,B,K,0,P,[1]*n),Counter())


if __name__=='__main__':
    assert __debug__
    main()
