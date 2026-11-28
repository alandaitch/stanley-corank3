"""Busca mejores subintervalos sin usar la recurrencia de alturas."""
from collections import Counter
from itertools import combinations,accumulate
from random import Random
from nbc import href

def check(rng,areas,cols,heavy,long):
    cover=list(range(areas));nextp=areas
    chains=[]
    for size in cols:
        chains.append(list(range(nextp,nextp+size)));nextp+=size
    n=nextp;allcol=[p for C in chains for p in C];H=list(range(n,n+areas+len(chains)+n));b=rng.randrange(3,9)
    pairs=[tuple(c) for c in combinations(cover,2) if rng.randrange(5)==0]
    for C in chains:
        for a in cover:pairs.extend((a,c) for c in C[:rng.randrange(len(C)+1)])
    marks={x:set() for x in H};trip=[]
    for u,v in pairs:
        z=next(z for z in H if not (marks[z]&{u,v}));marks[z].update((u,v));trip.append({z,u,v})
    w=[rng.randrange(1,15) for _ in cover]+[rng.randrange(1,b) for _ in allcol]+[b]*len(H)
    if heavy:
        for x in chains[0]:w[x]=rng.randrange(b,b+8)
    order=[p for a,z in zip(cover,H) for p in (a,z)]
    order+=H[areas+len(chains)-1:]
    for j,C in enumerate(chains):
        if j:order.append(H[areas+j-1])
        order+=C
    L=set(allcol) if long else set();lines=trip+([L] if long else [])
    assert all(len(x&y)<=1 for x,y in combinations(lines,2))
    inds={p:i for i,p in enumerate(order)}
    omit={tuple(sorted((inds[x],inds[y]))) for x,y in pairs}
    omitlong={tuple(sorted((inds[x],inds[y]))) for x,y in combinations(L,2)}
    W=sum(w);Q=[0]+list(accumulate(w[x] for x in order));dd=Counter();m=len(w)
    for i in range(m):
        for j in range(i+2,m):
            val=Q[j]-Q[i+1];span=j-i
            if (i,j) in omit|omitlong:
                alt=max((Q[v]-Q[u+1] for u in range(i,j) for v in range(u+2,j+1) if (u,v) not in omit|omitlong),default=0)
                assert val-alt==b if (i,j) in omit else alt==0
                val=alt
            if val:
                start=Q[i]+W-Q[j+1];width=w[order[i]];depth=w[order[j]]
                for mask in range(8):
                    dd[start+sum(v for p,v in enumerate((width,depth,val)) if mask>>p&1)]+=(-1)**mask.bit_count()
    coeff=[dd[d] for d in range(W-2)]
    for _ in range(3):coeff=list(accumulate(coeff))
    assert coeff==href(lines,w)
    return len(pairs)
def main():
    rng=Random(711);n=0
    for _ in range(30):
        n+=check(rng,3,[rng.randrange(3,8)],False,True)
        n+=check(rng,4,[3,3,3],True,False)
    print('60 geometrías de Ferrers; aristas',n)
if __name__=='__main__':main()
