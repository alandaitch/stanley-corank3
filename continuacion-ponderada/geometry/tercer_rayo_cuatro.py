"""Empaca los triángulos y contrasta las distancias en geometrías apuntadas reales."""
from collections import Counter
from itertools import accumulate,combinations
from math import comb
from random import Random

def desplazar(familia,dx,dy):
    return [(i,m,x+dx,y+dy) for i,m,x,y in familia]

def vertices(N,grupos):
    partes=[(m,f) for m,f in grupos if f]
    assert all(x+y<N for (x,_),(y,_) in combinations(partes,2))
    coords=[(0,0),(N-partes[1][0],0) if len(partes)>1 else (0,0),
           (0,N-partes[2][0]) if len(partes)>2 else (0,0)]
    return [d for (_,f),(x,y) in zip(partes,coords) for d in desplazar(f,x,y)]

def rejilla(ids):
    if not ids:return -1,[]
    v=0
    while comb(v+2,2)<len(ids):v+=1
    pos=[(3*i,3*j) for i in range(v+1) for j in range(v+1-i)]
    return 3*v+2,[(idx,2,x,y) for idx,(x,y) in zip(ids,pos)]

def colocar(t):
    if not t:return []
    ones=[i for i,w in enumerate(t) if w==1]
    big=[(v+1,[(i,v+1,0,0)]) for i,v in enumerate(t) if v!=1]
    while len(ones)>=10:
        big.append(rejilla(ones[-10:]));del ones[-10:]
    while len(big)>=3:
        a=big[-3:];del big[-3:]
        m=sum(v-1 for v,_ in a)+1;big.append((m,vertices(m,a)))
    N=sum(t)+4
    if len(big)==2:
        return vertices(N,big+[rejilla(ones)])
    if len(big)==1:
        j=(0,1,1,3,3,3,6,6,6,6)[len(ones)]
        return vertices(N,big+[rejilla(ones[:j]),rejilla(ones[j:])])
    return rejilla(ones)[1]

def comprobar(gs,longs,stats):
    W=sum(gs);r=gs[0];B=gs[1];n=sum(g>=4 for g in gs);s=len(gs)
    H=max(longs);C=comb(W,2)-sum(comb(g,2) for g in gs)-sum(comb(d,2) for d in longs)
    assert C>=0 and H<=s
    short=C+sum(x==3 for x in longs)
    if n<3 or sorted(gs,reverse=True)[2]!=4 or H<8:return
    A=sum(max(0,g-3) for g in gs);ex=sum(max(0,h-3) for h in longs)
    Q=max(H,r);R=ex+A-(Q-3);positions=[1+sum(gs[1:j]) for j in range(2,n)]
    if sum(max(d-2,0) for d in longs if d>=4)<=W-r-1:return
    if all(v>W-Q or R>=v for v in positions):return
    stats['rama_por_Q_'+('H' if H>=r else 'r')]+=1
    selected=[l for l in longs if l>=4]
    if H>=r:
        selected.remove(H);T=sum(z-3 for z in selected);offset=H-1
        assert T<=3*n-r-4 and W-H>=r+B+3*n-8+(s-H)
        assert W-r-offset-1>=T+4
        placed=[(len(selected),H-2,0,0)]+desplazar(colocar([ell-3 for ell in selected]),offset,0)
    else:
        T=sum(z-3 for z in selected)
        assert T<=3*n-7 and W-r-1>=T+4
        placed=colocar([ell-3 for ell in selected])
    assert short>=s-1
    cut=list(accumulate(gs))[:-1]
    board={(x,y) for x in range(cut[-1]) for y in range(W-cut[0]) if any(x<c<=W-1-y for c in cut)}
    used=set();marks=set()
    for _,m,x,y in placed:
        d={(x+i,y+j) for i in range(m+1) for j in range(m+1-i)}
        assert d<=board and not used&d
        used.update(d);marks.update((x+i,y+m-i) for i in range(m+1))
    holes=board-used
    maxima={(x,y) for x,y in holes if (x+1,y) not in board and (x,y+1) not in board}
    cand=holes-maxima;t=longs.count(3)
    for b in range(2):
        cs=[(x,y) for x,y in cand if (x+y)%2==b]
        if len(cs)>=t:break
    assert len(cs)>=t
    marks.update(holes-set(cs[:t]));dist={}
    for x,y in sorted(board,key=sum,reverse=True):
        dist[x,y]=0 if (x,y) in marks else min(dist[w] for w in ((x+1,y),(x,y+1)) if w in dist)+1
    expected=Counter({0:C})
    for l in longs:
        for j in range(l-1):expected[j]+=l-1-j
    assert Counter(dist.values())==expected
    stats['celdas']+=len(board);stats['triángulos_largos']+=len(placed)

def entorno(gs,H,d,rng):
    rays=[];base=0
    for g in gs:
        rays.append(list(range(base,base+g)));base+=g
    used=set()
    for p in rays:used.update(combinations(p,2))
    inicial=[ray[0] for ray in rng.sample(rays,H)];used.update(combinations(sorted(inicial),2))
    result=[H]
    for t in range(4500):
        if len(result)>d+8:break
        h=4 if len(result)<=d-1 else 3
        if h==4 and len(result)==d//3 and rng.randrange(3)==0:h=5
        if h==4 and len(result)==d//4 and rng.randrange(4)==0:h=7
        L=sorted(rng.choice(g) for g in rng.sample(rays,h))
        edges=list(combinations(L,2))
        if used.isdisjoint(edges):
            used.update(edges);result.append(h)
    assert len(used)==sum(comb(z,2) for z in gs+result)
    return result

def main():
    rng=Random(93901);stats=Counter()
    for _ in range(2000):
        t=[rng.choice([1,1,1,2,3,4,5,8,10]) for z in range(rng.randrange(1,90))]
        ans=colocar(t);assert len(ans)==len(t)
        assert all(m==t[i]+1 and x+y+m<=sum(t)+4 for i,m,x,y in ans)
        for (_,m,x,y),(_,h,u,v) in combinations(ans,2):
            assert max(x,u)+max(y,v)>min(x+y+m,u+v+h)
    for _ in range(230):
        n=rng.randint(8,19);r=rng.choice([4,5,7,12,15]);B=rng.randint(4,r)
        gs=[r,B]+[4]*(n-2)+[1]*rng.randrange(6)
        H=rng.randint(8,min(len(gs),15));d=rng.randint(n,max(n,2*n))
        ls=entorno(gs,H,d,rng);comprobar(gs,ls,stats);stats['geometrías']+=1
    print('Familias de triángulos arbitrarias',2000)
    print(dict(stats))
if __name__=='__main__':main()
