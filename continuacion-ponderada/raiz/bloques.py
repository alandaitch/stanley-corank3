"""Ensaya la sustitución de bloques consecutivos del uniforme ponderado."""
from collections import Counter
from itertools import accumulate,combinations,product
from random import Random
from cubo import lines,witness,target

def uniforme(w):
    pref=[0,*accumulate(w)];W=pref[-1]
    return {(x,y,z) for i in range(len(w)) for j in range(i+2,len(w))
            for x in range(pref[i],pref[i+1]) for z in range(W-pref[j+1],W-pref[j])
            for y in range(pref[j]-pref[i+1])}

def local(m,bs,b):
    if m<3 or any(len(L)==m for L in bs):return set()
    ls=lines(m,bs)
    _,rows=witness(m,tuple(sorted(map(len,ls),reverse=True)))
    return {(x,y,z) for a,row in enumerate(rows) for c in list(accumulate(row))[:-1]
            for x in range(b*(sum(row)-c)) for y in range(b*c) for z in range(b*a,b*(a+1))}

def run():
    rng=Random(825622);out=Counter()
    for num in range(2,6):
        for _ in range(12):
            sizes=[rng.randint(2,6) for _ in range(num)]
            scales=[rng.choice((1,1,2,3)) for m in sizes]
            w=[b for m,b in zip(sizes,scales) for _ in range(m)]
            blocks=[];base=0;A=0
            I=uniforme(w)
            for m,b in zip(sizes,scales):
                bs=[]
                if rng.randrange(4)==0:
                    if m>=3:bs=[tuple(range(m))]
                else:
                    for _ in range(m):
                        take=rng.sample(range(m),rng.randint(2,m))
                        if len(take)<3 or any(len(set(take)&set(L))>1 for L in bs):continue
                        bs.append(tuple(take))
                blocks.extend([tuple(i+base for i in L) for L in bs])
                Z=sum(w)-A-m*b
                I={v for v in I if v[0]<A or v[2]<Z}
                I.update((x+A,y,z+Z) for x,y,z in local(m,bs,b))
                base+=m;A+=m*b
            d=sum(w)-3;counts=Counter(map(sum,I))
            assert [counts[i] for i in range(d+1)]==target(w,lines(len(w),blocks))
            for v in I:
                assert sum(v)==d or any(tuple(a+(j==k) for j,a in enumerate(v)) in I for k in range(3))
                assert all(tuple(a-(j==k) for j,a in enumerate(v)) in I
                           for k in range(3) if v[k])
            out['casos']+=1;out['monomios']+=len(I)
    print(dict(out))
if __name__=='__main__':run()
