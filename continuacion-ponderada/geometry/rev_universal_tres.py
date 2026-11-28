"""Tres emparejamientos. Buscamos de nuevo todos los cortes de cada pared."""
from collections import Counter
from itertools import accumulate,combinations
from random import Random

def complete(n,edges,high,rng):
    total=n+3+((n+3)%2);w=list(range(1,n+1))+[0]*(total-n)
    remaining=set(range(total))-{x for edge in edges for x in edge};wall=list(edges)
    for x in high:
        if x in remaining:
            z=min(remaining&set(range(n,total)));wall.append((x,z));remaining-={x,z}
    rem=list(remaining);rng.shuffle(rem);wall.extend(zip(rem[::2],rem[1::2]));return wall,w

def cycles(B,C):
    mate=[{x:y for u,v in row for x,y in ((u,v),(v,u))} for row in (B,C)]
    unused=set(mate[0]);cycles=[]
    while unused:
        cur=min(unused);ring=[]
        while cur in unused:
            unused.remove(cur);ring.append(cur);cur=mate[(len(ring)-1)%2][cur]
        assert cur==ring[0];cycles.append(ring)
    return cycles

def free(ring,f,w,reverse=False):
    i=ring.index(f);r=len(ring)//2
    return [f]+[v for j in range(1,r) for v in sorted((ring[(i+j)%len(ring)],ring[(i-j)%len(ring)]),key=w.__getitem__,reverse=reverse)]+[ring[(i+r)%len(ring)]]

def path(arc,f,w):
    l=r=arc.index(f);result=[f]
    while len(result)<len(arc):
        if l and r+1<len(arc):
            add=sorted((arc[l-1],arc[r+1]),key=w.__getitem__);l-=1;r+=1
        elif l:add=arc[l-2:l][::-1];l-=2
        else:add=arc[r+1:r+3];r+=2
        result+=add
    return result

def inward(arc,w):
    k=len(arc)//2
    return [arc[k]]+[v for j in range(1,k+1) for v in sorted((arc[k-j],arc[k+j]),key=w.__getitem__,reverse=True)]

def after(ring,v):
    i=ring.index(v);return ring[i+1:]+ring[:i]

def any_start(ring,M,N,w):
    # Se salvan los conjuntos impares, luego se intercala su menor diferencia.
    m=len(ring)//2;s=(ring.index(M)+m)%len(ring);low=set(ring)-{M,N};odds=[]
    for d in range(m-1):
        K={ring[(s+t)%len(ring)] for t in range(-d,d+1)}
        if N in K:K=(K-{N})|{max(low-K,key=lambda p:(w[p],p))}
        odds.append(K)
    if not odds:return []
    odds.append(low);tau=[]
    for old,nxt in zip(odds,odds[1:]):
        tau.extend(old-set(tau));tau.append(min(nxt-old,key=w.__getitem__))
    assert set(tau)==low;return tau

def vertical(cuts,order,g,w):
    m=len(cuts);levels=[[] for _ in range(m+1)];sums=[[]]*(1<<m)
    for mask in range(1,1<<m):
        bit=mask&-mask;i=bit.bit_length()-1
        sums[mask]=sorted(sums[mask^bit]+[w[x] for x in cuts[i]])
        levels[mask.bit_count()].append(mask)
    options={0}
    for j in range(1,m):
        low=sorted(w[u] for u in order[:2*j]);hi=sorted([w[u] for u in order[:2*j-1]]+[w[g]])
        opts={mask for mask in levels[j] if all(l<=t<=h for l,t,h in zip(low,sums[mask],hi)) and
              any(mask^(1<<i) in options for i in range(m) if mask>>i&1)}
        if not opts:return False
        options=opts
    return True

