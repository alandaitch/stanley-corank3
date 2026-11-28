"""Explora presupuestos de ladrillos corregidos por las clases paralelas."""
from collections import Counter
from itertools import combinations
from math import comb
import random


def lineas(n,grandes):
    usados=set()
    for L in grandes:
        ps=set(combinations(sorted(L),2))
        assert ps.isdisjoint(usados);usados|=ps
    return list(map(frozenset,grandes))+[frozenset(ij) for ij in combinations(range(n),2) if ij not in usados]


def datos(base,a):
    n=sum(a); grados=[sum(p in L for L in base) for p in range(len(a))]
    pesos=sorted((sum(a[p] for p in L) for L in base),reverse=True)
    K,k=pesos[0],n-pesos[0]; J=pesos[1]-2
    b=len(base)-1-sum(g-1 for v,g in zip(a,grados) if v>=2)
    B=[b]+[sum(w>=j+2 for w in pesos[1:])-sum(g-1 for w,g in zip(a,grados) if w>=j+2) for j in range(1,J+1)]
    R=[sum(B[j:]) for j in range(J+1)]
    assert K*k+comb(k,2)==b+sum(R[1:])+(R[1] if J else 0)
    ok = J<k and b>=k//2+comb(J,2)+J-1 and min(B[1:] or [1])>=0
    for i in range(2,J+1):
        if R[i]==0 or R[i]==k:continue
        v=B[i-1]
        if v<1 or R[i]-k>v+(i+1)*comb(v,2):ok=False
    return ok,(K,k,J,B,R)


def verificar_cadenas(data):
    K,k,J,B,R=data
    rows=sorted([k]*K+list(range(1,k)),reverse=True)
    nu=R[1:]; c=[]
    while any(nu):
        p=len(nu)
        f=[min(k,rows[p]+p-i) for i in range(p+1)]
        q=0
        while q<p and nu[q]>=f[q+1]:q+=1
        chain=f[1:q+1]+[n for n in nu[q:] if n]
        assert all(x>y or x==y==k for x,y in zip(chain,chain[1:]))
        if q:del rows[:q+1]
        for i,n in enumerate(nu[q:],q):
            if n:
                for _ in range(1+(i==0)):
                    rows.remove(min(h for h in rows if h>=n))
        nu=[nu[i]-f[i+1] for i in range(q)];c.append(chain)
    assert all(sum(t[j-1] for t in c if len(t)>=j)==R[j] for j in range(1,J+1))
    return c


def ensayos():
    rng=random.Random(71845);stats=Counter();ejemplo=None
    for rep in range(3500):
        n=rng.randrange(10,34);gr=[]
        for _ in range(2*n):
            r=rng.choice((3,3,3,4,4,5))
            L=set(rng.sample(range(n),r))
            if all(len(L&Q)<=1 for Q in gr):gr.append(L)
        a=[1]*n
        for p in rng.sample(range(n),rng.randint(1,min(n-1,8))):a[p]=rng.randrange(2,8)
        L=lineas(n,gr);ok,inp=datos(L,a)
        stats['casos']+=1;stats['beta_negativa']+=int(min(inp[3][1:] or [1])<0)
        if not ok:continue
        verificar_cadenas(inp);stats['cubiertos']+=1
        if max(a)>2:stats['pesos_superiores_a_dos']+=1
        if min(inp[3][1:] or [1])==0:stats['cero_interior']+=1
        if max(a)>2 and len(set(a))>=4 and ejemplo is None:
            ejemplo=dict(n=n, largas=[sorted(l) for l in gr],pesos=a)
    print(dict(stats));print('ejemplo',ejemplo)


if __name__=='__main__':ensayos()
