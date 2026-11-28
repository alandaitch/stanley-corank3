"""Ensayo de la cota de incidencia en configuraciones proyectivas y sistemas triples."""
from collections import Counter
from itertools import combinations
from random import Random


def projective(q):
    pts=[(x,y,1) for x in range(q) for y in range(q)]
    pts += [(x,1,0) for x in range(q)]+[(1,0,0)]
    return [set(i for i,p in enumerate(pts) if sum(a*b for a,b in zip(p,l))%q==0) for l in pts]


def audit(lines,p):
    points=set.union(*lines)-{p}
    rays=[l-{p} for l in lines if p in l]
    blocks=[l for l in lines if p not in l]
    assert len(blocks)>=len(points)-max(map(len,blocks))+1
    g=sorted(map(len,rays),reverse=True)
    if len(g)<3 or g[2]<3:return False
    g=g[2];r=list(map(len,blocks));r.remove(max(r))
    if sum(max(0,k-g) for k in r)<sum(k<g for k in r):return False
    all_l=list(map(len,blocks))+[len(s) for s in rays if len(s)>=2]
    K=max(all_l);all_l.remove(K)
    assert sum(max(0,k-g+1) for k in all_l)>=len(points)-K
    return True


if __name__=='__main__':
    rng=Random(73621);cnt=Counter()
    for q in (2,3,5,7,11):
        f=projective(q);v=set.union(*f)
        for j in range(45):
            alive=set(rng.sample(sorted(v),rng.randint(min(len(v),6),len(v))))
            lines=[s&alive for s in f if len(s&alive)>=2]
            if any(s==alive for s in lines):continue
            for p in rng.sample(sorted(alive),min(6,len(alive))):
                cnt['apuntados']+=1;cnt['segunda_cota']+=audit(lines,p)
    for _ in range(100):
        n=rng.randrange(6,23);pairs=set(combinations(range(n),2));c=list(combinations(range(n),3))
        rng.shuffle(c);lines=[]
        for t in c:
            edges=set(combinations(t,2))
            if edges<=pairs and rng.randrange(3):pairs-=edges;lines.append(set(t))
        lines += list(map(set,pairs))
        for p in range(n):cnt['apuntados']+=1;cnt['segunda_cota']+=audit(lines,p)
    print(dict(cnt))