def horizontal(A,guards,f,triangle,w):
    l,r=guards;left=next(t for t in A if l in t);right=next(t for t in A if r in t);fgroup=next(t for t in A if f in t)
    if triangle:
        interior=[t for t in A if t!=left and t!=fgroup];other=next(v for v in fgroup if v!=f)
        rows=[left]+interior+[fgroup];pi=[l]+[v for t in interior for v in t]+[other,r]
    else:
        rows=[left]+[t for t in A if t not in (left,right)]+[right];pi=[];seen=False
        for row in rows:
            if f in row:
                seen=True;pi+=list(set(row)-{f})
            elif row==left:pi += [l,next(v for v in row if v!=l)]
            elif row==right:pi += [next(v for v in row if v!=r),r]
            else:pi+=sorted(row,key=w.__getitem__,reverse=not seen)
    cuts=[];P=[]
    for x in rows[:-1]:P+=list(x);cuts.append(P[:])
    for j in range(1,len(pi)):
        s=pi[:j];lower=lambda seq,t:sum(w[p]>=t for p in seq)
        assert any(all(lower(s,t)<=lower(d,t)<=lower(s+[f],t) for t in set(w) if t>0) for d in cuts)
    assert pi[0]==l and pi[-1]==r

def audit(walls,w,top,stats):
    valid=[i for i,A in enumerate(walls) if all(not set(t)<=set(top) for t in A)]
    triangle=not valid
    if not valid:valid=[next(i for i,A in enumerate(walls) if tuple(sorted(top[1:])) in [tuple(sorted(t)) for t in A])]
    for h in valid:
        A,B,C=walls[h],walls[(h+1)%3],walls[(h+2)%3]
        rings=cycles(B,C);owner={x:i for i,r in enumerate(rings) for x in r}
        hist=Counter(owner[x] for x in top)
        if len(hist)==1:
            core=rings[owner[top[0]]]
            guards=next((u,v) for u,v in combinations(top,2) if (core.index(u)-core.index(v))%2==0 and (not triangle or top[0] not in (u,v)))
            f=next(iter(set(top)-set(guards)));u,v=guards
            left=after(core,u);arc=left[:left.index(v)];rest=after(core,v);other=rest[:rest.index(u)]
            if f not in arc:arc,other=other,arc
            order=path(arc,f,w)
            for ring in rings:
                if ring!=core:order+=free(ring,ring[0],w,True)
            order+=inward(other,w);branch='triangulo' if triangle else 'un_ciclo'
        else:
            if len(hist)==2:guards=[x for x in top if hist[owner[x]]==2]
            else:guards=top[:2]
            u,v=sorted(guards,key=w.__getitem__,reverse=True);f=next(iter(set(top)-set(guards)))
            uncovered=[c for c in rings if u not in c and v not in c];fcycle=rings[owner[f]]
            order=free(fcycle,f,w)
            for c in uncovered:
                if c!=fcycle:order+=free(c,c[0],w)
            if len(hist)==2:order+=any_start(rings[owner[u]],u,v,w);branch='dos_juntos'
            else:
                first=after(rings[owner[v]],v);order+=path(first,first[0],w);order+=inward(after(rings[owner[u]],u),w);branch='tres_ciclos'
        assert order[0]==f and set(order)==set(range(len(w)))-set(guards)
        horizontal(A,guards,f,triangle,w)
        assert any(vertical(B,order,g,w) and vertical(C,order,t,w) for g,t in (guards,guards[::-1]))
        stats[branch]+=1;stats['puntos_formales']+=w.count(0)

def main():
    rng=Random(8347);stats=Counter()
    for n in range(4,16):
        top=[n-1,n-2,n-3]
        for seed in range(35):
            used=set();walls=[]
            for c in range(3):
                E=[];pts=list(range(n));rng.shuffle(pts)
                if seed%4==0:
                    pair=tuple(sorted((top[c],top[(c+1)%3])));E=[pair];used.add(pair);pts=[x for x in pts if x not in pair]
                for u,v in zip(pts[::2],pts[1::2]):
                    z=tuple(sorted((u,v)))
                    if z not in used and rng.random()<.65 and not (seed%4==0 and set(z)<=set(top)):E.append(z);used.add(z)
                wall,w=complete(n,E,top,rng);walls.append(wall)
            audit(walls,w,top,stats)
    print(dict(stats))
if __name__=='__main__':main()
