"""Prueba por cajas de las capas sobre tres centros y la obstrucción racional."""
from collections import Counter
from itertools import combinations,accumulate,permutations
from math import gcd
from random import Random
from nbc import href

def H(boxes,w,tri):
    h={};deg=sum(w)-3
    for a,b,c in boxes:
        assert a+b+c==deg+3
        for x in range(a):
            for y in range(b):h[x,y]=max(h.get((x,y),0),c)
    diff=Counter()
    for (x,y),c in h.items():diff[x+y]+=1;diff[x+y+c]-=1
    ref=href(tri,w)
    assert list(accumulate(diff[i] for i in range(deg+1)))==ref
    return sum(ref)

def stack(n,m,rng):
    w=[rng.randrange(1,7) for _ in range(n)];u,v=rng.randrange(1,9),rng.randrange(1,9)
    center=[u,v]+[rng.randrange(1,7) for _ in range(m-2)];pairs=set();tri=[];parts=[]
    for i in range(m):
        data=w[:];r=[]
        if i>=3:
            order=rng.sample(range(n),n)
            for x,y in zip(order[::2],order[1::2]):
                e=tuple(sorted((x,y)))
                if e not in pairs and rng.random()<.8:
                    pairs.add(e);tri.append({x,y,n+i});r.append(w[x]+w[y]);data[x]=data[y]=0
        r.extend(x for x in data if x);rng.shuffle(r);parts.append(r)
        if i>=3:center[i-1]=max(center[i-1],max(r)-gcd(*w))
    W=sum(w);P=list(accumulate(w))[:-1];dims=center[:3]
    boxes=[(i+u,j-i+v,W-j+dims[2]) for i,j in combinations(P,2)]
    for z in range(3):
        x,y=sorted(set(range(3))-{z})
        for cut in P:
            vec=dims[:];vec[x]+=cut;vec[y]+=W-cut;boxes.append(tuple(vec))
        vec=dims[:];vec[z]+=W;boxes.append(tuple(vec))
    highest=lambda b:{q for q in b if not any(s!=q and s[0]>=q[0] and s[1]>=q[1] for s in b)}
    prev=highest({b[:2] for b in boxes})
    assert prev=={(u,v+W),(u+W,v)}|{(u+c,v+W-c) for c in P}
    for i in range(3,m):
        row=[u]+parts[i]+center[2:i]+[v];tot=sum(row)
        face={(t,tot-t) for t in list(accumulate(row))[:-1]}
        assert all(any(s>=a and t>=b for s,t in face) for a,b in prev)
        boxes=[(x,y,z+center[i]) for x,y,z in boxes]+[(x,y,center[i]) for x,y in face]
        prev=highest({b[:2] for b in boxes});assert prev==face
    return H(boxes,w+center,tri)

def obstruction():
    points=[(0,0),(1,0),(1,1),(0,1),(3,0),(1,11),(7,1),(0,5)];w=[10,20,40,80,1,1,1,1]
    tri=[]
    for i,j,k in combinations(range(8),3):
        (x,y),(u,v),(s,t)=[points[r] for r in (i,j,k)]
        if (x-u)*(t-v)==(y-v)*(s-u):tri.append({i,j,k})
    assert len(tri)==4
    # Una cadena de prefijos de tres grupos determina todos sus bloques por diferencias.
    signatures=[]
    for i in range(4,8):
        edge=next(T-{i} for T in tri if i in T);groups=[edge]+[{x} for x in range(4) if x not in edge]
        signatures.append({(frozenset(a),frozenset(a|b)) for a,b,_ in permutations(groups)})
    assert len(set.union(*signatures))==4*6
    path=[(3,[1,2,13,33]),(2,[1,2,3,13]),(1,[1,2,3]),(0,[1,2,3]),(4,[1,2]),(5,[1])]
    total=sum(w);boxes=[];removed=0;live=set(range(8));last=None
    for p,cuts in path:
        live.remove(p);removed+=w[p];groups=[l&live for l in tri if p in l and l&live]
        covered=set.union(set(),*groups);groups.extend({i} for i in live-covered)
        actual=sorted(sum(w[j] for j in g) for g in groups)
        assert sorted(b-a for a,b in zip([0]+cuts,cuts+[total-removed]))==actual
        if last is not None:assert all(any(s<=d<=s+w[p] for d in last) for s in cuts)
        last=cuts;boxes.extend((s,total-removed-s,removed) for s in cuts)
    assert H(boxes,w,tri)==143904

def main():
    rng=Random(1702);vol=0
    for i in range(100):vol+=stack(rng.randrange(4,10),rng.randrange(4,12),rng)
    obstruction()
    print('100 pilas prolongadas; monomios',vol,'; obstrucción racional y testigo positivo',143904)
if __name__=='__main__':main()
