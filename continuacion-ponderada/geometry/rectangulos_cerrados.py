"""Paredes rectangulares en diseños transversales con grupos subdivididos."""
from collections import Counter
from itertools import combinations, product
from math import comb
from random import Random

def field_design(L,g,split):
    # El TD macroscópico proviene del anillo F_L × F_g.
    groups=[];blocks=[]; points=lambda i,h,j:(i*L+h)*g+j
    for i in range(L):
        if i<split:
            groups.extend([[points(i,h,j) for j in range(g)] for h in range(L)])
            blocks.extend([[points(i,h,(a+h*b)%g) for h in range(L)] for a,b in product(range(g),repeat=2)])
        else:groups.append([points(i,h,j) for h,j in product(range(L),range(g))])
    for a,b,c,d in product(range(L),range(L),range(g),range(g)):
        blocks.append([points(i,(a+b*i)%L,(c+d*i)%g) for i in range(L)])
    n=L*L*g;seen=bytearray(n*n)
    for S in groups+blocks:
        for a,b in combinations(S,2):
            a,b=sorted((a,b));assert not seen[a*n+b];seen[a*n+b]=1
    assert sum(seen)==comb(n,2)
    return groups,blocks

def checker(s,gs,e,rng):
    rng.shuffle(gs);big=max(gs);gs.remove(big);gs.append(big)
    W=sum(gs);pref=0;boxes={s:[],s+1:[]}
    for h in gs[:-1]:
        w=W-pref-h
        opts=[b for b in range(w//(s+1)+1) if (w-b*(s+1))%s==0];assert opts
        b=rng.choice(opts);pieces=[s+1]*b+[s]*((w-b*(s+1))//s);rng.shuffle(pieces)
        x=0
        for a in pieces:boxes[a].append((x,pref,h));x+=a
        pref+=h
    marks={};extra=Counter()
    for a,tiles in boxes.items():
        rng.shuffle(tiles)
        N=len(tiles);H=sum(b for x,y,b in tiles)
        half=2*(H-(s+1)*N)//(s+1) if a==s else 2*(H-s*N)//s
        assert half>=0
        if a==s:assert half*(s+1)==2*(H-(s+1)*N)
        else:assert half*s==2*(H-s*N)
        moves=[q for q in range(a-2,-1,-1) for _ in range(half//2+int(half%2 and q<(a-1)//2))]
        if half%2:assert a%2
        shift=0
        for X,Y,b in tiles:
            for x,y in product(range(a),range(b)):marks[X+x,Y+y]=(x==a-1 or y==b-1)
            for y,q in enumerate(moves[shift:shift+b-a+1]):marks[X+q,Y+y]=True
            shift+=b-a+1
        assert shift>=len(moves)
        extra[a]+=len(moves)
    d={}
    for x,y in sorted(marks,key=sum,reverse=True):
        d[x,y]=0 if marks[x,y] else 1+min(d[t] for t in ((x+1,y),(x,y+1)) if t in d)
    assert Counter(d.values())==Counter({j:e*(s-j) for j in range(s)})
    return len(d),sum(map(len,boxes.values())),sum(extra.values())

if __name__=='__main__':
    R=Random(72274);stats=Counter()
    for L,g in ((5,7),(5,11),(7,11),(7,17)):
        for split in (1,L-2,L-1):
            P,ls=field_design(L,g,split);s=L-1;sz=[len(x) for x in P]
            n,rect,added=checker(s,sz,len(ls),R)
            stats.update(disenos=1,sitios=n,rectangulos=rect,marcas_extra=added,
                         rayos_fuera=sum(all((t-b*(s+1))%s for b in range(t//(s+1)+1)) for t in sz))
    print(dict(stats))
