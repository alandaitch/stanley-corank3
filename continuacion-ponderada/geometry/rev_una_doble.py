"""Reconstruye D con podas. Contrasta todos los grados con complementos etiquetados."""
from collections import Counter
from bisect import bisect_left
from itertools import combinations
from math import comb
from random import Random
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/'continuacion-2026-11-27'/'controles'/'geometria'))
from revision_simple import ideal

def all_lines(n, blocks):
    used=set()
    for l in blocks:
        pairs=set(combinations(sorted(l),2))
        assert not used & pairs
        used|=pairs
    return list(blocks)+[pair for pair in combinations(range(n),2) if pair not in used]

def chains(K,k,initial,st):
    free=list(range(1,k))+[k]*K
    current=initial[:]; ret=[];nres=0
    while any(current):
        while current[-1]==0:st['niveles_podados']+=1;current.pop()
        s=len(current)
        assert nres+s<=len(initial) and len(free)>s
        assert all(a>b for a,b in zip(current,current[1:]))
        assert sum(current)+current[0]>=s*(s+1)//2+s
        z=free[-s-1]
        labels=[min(k,z+i) for i in reversed(range(s))]
        stop=next((i for i,(a,b) in enumerate(zip(current,labels)) if a<b),s)
        vec=labels[:stop]+current[stop:]
        if stop:del free[-stop-1:]
        for i in range(stop,s):
            for _ in range(1+(i==0)):
                free.pop(bisect_left(free,current[i]));nres+=1
        ret.append(vec);current=[a-b for a,b in zip(current[:stop],labels)]
    assert all(sum(chain[i] for chain in ret if len(chain)>i)==v for i,v in enumerate(initial))
    return ret

def direct(masses,n):
    # Un complemento de al menos tres elementos etiquetados nunca cabe en dos rectas.
    r=n-3
    faces=[comb(n,j)-sum(comb(w,n-j) for w in masses if w>=n-j) for j in range(r+1)]
    return [sum((-1)**(i-j)*comb(r-j,i-j)*faces[j] for j in range(i+1)) for i in range(r+1)]
def check(blocks,s,p,st):
    n=s+1;lines=all_lines(s,blocks)
    ranks=sorted([(len(l)+(p in l),set(l)) for l in lines],key=lambda x:-x[0])
    K,first=ranks[0];k=n-K;J=ranks[1][0]-2;e=sum(p not in l for l in lines)
    assert J<=k and e>=k-1 and e>=J*(J-1) and e>=k//2+comb(J,2)
    if J==k:
        a,b=sorted(len(l)-1 for l in lines if p in l)
        hist=[sum(x+y<=i for x in range(a) for y in range(b)) for i in range(n-2)]
        st['dos_rayos']+=1
    else:
        demand=[sum(max(0,w-i-1) for w,l in ranks[1:]) for i in range(1,J+1)]
        for i in range(2,J+1):
            d=sum(w>=i+1 for w,l in ranks[1:])
            assert demand[i-1]-k<=2*comb(d,2)-(i-1)*d
        ret=chains(K,k,demand,st)
        hist,_=ideal(n,k,ret)
    assert hist==direct([w for w,l in ranks],n)
    st['geometrias']+=1;st['monomios']+=sum(hist)
    if e<k//2+comb(J,2)+J-1:st['fuera_cota_previa']+=1

def samples():
    rng=Random(2973);st=Counter()
    for q in (2,3,5,7):
        n=q*q+q+1
        bl=[{x*q+(a*x+b)%q for x in range(q)}|{q*q+a} for a in range(q) for b in range(q)]
        bl += [{a*q+y for y in range(q)}|{n-1} for a in range(q)]
        bl += [set(range(q*q,n))]
        check(bl,n,0,st)
    for n in range(3,23):
        for a in range(1,n-1):
            check([{0,*range(1,a+1)},{0,*range(a+1,n)}],n,0,st)
        for _ in range(10):
            bl=[];pairs=set()
            for _ in range(3*n):
                if n<4:break
                b=tuple(sorted(rng.sample(range(n),rng.randrange(3,min(n,9)))))
                c=set(combinations(b,2))
                if not pairs&c:pairs|=c;bl.append(b)
            check(bl,n,rng.randrange(n),st)
    print(dict(st))
if __name__=='__main__':samples()
