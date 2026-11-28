"""Reconstruye las columnas superiores con tres pesos y cuenta por grado."""
from itertools import combinations,accumulate
from collections import Counter
from random import Random
from math import comb
from dos_pesos_mixtos import patron,lineas_completas,restriccion,hgeo

def test(sizes,w0,long,rainbow=0):
    c,a,l=sizes;h=c+a;n=h+l;w=[w0[0]]*c+[w0[1]]*a+[w0[2]]*l;L=lineas_completas(n,long)
    blocks=[set(range(c)),set(range(c,h)),set(range(h,n))];bad={};pairs=list(combinations(range(n-1),2))
    for block in blocks:
        m=len(block);k=min(block);keep=restriccion(L,block)
        for i,j in combinations(range(m-1),2):
            if (i,j) not in keep:bad[i+k,j+k]=None
    # Dos bloques superiores en orden reflejado; el conjunto interno es independiente.
    rr=[len(s&blocks[1]) for s in long if s&blocks[0] and s&blocks[1] and not s&blocks[2]]
    deep,sh=patron(a,c,rr.count(1),rr.count(2))
    for dp,clr in [(deep,w0[1]),(sh,w0[0])]:
        for i,j in dp:bad[h-2-j,h-2-i]=clr
    if not rainbow:
        for k,m,off in ((0,c,0),(1,a,c)):
            rr=[len(s&blocks[k]) for s in long if s&blocks[k] and s&blocks[2]];deep,sh=patron(m,l,rr.count(1),rr.count(2))
            for dp,clr in [(deep,w0[k]),(sh,w0[2])]:
                for i,j in dp:bad[off+i,j+h-m]=clr
    else:
        assert l%2==0 and rainbow<=l
        strips={c-1:rainbow};need=[];available=[[],[]]
        for k,begin,nk in ((0,0,c),(1,c+1,a)):
            rr=[len(s&blocks[k]) for s in long if s&blocks[k] and s&blocks[2] and not s&blocks[1-k]]
            left=rr.count(2);need.append(rr.count(1))
            for i in range(begin,begin+nk-2,2):
                if left:strips[i]=min(l,left);left-=strips[i]
            assert not left
        used=set()
        for i,d in strips.items():
            used.update((i,i+1))
            for j in range(h-1,h-1+d):bad[i,j]=w[i+1]
            for off,j in enumerate(range(h-1+d,h-1+l)):
                ix=i+(off%2==0);available[int(ix>=c)].append((ix,j))
        for i in set(range(h))-used:
            available[int(i>=c)].extend((i,j) for j in range(h,h+l-1,2))
        for k in (0,1):
            assert len(available[k])>=need[k]
            for site in available[k][:need[k]]:bad[site]=w0[2]
    K=set(pairs)-bad.keys();P=list(accumulate(w));total=P[-1];num=Counter()
    for i,j in pairs:
        span=max([0]+[P[y]-P[x] for x,y in K if i<=x<y<=j])
        if bad.get((i,j)) is not None:assert P[j]-P[i]-span==bad[i,j]
        start=(P[i-1] if i else 0)+total-P[j+1]
        for n_sides in range(4):
            for subset in combinations((w[i],span,w[j+1]),n_sides):num[start+sum(subset)]+=(-1)**n_sides
    ref=hgeo(L,w)
    assert ref==[sum(d*comb(k-z+2,2) for z,d in num.items() if z<=k) for k in range(total-2)]
    return sum(ref)
def main():
    r=Random(134630);s=Counter()
    for _ in range(180):
        ns=[r.randint(1,7) for _ in range(3)];q=sum(ns);color=[k for k,h in enumerate(ns) for _ in range(h)];order=sorted(r.sample(range(1,13),3));w=[order[1],order[2],order[0]];used=set();long=[]
        for g in range(3):
            pts=[i for i in range(q) if color[i]==g]
            if len(pts)>3 and r.randrange(3)==0:
                chosen=sorted(r.sample(pts,r.randint(4,len(pts))));used.update(combinations(chosen,2));long.append(set(chosen))
        choices=list(combinations(range(q),3));r.shuffle(choices)
        for tr in choices:
            ps=set(combinations(tr,2))
            if len({color[i] for i in tr})<=2 and ps.isdisjoint(used) and r.randrange(4):
                used|=ps;long.append(set(tr))
        s.update(espacios=1,monomios=test(ns,w,long),lineas=len(long),monocromas_largas=sum(len(t)>3 for t in long))
    print(dict(s))
if __name__=='__main__':main()
