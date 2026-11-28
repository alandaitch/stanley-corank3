"""Reconstruye cada escalera con varias partes distinguidas y compara el numerador geométrico."""
from collections import Counter
from itertools import accumulate, combinations
from random import Random
from una_clase_doble import finish

def profile(lines, A, heavy):
    c=len(A)-len(heavy);k=len(set().union(*lines)-set(A))
    heights={};pairs_used=0
    for p in heavy:
        rays=[len(L)-1 for L in lines if p in L and L!=A]
        assert sum(rays)==k
        cuts=[sum(max(0,v-j) for v in rays) for j in range(1,max(rays))]
        heights[p]=[sum(t>=s for t in cuts) for s in range(1,k+1)]
        pairs_used+=max(rays)-1
    lengths=[len(L) for L in lines if L.isdisjoint(heavy) and L!=A and len(L)>=3]
    cost=sum(z-1 for z in lengths)
    assert cost+pairs_used<=k*(k-1)
    free=[c+k-s-sum(row[s-1] for row in heights.values()) for s in range(1,k+1)]
    if len(heavy)==2:assert min(free)>=c
    chains=[list(range(l-2,0,-1)) for l in lengths]
    demand=[sum(1+sum(v>=s for v in ch) for ch in chains if ch[0]>=s) for s in range(1,k+1)]
    return heights,free,demand,chains,c,k

def check(lines,A,heavy,scale,rng,stats):
    heights,free,demand,chains,c,k=profile(lines,A,heavy)
    if any(w<v for w,v in zip(free,demand)):
        stats['sin_cadenas_directas']+=1
        assert c<k*(k-1)
        return
    a={p:rng.randint(1,25) for p in heavy}
    ordinary=c+k;N=scale*ordinary+sum(a.values());num=Counter()
    def sizes(s):
        desired={('p',p):heights[p][s-1] for p in a}
        for j,cc in enumerate(chains):
            w=sum(z>=s for z in cc)
            if w:desired['l',j]=w+1
        return desired
    unit=('u',0);parts=list(sizes(1).items())
    parts.extend([(unit,1)]*(ordinary-1-sum(v for _,v in parts)))
    last=None
    for s in range(1,k+1):
        ws=[w*scale+(a[name[1]] if name[0]=='p' else 0) for name,w in parts]
        assert min(ws)>0 and sum(ws)==N-scale*s and len(ws)>=2
        cuts=list(accumulate(ws))[:-1];end=sum(ws)
        if last is not None:assert all(v in last or v+scale in last for v in cuts)
        last=set(cuts);offset=0
        for cut in cuts:
            dims=(cut-offset,end-cut,scale)
            for m in range(8):
                d=(s-1)*scale+offset+sum(v for i,v in enumerate(dims) if m>>i&1)
                num[d]+=(-1)**m.bit_count()
            offset=cut
        if s==k:continue
        nxt=sizes(s+1)
        targets=[nxt.get(t,1) for t,v in parts]
        losses=[i for i,((t,v),g) in enumerate(zip(parts,targets)) if v>g]
        pivot=losses[len(losses)//2] if losses else next(i for i,(t,w) in enumerate(parts) if t==unit)
        result=[]
        for i,((tag,w),g) in enumerate(zip(parts,targets)):
            assert w-g in (0,1)
            if i==pivot and w==g:continue
            if w>g and i>pivot:result.append((unit,1))
            result.append((tag if tag in nxt else unit,g))
            if w>g and i<pivot:result.append((unit,1))
        parts=result
    w={p:a.get(p,scale) for p in set().union(*lines)}
    direct=Counter({0:1})
    for L in lines:direct[N-sum(w[p] for p in L)]-=1
    for p,v in w.items():direct[N-v]+=sum(p in L for L in lines)-1
    assert all(num[d]==direct[d] for d in range(N-2))
    if c>=k*(k-1):stats['cota_universal']+=1
    stats['escaleras']+=k;stats['perfiles']+=1
    stats['coeficientes']+=N-2;stats['centros_maximos']=max(stats['centros_maximos'],len(heavy))

def example(r,force):
    k=r.randrange(2,12);t=r.randrange(2,16);c=k*(k-1) if force else r.randrange(16)
    A=tuple(range(t+c));outer=tuple(range(t+c,t+c+k))
    used=set(combinations(A,2));long=[A]
    for i in range(2*k*k):
        meet=[r.choice(A)] if r.randrange(4) else []
        pts=sorted(meet+r.sample(outer,r.randint(2,min(k,6))))
        if len(pts)<3:continue
        ps=set(combinations(pts,2))
        if not ps&used:used.update(ps);long.append(pts)
    return finish(t+c+k,long),frozenset(A),set(range(t))

if __name__=='__main__':
    r=Random(8107631);st=Counter()
    for j in range(550):
        lines,A,heavy=example(r,j%7==0)
        check(lines,A,heavy,r.randint(1,6),r,st)
    print(dict(st))
