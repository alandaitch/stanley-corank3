"""Comprobación independiente de rectángulos orientados sobre diseños afines."""
from collections import Counter, defaultdict
from itertools import combinations, product
from fractions import Fraction
from random import Random

def transverse(q, split, linear, square):
    """q clases macroscópicas en F_q^2, algunas subdivididas por coordenada."""
    points=[[(k,a,b) for a,b in square] for k in linear]
    groups=[];others=[]
    for k in linear:
        if k not in split:
            groups.append(points[k]);continue
        groups += [[(k,i,j) for j in linear] for i in linear]
        others += [[(k,i,(m*i+c)%q) for i in linear] for m,c in square]
    for (m,c),(u,v) in product(square,repeat=2):
        others.append([(k,(k*m+c)%q,(k*u+v)%q) for k in linear])
    owner={}
    for L in groups+others:
        for a,b in combinations(sorted(L),2):
            assert (a,b) not in owner
            owner[a,b]=True
    assert len(owner)==q**3*(q**3-1)//2
    return [len(S) for S in groups],len(others)

def parts(v,s,r):
    options=[(v-a*s)//(s+1)*[s+1]+[s]*a for a in range(v//s+1) if (v-a*s)%(s+1)==0]
    if not options:return None
    seq=r.choice(options);r.shuffle(seq);return seq

def board(g,s,e,random):
    tiles=defaultdict(list); offset=0
    for i,ylen in enumerate(g[:-1]):
        xlen=sum(g[i+1:]);candidates=[]
        if ylen>=s+1 and (a:=parts(xlen,s,random)):candidates.append((a,ylen,False))
        if xlen>=s+1 and (a:=parts(ylen,s,random)):candidates.append((a,xlen,True))
        strips,b,turn=random.choice(candidates)
        k=0
        for t in strips:
            tiles[t].append((b,turn,0 if turn else k,offset+k if turn else offset));k+=t
        offset+=ylen
    pos=set();marked=set(); extra=0
    for t,tiles_here in tiles.items():
        sizes=sum(u[0] for u in tiles_here)
        balance=Fraction(sizes,2*s+1-t)-len(tiles_here)
        assert balance>=0 and (balance*2).denominator==1
        levels=[]
        for u in reversed(range(t-1)):
            levels.extend([u]*(int(balance)+(balance.denominator==2 and 2*u<t-1)))
        random.shuffle(tiles_here)
        for h,turn,x0,y0 in tiles_here:
            point=lambda a,b:(x0+b,y0+a) if turn else (x0+a,y0+b)
            for x,y in product(range(t),range(h)):
                p=point(x,y);assert p not in pos;pos.add(p)
                if x+1==t or y+1==h:marked.add(p)
            n=min(len(levels),h-t+1)
            for y,u in enumerate(levels[:n]):marked.add(point(u,y));extra+=1
            del levels[:n]
        assert not levels
    frontier=marked.copy();hist=Counter();hit=set()
    while frontier:
        hist[len(hist)]=len(frontier);hit|=frontier
        frontier=({(x-1,y) for x,y in frontier}|{(x,y-1) for x,y in frontier})&pos-hit
    assert hit==pos and hist=={j:(s-j)*e for j in range(s)}
    return len(pos),extra
def main():
    r=Random(53427);stats=Counter()
    for q in (3,5,7):
        F=range(q);F2=list(product(F,repeat=2))
        for h in (0,1,q//2,q-1,q):
            groups,e=transverse(q,set(r.sample(list(F),h)),F,F2)
            for _ in range(2):
                r.shuffle(groups);n,extra=board(groups,q-1,e,r)
                stats.update(espacios=1,sitios=n,extras=extra)
    print(dict(stats))
if __name__=='__main__':main()
