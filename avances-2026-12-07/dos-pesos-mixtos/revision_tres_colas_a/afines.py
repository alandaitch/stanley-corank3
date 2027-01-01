"""Rondas y torres del caso de tres colas. Familias sobre AG(2,q)."""
from collections import Counter
from itertools import product
from bisect import bisect_left
from math import isqrt,comb
from random import Random

def lower(R,i):
    return sum(c*max(0,h-i-1) for h,c in R.items())

def wall(F,T,start,k):
    # Reconstrucción de todos los pisos de la torre, con ceros y defectos.
    words=[]
    for h,c in F.items():
        for _ in range(c):
            words.extend(range(h))
    available=Counter(words)
    stream=[]
    for j in range(max(F)-1,1,-1):
        curr=available[j]
        if j<=start+1:
            run=curr
        else:
            run=max(0,min(curr,(T[j]-len(stream)+j)//(j+1)))
        for _ in range(run):
            for z in range(j,-1,-1):
                stream.append(z)
                available[z]-=1
        stream.extend([j]*(curr-run))
        available[j]=0
    for _ in range(available[1]):
        stream.extend((1,0))
        available[0]-=1
    stream.extend([0]*available[0])
    assert sorted(stream)==sorted(words) and stream[-1]==0
    for i,v in enumerate(stream,1):
        if i<=k:
            h=1+sum(t>=i for t in T)
            assert v<=h
            if v and stream[i-1]==stream[i]:
                assert h==v
        else:
            # Durante un descenso completo pueden quedar fichas sobre k.
            pass
        if v:
            assert stream[i]>=v-1
    return any(x==y and x>0 for x,y in zip(stream,stream[1:]))

def verify(K,A,P,S,Y,out):
    n=K*K
    k=n-K
    E=comb(n,2)-comb(K,2)-sum(c*(comb(h,2)-1) for F in [P,S,Y] for h,c in F.items() if h>1)
    s=max(0,max(S)-2)
    t=max(0,max(P)-2)
    u=max(Y)-2
    I=range(1,K)
    U=[lower(P,i) for i in range(K+1)]
    V=[lower(S,i) for i in range(K+1)]
    L=[lower(Y,i) for i in range(K+1)]
    D=[x+y for x,y in zip(V,L)]
    R=[x+y for x,y in zip(D,U)]
    assert E+2*R[1]+sum(R[2:])==K*k+comb(k,2)
    b=max([i for i in I if D[i]>=k]+[0])
    fail=[i for i in I if i>b and V[i]>0 and
          L[i]<(i+1)*min(V[i]-V[i+1]-1,(L[i+1]+i+1)//(i+2))]
    if b<4 or not fail:return
    out['aplicables']+=1
    e=next(i for i in I if L[i]-L[i+1]<=i)
    h=[L[e]+e-i if i<e else v for i,v in enumerate(L)]
    a=max([i for i in I if D[i]-h[i]>=k]+[0])
    assert 0<=a<=b<e<=min(fail)
    assert k>=s+u+max(t,e) and h[1]<=k-2*e-1
    w=K-max(s,t)-2
    slots=list(range(1,k))+[k]*K
    la,mu,nu=([0]*(K+1) for _ in range(3))
    for i in I:
        la[i]=min(k,D[i]-h[i])
        if i>a:mu[i],nu[i]=U[i],h[i]
    pending=[c[i] for c in (la,mu,nu) for i in I if i>a and c[i]]
    hall=pending+[k]*(a+1)+[k-max(0,i-w) for i in range(a+1)]+[h[a+1]+1]*(a+1)
    # Emparejar en orden inverso comprueba todas las cotas de umbral.
    assert len(hall)<=len(slots)
    assert all(x<=y for x,y in zip(sorted(hall,reverse=True),reversed(slots)))
    def charge(d):
        if not d:return 0
        x=slots.pop(bisect_left(slots,d))
        return x-d
    C=sum(charge(d) for d in pending)
    if a==0:
        out['a_cero']+=1
        for c in (la,mu,nu):charge(c[1])
        r=l=0
    else:
        for _ in range(a+1):assert slots.pop()==k
        F=slots[::-1][:a+1]
        assert all(F[i]>=k-max(0,i-w) for i in range(a+1))
        r=0
        for i in range(1,a+1):
            ask=R[i]-k-h[i]
            mu[i]=min(ask,F[i])
            if ask>F[i]:
                assert i==r+1
                r=i
        if r:del slots[-r-1:]
        for i in range(r+1,a+1):
            C+=charge(mu[i])
            if i==1:charge(mu[i])
        G=slots[::-1][:a+1]
        assert G[-1]>h[a+1]
        l=max([i for i in range(1,a+1) if R[i]-k-mu[i]>G[i]]+[0])
        assert l<=r
        if l:del slots[-l-1:]
        for i in range(1,l+1):nu[i]=min(k,G[l]+l-i)
        for i in range(l+1,a+1):
            nu[i]=R[i]-k-mu[i]
            C+=charge(nu[i])
            if i==1:charge(nu[i])
    out['a_positivo']+=int(a>0)
    out['r_positivo']+=int(r>0)
    out['l_positivo']+=int(l>0)
    out['l_menor_r']+=int(0<l<r)
    out['r_menor_a']+=int(0<r<a)
    out['defectos_q']+=int(wall(S,la,a,k))
    out['defectos_p']+=int(wall(P,mu,r,k))
    def ok(c):
        return all((x==k or not y or x>y) for x,y in zip(c[1:],c[2:]))
    assert all(map(ok,(la,mu,nu)))
    reserve=[sum(x[i]>0 for i in range(y+1,K)) for x,y in [(la,a),(mu,r),(nu,l)]]
    tail=[R[i]-la[i]-mu[i]-nu[i] for i in I]
    assert all(z>0 for z in tail[:l]) and not any(tail[l:])
    if not l:return
    H=sum(reserve)
    X,Z,J=reserve
    assert X==s-a and Z<=max(t,a)-r and J==u-l
    assert C<=X*Z+X*J+Z*J
    used=[x[i] for x,y in [(la,a),(mu,r),(nu,l)] for i in I if i>y and x[i]]
    for v,q in Counter(used).items():
        assert q<=3
    queue=0
    total=0
    for v,m in sorted(Counter(used).items()):
        # Para esta lista el coste mínimo se obtiene esperando turno en orden.
        for _ in range(m):
            queue=max(queue+1,v)
            total+=min(k,queue)-v
    assert total==C
    T=2+isqrt(a*E-1)
    W=l*H+comb(l,2)
    delta=max(0,(C+T+W-E+1)//2)
    assert not delta   # En esta familia concreta no se necesita rebaja.
    tail=tail[:l]
    assert tail[0]<a*(D[1]-D[2])
    while tail:
        assert all(x>y for x,y in zip(tail,tail[1:])) and tail[-1]>0
        v=len(tail)
        assert len(slots)>v
        floor=slots[-v-1]
        offer=[min(k,floor+v-i-1) for i in range(v)]
        pay=list(map(min,offer,tail))
        assert ok([0]+pay)
        cut=sum(x>=y for x,y in zip(tail,offer))
        if cut:del slots[-cut-1:]
        if not cut:charge(pay[0])
        for p in pay[cut:]:charge(p)
        tail=[x-y for x,y in zip(tail,pay)]
        while tail and tail[-1]==0:tail.pop()
        out['rondas']+=1

def main():
    rng=Random(6132)
    for q in [11,13,17,19,23,29,31,37,41]:
        out=Counter()
        for case in range(178):
            A=q-rng.randrange(min(4,q-8))
            np=rng.randint(1,q)
            nq=rng.randint(2,q)
            p=[A]+[rng.randint(A-2,A) for _ in range(np-1)]
            S=[rng.randint(A-1,A) for _ in range(nq)]
            P=Counter(p[1:])
            P[1]=q*q-sum(p)
            S=Counter(S+[1]*(q*q-sum(S)))
            # Si el rayo máximo no se aparta como final, sigue siendo secundaria.
            Y=Counter([q]+([A] if A<q else []))
            width=rng.randint(7,A-2)
            for j in range(rng.randint(q,q*(q-2)-1)):
                Y[rng.randint(max(3,width-3),width)]+=1
            verify(q,A,P,S,Y,out)
        for count in range(4,19):
            verify(q,q,Counter({q:q-1}),Counter({q:q}),
                   Counter([q]+[q//2]*count),out)
        print(q,sorted(out.items()))
    out=Counter()
    for q in (47,59,67,79,97):
        for count in range(8,20):
            verify(q,q,Counter({q:q-1}),Counter({q:q}),
                   Counter([q]+[q//2]*count),out)
    print('especial',sorted(out.items()))
main()
