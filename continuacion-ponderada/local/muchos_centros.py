"""Verifica cada apilado posterior al certificado cúbico inicial."""
from collections import Counter
from itertools import accumulate,combinations
from math import gcd
from random import Random
from tres_centros_universal import certificate


def run(rng,n,k,large):
    points=list(range(n));w=[rng.randint(1,6 if not large else 160) for x in points]
    baseW=sum(w);used=set();lines=[]
    for _ in range(k):
        seq=points.copy();rng.shuffle(seq);row=[]
        for p in range(1,n,2):
            e=tuple(sorted(seq[p-1:p+1]))
            if e not in used and rng.randrange(4):
                row.append(e);used.add(e)
        lines.append(row)
    blocks=[]
    for row in lines:
        touched={x for e in row for x in e}
        s=[sum(w[a] for a in e) for e in row]+[w[i] for i in points if i not in touched]
        rng.shuffle(s);blocks.append(s)
    d=gcd(*w);cw=[rng.randrange(1,9) for j in range(k)]
    # Los laterales son las clases 0,1. El vertical inicial es la clase 2.
    for i in range(2,k-1):cw[i]=max(1,max(blocks[i+1])-d+rng.randrange(3))
    seed,walls,roles,_=certificate(w,lines[:3],rng)
    A,B,C=roles;oldcoord=[C,B,A];dims=tuple(cw[j] for j in oldcoord);boxes=[]
    for v in seed:boxes.append(tuple(a+b for a,b in zip(v,dims)))
    for cuts,(i,x,y) in zip(walls,((2,0,1),(1,2,0),(0,2,1))):
        for s in set(cuts):
            if 0<s<baseW:
                v=list(dims);v[x]+=s;v[y]+=baseW-s;boxes.append(v)
        v=list(dims);v[i]+=baseW;boxes.append(v)
    # Las orientaciones de los cortes de las caras provienen del cubo.
    z=oldcoord.index(2)
    x,y=({2:(0,1),1:(2,0),0:(2,1)})[z]
    boxes=[tuple(v[t] for t in (x,y,z)) for v in boxes]
    u,v=cw[oldcoord[x]],cw[oldcoord[y]]
    for i in range(3,k):
        parts=[u]+blocks[i]+cw[2:i]+[v];U=sum(parts)
        cuts=list(accumulate(parts))[:-1]
        assert all(any(a<=s<=U-b for s in cuts) for a,b,_ in boxes)
        boxes=[(a,b,c+cw[i]) for a,b,c in boxes]+[(s,U-s,cw[i]) for s in cuts]
    D=sum(w)+sum(cw);assert all(sum(v)==D for v in boxes)
    if large:return len(boxes),0
    cap={}
    for a,b,c in boxes:
        for x in range(a):
            for y in range(b):cap[x,y]=max(cap.get((x,y),0),c)
    enum=Counter()
    for (x,y),h in cap.items():enum[x+y]+=1;enum[x+y+h]-=1
    pol=list(accumulate(enum[j] for j in range(D-2)))
    ws=cw+w;actual=[(j,k+x,k+y) for j,row in enumerate(lines) for x,y in row]
    seen={s for f in actual for s in combinations(sorted(f),2)}
    full=actual+[s for s in combinations(range(n+k),2) if s not in seen]
    num=Counter({0:1})
    for group in full:num[D-sum(ws[j] for j in group)]-=1
    for j,ww in enumerate(ws):num[D-ww]+=sum(j in group for group in full)-1
    expected=[num[j] for j in range(D-2)]
    for _ in range(3):expected=list(accumulate(expected))
    assert pol==expected
    return len(boxes),sum(pol)


if __name__=='__main__':
    rng=Random(281094);count=boxes=volume=0
    for i in range(180):
        n=rng.randint(4,19);k=rng.randint(4,12);b,v=run(rng,n,k,i%3>0)
        count+=1;boxes+=b;volume+=v
    print('Espacios',count,'cajas finales',boxes,'monomios cotejados',volume)
