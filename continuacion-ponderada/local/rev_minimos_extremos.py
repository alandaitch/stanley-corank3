"""Asigna las prohibiciones mediante emparejamiento con capacidades, sin la orientación original."""
from itertools import combinations
from random import Random
from collections import Counter
from rev_minimos_caminos import validate

def test(rng,stats):
    h=rng.randrange(1,12);l=rng.randint(h,h+10);n=h+l;b=rng.randint(1,5)
    U=list(range(h));H=list(range(h,n));rng.shuffle(U);rng.shuffle(H)
    L=U[:(h+1)//2];R=U[(h+1)//2:];g=dict(zip(U,H))
    order=[k for u in L for k in (u,g[u])]+H[h:]+[k for v in R for k in (g[v],v)]
    f=(l-h-1)**2//4;used=set();vtx=Counter();tr=[];outside=[]
    cand=list(combinations(range(n),3));rng.shuffle(cand)
    for t in cand:
        pairs=set(combinations(t,2));o=[v for v in t if v in U]
        if len(o)==3 or not o and not f or pairs&used or rng.randrange(3)==1:continue
        tr.append(t);used|=pairs
        if not o:f-=1
        elif len(o)==1:vtx[o[0]]+=1
        else:outside.append(o)
    cross=[(u,v) for u,v in outside if (u in L)!=(v in L)];rng.shuffle(cross)
    can={u:{p for p in H if (order.index(p)-order.index(g[u]))*(1 if u in L else -1)>0} for u in U}
    seats={u:[(u,i) for i in range(len(can[u])-vtx[u])] for u in U}
    own={}
    def alloc(k,seen):
        for u in cross[k]:
            for seat in seats[u]:
                if seat in seen:continue
                seen.add(seat)
                if seat not in own or alloc(own[seat],seen):own[seat]=k;return True
        return False
    for k in range(len(cross)):assert alloc(k,set())
    for (u,_),k in own.items():
        a,v=cross[k];other=v if u==a else a;can[u].discard(g[other])
    drop={}
    def rem(a,b0):
        i,j=sorted((order.index(a),order.index(b0)));assert (i,j) not in drop and i+1<j;drop[i,j]=b
    for a,v in outside:rem(a,v)
    for u in U:
        for v in rng.sample(sorted(can[u]),vtx[u]):rem(u,v)
    pool=H[h:];choices=[(x,pool[j]) for i,x in enumerate(pool) for j in range(i+2,len(pool)) if i%2==0]
    for pair in rng.sample(choices,sum(all(x in H for x in t) for t in tr)):rem(*pair)
    w=[rng.randrange(b+1,b+12) for i in U]+[b]*l
    validate(order,w,tr,drop,stats)
    if h==l and h%2:stats['igualdad_impar']+=1
if __name__=='__main__':
 r=Random(77281);s=Counter()
 for _ in range(180):test(r,s)
 print(dict(s))
