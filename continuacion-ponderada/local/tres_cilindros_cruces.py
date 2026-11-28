"""Tres paredes: controla cortes nativos, cruces y numerador ponderado."""
from collections import Counter
from itertools import combinations
from random import Random
from rev_pegado_masa_cinco import lines_on,seed
from recta_y_centro import check_h

def sample(i,rng):
    m=rng.randrange(1,6);n=rng.randrange(1,6)
    if m==n==1:n=2
    aligned=i%2==0
    G=[];offset=0
    for w in (m,n):
        count=rng.randint(max(3,w),max(w+1,6))
        sizes=[w if aligned else rng.randint(1,5) for _ in range(count-1)]+[rng.randint(1,5)]
        gr=[]
        for s in sizes:gr.append(list(range(offset,offset+s)));offset+=s
        G.append(gr)
    p=offset;rays=[q for gl in G for q in gl];long=[[*q,p] for q in rays if len(q)>1]
    taken={edge for q in long for edge in combinations(sorted(q),2)}
    sides=[[x for q in gl for x in q] for gl in G];r,s=map(len,sides)
    def take(q):
        es=set(combinations(sorted(q),2))
        if taken&es:return False
        taken.update(es);long.append(q);return True
    count=0
    for _ in range(180):
        if count>=(r//m)*(s//n) or count>=12:break
        q=[rng.choice(rad) for gl,w in zip(G,(m,n)) for rad in rng.sample(gl,w)]
        if take(q):count+=1
    if count==0:return Counter()
    for side in sides:
        for _ in range(25):take(rng.sample(side,rng.randint(3,min(4,len(side)))))
    walls=[]
    for side,rads in zip(sides,G):
        gen,_=seed(side,side+[p],p,[1]*p+[2],long,rng,rads,max_length=6)
        walls.append({(y-1,x-1) for x,y,z in gen})
    centers=set();tiles=sorted(((i,j) for i in range(s//n) for j in range(r//m)),key=sum)[:count]
    selected=set(tiles)
    for x in range(s):
        for y in range(r):
            u,v=s-1-x,r-1-y
            if (u//n,v//m) not in selected or u%n==v%m==0:centers.add((x,y))
    want=Counter(L+M for l in lines_on(range(p+1),long) if p not in l
                 for L in range(len(set(l)&set(sides[0]))) for M in range(len(set(l)&set(sides[1]))))
    h=Counter(min(a+b-x-y for a,b in centers if a>=x and b>=y) for x in range(s) for y in range(r))
    assert h==want
    vol=0
    for a in {1 if aligned else max(1,m-1,n-1),rng.randint(6,16)}:
        W=a+r+s;U,V=walls
        b=[(W-2-y-z,y+1,z+1) for y,z in U]+[(x+1,W-2-x-z,z+1) for x,z in V]
        b.extend((x+1,y+1,W-2-x-y) for x,y in centers)
        vol+=check_h(b,p+1,long,[1]*p+[a])
    return Counter(geometrias=1,monomios=vol,cruces_largos=count,alineadas=int(aligned))

if __name__=='__main__':
    rng=Random(471109);tot=Counter()
    for j in range(100):
        tot.update(sample(j,rng))
    print(dict(tot))
