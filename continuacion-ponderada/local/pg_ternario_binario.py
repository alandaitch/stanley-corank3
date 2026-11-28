"""Certifica todos los subconjuntos pesados y todas las razones en PG(2,3)."""
from collections import deque
from fractions import Fraction
from functools import lru_cache
from itertools import accumulate,permutations,product
from pathlib import Path
import json

def norm(v):
    v=tuple(t%3 for t in v)
    i=next(t for t in v if t)
    return tuple(t*i%3 for t in v)

P=sorted({norm(x) for x in product(range(3),repeat=3) if any(x)})
L=[sum(1<<i for i,v in enumerate(P) if sum(t*a for t,a in zip(v,u))%3==0) for u in P]
perms=[[P.index(norm(T(*v))) for v in P] for T in
       [lambda x,y,z:(y,x,z),lambda x,y,z:(x,z,y),lambda x,y,z:((x+y)%3,y,z),lambda x,y,z:(-x,y,z)]]
ALL=(1<<len(P))-1
def apply(mask,pm):
    return sum(1<<j for i,j in enumerate(pm) if mask>>i&1)
assert all({apply(b,pm) for b in L}==set(L) for pm in perms)

def orbits():
    pending=set(range(ALL+1))
    while pending:
        rep=min(pending);st=[rep];pending.remove(rep);size=1
        while st:
            for pm in perms:
                x=apply(st[-1],pm)
                if x in pending:
                    pending.remove(x);st.append(x);size+=1;break
            else:st.pop()
        yield rep,size

def mass(b,H,r):
    return (b&H).bit_count()*r.numerator+(b&~H).bit_count()*r.denominator

def build(H,r):
    @lru_cache(None)
    def search(mask,bottom):
        options=[i for i in range(len(P)) if mask>>i&1]
        options.sort(key=lambda i:(not bool(H>>i&1),i))
        for i in options:
            after=mask^(1<<i)
            groups=tuple(after&B for B in L if B>>i&1 and after&B)
            asc=sorted(groups,key=lambda b:-mass(b,H,r))
            seen=set()
            for order in permutations(asc):
                amounts=tuple(mass(b,H,r) for b in order)
                if amounts in seen:continue
                seen.add(amounts)
                c=tuple(accumulate(amounts))[:-1]
                if bottom and any(not any(x<=a<=x+mass(1<<i,H,r) for a in bottom) for x in c):continue
                if any(after&~B==0 for B in L):return ((i,order),)
                rest=search(after,c)
                if rest is not None:return ((i,order),)+rest
        return None
    witness=search(ALL,())
    if witness is None:raise ValueError(('sin pila',H,r,search.cache_info()))
    return witness,search.cache_info().currsize

def valid(H,r,stack):
    mask=ALL;prev=None
    for i,seq in stack:
        if not mask>>i&1 or any(not mask&~B for B in L):return False
        mask^=1<<i
        if len(seq)<2 or sorted(seq)!=sorted(B&mask for B in L if B>>i&1 and B&mask):return False
        cuts=tuple(accumulate(mass(B,H,r) for B in seq))[:-1]
        if prev is not None and any(not any(a<=p<=a+mass(1<<i,H,r) for p in prev) for a in cuts):return False
        prev=cuts
    return mask.bit_count()>=2 and any(not mask&~B for B in L)

def main():
    sols={};nm=nc=ns=0
    for H,orb in orbits():
        h=H.bit_count();s=13-h
        critical=sorted({Fraction(1)}|{Fraction(j,i) for i in range(1,h+1) for j in range(i,s+1)})
        checks=[(a+b)/2 for a,b in zip(critical,critical[1:])]+[critical[-1]+1]
        witnesses=[];states=0
        for mid in checks:
            if any(valid(H,mid,w) for w in witnesses):continue
            w,effort=build(H,mid)
            assert valid(H,mid,w)
            witnesses.append(w);states+=effort
        nm+=orb;nc+=len(checks);ns+=states
        assert all(any(valid(H,c,w) for w in witnesses) for c in critical)
        sols[H]=witnesses
        print('orbita',H,'tam',orb,'intervalos',len(checks),'pilas',len(witnesses),'estados',states,flush=True)
    print('espacios rotulados',nm,'orbitas',len(sols),'intervalos',nc,'estados',ns,flush=True)
    out=Path(__file__).with_name('pg_ternario_binario_certificados.json')
    out.write_text(json.dumps(sols,separators=(',',':'))+'\n')
if __name__=='__main__':main()
