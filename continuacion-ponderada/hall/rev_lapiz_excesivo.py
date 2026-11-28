"""Construye la primera pared por distancias y verifica las incorporaciones por rayos."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'local/solver'))
from marcas import solve,objetivo
from disenos_y_caps import ranked
from rev_nucleo_comun import volumeboxes
from itertools import combinations,accumulate
from random import Random
from collections import Counter


def trial(k,rng,st):
    nr=3+k%6;p=0;start=1;B=set();Y=set();rays=[];w={p:2+rng.randrange(22)}
    for j in range(nr):
        n=(rng.randrange(3) if k%6 else 0) if k%9 else int(j==0)*min(k//9,7)
        if j==0 and k%7==1:n=5
        m=rng.randrange(1,4);bb=set(range(start,start+n));yy=set(range(start+n,start+n+m));rays.append((bb,yy))
        B.update(bb);Y.update(yy);w.update(dict.fromkeys(bb,1));w.update({q:rng.choice((2,2,3)) for q in yy});start+=n+m
    U=B|Y|{p};ls=[];edges=set()
    def add(g):
        g=frozenset(g);pairs=set(combinations(sorted(g),2))
        if edges&pairs:return False
        edges.update(pairs);ls.append(g);return True
    for b,y in rays:assert add(b|y|{p})
    take=[rng.choice(sorted(b)) for b,y in rays if b]
    if len(take)>=3:add(take[:min(len(take),7)])
    opts=list(combinations(sorted(B|Y),3));rng.shuffle(opts)
    for line in opts:
        if all(sum(w[x] for x in line if x!=q)<=3 for q in line if q in Y) and rng.randrange(8)==0:add(line)
    ls.extend(frozenset(pair) for pair in combinations(sorted(U),2) if pair not in edges)
    active=B|{p};S=len(B);rank3=lambda s:len(s)>=3 and all(not s.issubset(l) for l in ls)
    boxes=[];groups=sorted((len(x) for x,y in rays if x),reverse=True);F=S+w[p]
    if rank3(active):
        if not rank3(B):boxes=[(S-c,c,w[p]) for c in list(accumulate(groups))[:-1]]
        else:
            bl=[l&active for l in ls if len(l&active)>1];ans,marks=solve(groups,objetivo(bl,p,w),3000)
            if ans!='sat':st['semillas_sin_resolver']+=1;return
            boxes=[(x+1,y+1,F-2-x-y) for x,y in marks];st['semillas_SAT']+=1
        assert all(x<=S-max(groups) and z>=w[p] for x,y,z in boxes)
    for bg,hs in sorted(rays,key=lambda v:-len(v[0])):
        past=0
        for q in sorted(hs):
            attached=[l&active for l in ls if q in l and l&active];first=next(g for g in attached if p in g);rest=[sum(w[x] for x in g) for g in attached if g!=first]
            assert max(rest,default=0)<=3;assert sum(w[x] for x in first)==w[p]+len(bg)+past
            parts=[w[p]+len(bg)+past]+rest;cs=list(accumulate(parts))[:-1];A=w[q]
            for x,y,z in boxes:assert x<=S-len(bg)-past and z>=2 and any(y<=c<=F-x for c in cs)
            boxes=[(x,y,z+A) for x,y,z in boxes]+[(F-c,c,A) for c in cs];st['pisos']+=1;S+=A;F+=A;past+=A;active.add(q)
            assert bool(boxes)==rank3(active)
    hn=volumeboxes(boxes,F);assert hn==ranked(ls,w,U);st.update(geometrias=1,monomios=sum(hn))


def main():
    r=Random(18468);st=Counter()
    for i in range(88):trial(i,r,st)
    print(dict(st))
if __name__=='__main__':main()
