"""Reconstruye tres cilindros y calcula el h por sus tres categorías de flats."""
from itertools import combinations,accumulate,product
from collections import Counter
from math import comb
from random import Random
from rev_dos_listas_y_cuotas import compare,complete

def grouped(n,rng,force,mod):
    if force:return [mod]*n+[rng.randint(1,mod)]
    return [rng.randint(1,2) for i in range(n+1)]

def run(groups,ms,ns,weights,rng):
    left,right=groups;r=sum(map(len,left));s=sum(map(len,right));p=r+s
    long=[(*g,p) for g in left+right if len(g)>1]
    taken=set(tuple(sorted(pair)) for l in long for pair in combinations(l,2))
    def add(q):
        pairs={tuple(z) for z in combinations(sorted(q),2)}
        if pairs&taken:return False
        long.append(tuple(q));taken.update(pairs);return True
    n=0
    for _ in range(40):
        if n>=r//ms*(s//ns):break
        trial=[rng.choice(q) for gs,h in [(left,ms),(right,ns)] for q in rng.sample(gs,h)]
        n+=add(trial)
    flats=complete(p+1,long)
    def wall(group):
        W=sum(map(len,group))
        cuts=list(accumulate(map(len,group)))[:-1]
        marks=set((x,z) for c in cuts for x in range(W-c) for z in range(c))
        interior={z for line in group for z in line}
        triples=sum(len(interior&line)==3 for line in flats if p not in line)
        if triples:
            pos=[(x,y) for x,y in marks if (x+1,y) in marks or (x,y+1) in marks]
            buckets=[[v for v in pos if sum(v)%2==t] for t in (0,1)]
            available=max(buckets,key=len)
            assert len(available)>=triples
            marks-=set(available[:triples])
        return [(x+1,z+1) for x,z in marks]
    A=wall(left);B=wall(right)
    blocks=sorted(product(range(s//ns),range(r//ms)),key=lambda q:(sum(q),q))
    selected=set(blocks[:n]);marks=[]
    for x,y in product(range(s),range(r)):
        dx,dy=s-1-x,r-1-y
        if (dx//ns,dy//ms) not in selected or (dx%ns==0 and dy%ms==0):
            marks.append((x+1,y+1))
    total=0
    for a in weights:
        W=p+a;boxes=[(W-v-w,v,w) for v,w in A]+[(v,W-v-w,w) for v,w in B]
        boxes.extend((u,v,W-u-v) for u,v in marks)
        total+=compare([1]*p+[a],flats,boxes)
    return n,total

def main():
    rng=Random(500771);stat=Counter()
    for _ in range(45):
        m,n=rng.choice([(1,2),(2,1),(2,2),(1,3),(3,1)])
        aligned=(_%3==0)
        g=grouped(m-1,rng,aligned,m);h=grouped(n-1,rng,aligned,n)
        idx=0;f=[]
        for side in (g,h):
            curr=[]
            for width in side:
                curr.append(tuple(range(idx,idx+width)));idx+=width
            f.append(curr)
        if idx>12:continue
        count,volume=run(f,m,n,({1,4} if aligned else {max(1,m-1,n-1),6}),rng)
        stat['espacios']+=1;stat['alineados']+=aligned;stat['cruzadas largas']+=count;stat['monomios']+=volume
    print(dict(stat))
if __name__=='__main__':main()
