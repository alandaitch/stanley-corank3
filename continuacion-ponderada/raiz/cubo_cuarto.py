"""Ensaya una cuarta excepción sobre un cubo homogéneo; compara todos los umbrales de pesos."""
from collections import Counter
from functools import cache
from itertools import accumulate,combinations,permutations
from random import Random

@cache
def palabra(singles,pairs):
    if not singles and not pairs:return ((),)
    out=[]
    if singles:out.extend((1,)+v for v in palabra(singles-1,pairs))
    if pairs:out.extend((2,)+v for v in palabra(singles,pairs-1))
    return tuple(out)
@cache
def lower_orders(groups):
    return tuple(set(tuple(accumulate(row))[:-1] for row in permutations(groups)))

def below(x,y):
    mask=0x4040404040
    return (mask+y-x)&mask==mask

@cache
def bridge(w0,w1,w2,b,a,e,ab,ac,bc,f0,f1,s0,s1,L):
    # w0 es q, w1=r, w2=s. Los indicadores a,e reservan los extremos superiores.
    # ab,ac,bc codifican los pesos de los tres grupos inferiores con especiales.
    # f0,f1 cuentan fondos absorbidos en ambas particiones.
    others=[ab,ac,bc]
    groups=[v for v in others if v]+[2*b]*s0+[b]*(L-f0-2*s0)
    for seq in palabra(L-f1-2*s1,s1):
        upper=tuple(accumulate((w1+a*b,*(x*b for x in seq))))
        for lower in lower_orders(tuple(sorted(groups))):
            if all(any(below(u,d) and below(d,u+w0) for d in lower) for u in upper):
                return True
    return False

def certify(weights,lines,L,orderstats):
    w=weights[:4];b=weights[4];K=max(0,(L-4)//2);n=L-2*K
    for p,q,r,s in permutations(range(4)):
        if orderstats[p]>orderstats[q]:continue
        if any({q,r,s}<=v for v in lines):continue
        kernel=set(range(4,4+L))
        def row(center,special):
            groups=[]
            for v in special:
                g=next((T for T in lines if v in T and center in T),{v})
                h=(g-{center})&(kernel|set(special))
                if not any(v in z for z in groups):groups.append(h)
            return groups
        high=row(q,(r,s));low=row(p,(q,r,s))
        a,e=(len(g&kernel) for g in high)
        f0=sum(len(g&kernel) for g in low);f1=a+e
        masses=[sum(b if x>=4 else w[x] for x in g) for g in low]
        masses+=(3-len(masses))*[0]
        ss=[max(0,orderstats[x]-K) for x in (p,q)]
        if bridge(w[q],w[r],w[s],b,a,e,*masses,f0,f1,*ss,n):return True
    return False

def run():
    rng=Random(188934);N=Counter()
    for i in range(4000):
        n=rng.randint(4,25);allpts=range(4+n);t=list(combinations(allpts,3));rng.shuffle(t)
        if i%2:t.sort(key=lambda u:-sum(x<4 for x in u))
        lines=[];used=set()
        for u in t:
            es=set(combinations(u,2))
            if not used&es and rng.random()<.25:used|=es;lines.append(set(u))
        counts=[sum(x in s and sum(v>=4 for v in s)==2 for s in lines) for x in range(4)]
        weights=[sum(1<<(8*j) for j in range(k+1)) for k in range(5)];rng.shuffle(weights)
        good=certify(weights,lines,n,counts);N[good]+=1
        if not good and N[good]<=4:print('hueco',n,counts,weights,[sorted(t) for t in lines if min(t)<4],flush=True)
    print(N,bridge.cache_info())
if __name__=='__main__':run()
