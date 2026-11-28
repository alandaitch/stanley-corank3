"""Combina albañilería de dos anchos y verifica las distancias directamente."""
from itertools import product
from collections import Counter
from random import Random
from rectangulos_cerrados import field_design

def one(s,gs,u,v,sign,rng):
    W=sum(gs);edge=0;tiles={s:[],s+sign:[]}
    for height in gs[:-1]:
        width=W-edge-height
        n=(width*sign)%s;other=(width-(s+sign)*n)//s
        assert other>=0 and width==n*(s+sign)+other*s
        strip=[s+sign]*n+[s]*other;rng.shuffle(strip);x=0
        for t in strip:tiles[t].append((x,edge,height));x+=t
        edge+=height
    t=s+sign;H=sum(b for x,y,b in tiles[t]);number=2*H//s
    assert number*s==2*H
    counts={s:(u,v)}
    if sign==1:
        if v<number:return None
        counts[t]=(number,0);counts[s]=(u,v-number)
    else:
        if u<number:return None
        counts[t]=(0,number);counts[s]=(u-number,v)
    marked={}
    for t,P in tiles.items():
        n=len(P);a,b=counts[t];H=sum(h for x,y,h in P)
        assert (t-1)*a+(t+1)*b==2*H
        mul=a+b-2*n;assert mul>=0 and (mul%2==0 or t%2)
        tape=[k for k in range(t-2,-1,-1) for z in range(mul//2+(mul%2 and k<(t-1)//2))]
        pos=0;rng.shuffle(P)
        for x,y,h in P:
            for X,Y in product(range(t),range(h)):marked[x+X,y+Y]=(X==t-1 or Y==h-1)
            for h0,X in enumerate(tape[pos:pos+h-t+1]):marked[x+X,y+h0]=True
            pos+=h-t+1
        assert pos>=len(tape)
    d={}
    for x,y in sorted(marked,key=sum,reverse=True):
        d[x,y]=0 if marked[x,y] else 1+min(d[k] for k in ((x+1,y),(x,y+1)) if k in d)
    assert Counter(d.values())==Counter({j:(s-1-j)*u+(s-j)*v for j in range(s)})
    return len(d)

def run():
    rng=Random(889);stats=Counter()
    for L,g in ((5,7),(5,11),(7,11)):
        for split in (0,1,L-3):
            P,ls=field_design(L,g,split);base=P[-1];s=L-1
            rng.shuffle(base)
            for keep in (0,L,g,len(base)-1,len(base)):
                erase=set(base[keep:]);groups=[len(gr)-len(set(gr)&erase) for gr in P];gs=[h for h in groups if h]
                if not min(gs)>=s+1 or max(gs)<s*(s-1):continue
                rng.shuffle(gs);G=max(gs);gs.remove(G);gs.append(G)
                freq=Counter(len(l)-len(set(l)&erase) for l in ls)
                assert set(freq)<={s,s+1}
                plus=one(s,gs,freq[s],freq[s+1],1,rng)
                minus=one(s,gs,freq[s],freq[s+1],-1,rng)
                assert plus or minus
                stats.update(disenos=1,dos_longitudes=int(len(freq)>1),solo_mas=int(not minus),solo_menos=int(not plus),sitios=(plus or 0)+(minus or 0))
    print(dict(stats))
if __name__=='__main__':run()
