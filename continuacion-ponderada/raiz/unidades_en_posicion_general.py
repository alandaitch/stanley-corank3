"""Crecimiento de la demanda firmada y cobro de sus perfiles en extensiones libres."""
from collections import Counter
from itertools import combinations
from math import comb
from random import Random
from tablero_rayos import allocate
from una_clase_doble import finish

def data(lines,weights):
    degree=Counter(p for L in lines for p in L)
    masses=sorted((sum(weights[p] for p in L) for L in lines),reverse=True)
    K=masses[0];J=masses[1]-2;k=sum(weights)-K
    R=[sum(max(0,v-i-1) for v in masses[1:])-
       sum((degree[p]-1)*max(0,w-i-1) for p,w in enumerate(weights)) for i in range(1,J+1)]
    reserve=len(lines)-1-sum(degree[p]-1 for p,w in enumerate(weights) if w>=2)
    return K,J,k,R,reserve

def extend(lines,weights,r):
    n=len(weights)
    lines=list(lines)+[frozenset((p,q)) for q in range(n,n+r) for p in range(q)]
    return lines,weights+[1]*r

def certificate(lines,weights,stats):
    K,J,k0,R0,res0=data(lines,weights)
    M=max(weights);t=len(weights);counts=Counter(weights)
    h=[sum(w>i for w in weights) for i in range(1,J+1)]
    beta=[x-y for x,y in zip(R0,R0[1:]+[0])]
    if any(counts[i]==0 and beta[i-2]<h[i-1] for i in range(2,min(M,J)+1)):return
    # Se prueban incluso umbrales mucho menores que la cota teórica uniforme.
    for r in (1,3,8):
        ll,ww=extend(lines,weights,r)
        assert data(ll,ww)==(K,J,k0+r,[v+r*s for v,s in zip(R0,h)],res0+counts[1]*r+comb(r,2))
    d=[v-s*k0 for v,s in zip(R0,h)]
    C=(J+1)*(t+3)
    r=max(0,J+1-k0,(t+1)*C+max(map(abs,d),default=0)+1-k0)
    for i in range(2,min(M,J+1)+1):
        needed=h[i-1] if i<=J else 0
        if counts[i]:r=max(r,(needed-beta[i-2]+counts[i]-1)//counts[i])
    while res0+counts[1]*r+comb(r,2)<(k0+r)//2+comb(J,2)+J-1:r+=1
    k=k0+r;R=[v+r*s for v,s in zip(R0,h)]
    st,_,_,chains=allocate([k]*K+list(range(k-1,0,-1)),R)
    assert st=='ok' and [sum(c[i] for c in chains if len(c)>i) for i in range(J)]==R
    stats['nucleos']+=1;stats['nucleos_con_hueco']+=int(any(not counts[i] for i in range(2,M)))
    stats['rondas']+=len(chains);stats['mayor_extension_controlada']=max(stats['mayor_extension_controlada'],r)

def main():
    rng=Random(126711);stats=Counter()
    for trial in range(260):
        n=rng.randint(5,16);m=rng.randint(2,min(n-1,7));long=[];used=set()
        for _ in range(2*n):
            L=sorted(rng.sample(range(n),rng.randint(3,min(7,n-1))))
            pairs=set(combinations(L,2))
            if not used&pairs:long.append(L);used|=pairs
        lines=finish(n,long)
        ws=(list(range(2,m+1))+[rng.randint(1,m) for _ in range(n-m+1)]
            if trial%2==0 else [rng.choice((1,1,3,4,7)) for _ in range(n)])
        rng.shuffle(ws);certificate(lines,ws,stats)
    lines=finish(4,[]);K,J,k,R,b=data(lines,[10]*4)
    assert R[0]-R[1]==-3
    print(dict(stats));print('Cuatro puntos de peso diez: beta_1 inicial y final = -3.')
if __name__=='__main__':main()
