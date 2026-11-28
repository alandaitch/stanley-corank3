"""Muros rectangulares para diseños transversales de longitud uniforme."""
from collections import Counter
from itertools import combinations,product
from random import Random
from math import comb

def partition(g,s,rng):
    ways=[(g-(s+1)*b)//s*[s]+b*[s+1] for b in range(g//(s+1)+1) if (g-b*(s+1))%s==0]
    if not ways:return []
    ans=rng.choice(ways);rng.shuffle(ans);return ans

def verify(parts,s,number,rng):
    strips=[(i,a) for i,P in enumerate(parts) for a in P];nx=len(strips);hor=list(reversed(strips))
    startx=[];starty=[];a=b=0
    for k in range(nx):startx.append(a);a+=hor[k][1];starty.append(b);b+=strips[k][1]
    sizes=Counter();board={};squares={s:[],s+1:[]}
    for i,(g,a) in enumerate(hor):
        for j,(h,b) in enumerate(strips):
            if h>=g:continue
            x=startx[i];y=starty[j]
            sizes[tuple(sorted((a,b)))]+=1
            for x0,y0 in product(range(a),range(b)):
                board[x+x0,y+y0]=(x0==a-1 or y0==b-1)
            if a==b:squares[a].append((x,y))
    small=squares[s];rng.shuffle(small);half=(2*len(small))//(s+1)
    assert half*(s+1)==2*len(small)
    for k,(x,y) in enumerate(small[:(1+half)//2]):
        last=s//2 if half%2 and k==half//2 else s-1
        if half%2 and k==half//2:assert s%2
        for t in range(last):board[x+t,y+s-1]=False
    big=squares[s+1];rng.shuffle(big);half=(2*len(big))//s
    assert half*s==2*len(big)
    changes=list(range(s))*(half//2)
    if half%2:assert (s+1)%2;changes+=list(range(s//2))
    assert len(changes)<=len(big)
    for (x,y),u in zip(big,changes):board[x+u,y]=True
    d={}
    for x,y in sorted(board,key=sum,reverse=True):
        d[x,y]=0 if board[x,y] else min([d[t] for t in ((x+1,y),(x,y+1)) if t in d])+1
    assert Counter(d.values())==Counter({j:(s-j)*number for j in range(s)})
    return len(d),sizes

def run():
    rng=Random(236);out=Counter()
    for p in (5,7,11,13,17,19,23,29,31):
        for s in range(2,min(12,p)+1):
            if not partition(p,s,rng):continue
            rays=[[(j,y) for y in range(p)] for j in range(s+1)]
            lines=[[(i,(a+i*b)%p) for i in range(s)]+[(s,b)] for a,b in product(range(p),repeat=2)]
            pairs=set()
            for group in rays+lines:
                for e in combinations(group,2):assert e not in pairs;pairs.add(e)
            assert len(pairs)==comb(p*(s+1),2)
            parts=[partition(p,s,rng) for i in rays]
            n,shapes=verify(parts,s,len(lines),rng)
            out.update(espacios=1,sitios=n,con_mixtos=int(len(shapes)>1),rectangulos_mixtos=shapes[s,s+1])
    print(dict(out))
if __name__=='__main__':run()
