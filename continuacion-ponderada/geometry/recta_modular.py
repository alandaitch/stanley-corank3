"""Arma pilas con cantidad arbitraria de bloques atravesados por una recta común."""
from itertools import combinations,permutations,accumulate
from random import Random
from collections import Counter
from pathlib import Path
from nbc import href


def completar(V,large):
    out=list(map(frozenset,large))
    for i,j in combinations(V,2):
        ng=sum({i,j}<=l for l in out)
        assert ng<=1
        if not ng:out.append(frozenset((i,j)))
    return out

def sucesor(old,row,w):
    cuts=lambda x:tuple(accumulate(sum(w[j] for j in g) for g in x))[:-1]
    l,r=cuts(old),cuts(row)
    gap=sum(w[i] for g in old for i in g)-sum(w[i] for g in row for i in g)
    return all(any(c<=a<=c+gap for a in l) for c in r)

def local(V,R,ls,w):
    def rec(rest,prev):
        if rest==R:return []
        for p in sorted(rest-R,key=lambda i:-w[i]):
            rem=rest-{p};g=tuple(l&rem for l in ls if p in l and l&rem)
            for row in permutations(g):
                if prev and not sucesor(prev,row,w):continue
                ans=rec(rem,row)
                if ans is not None:return [(p,row)]+ans
        return None
    return rec(V,None)


def modulo(k,kind,rnd):
    if kind==0:
        h=4;anchor=4;lines=[]
        # Dos anclas identifican exclusivamente aristas opuestas de un cuadrángulo.
        for j in (1,2,3):
            u={0,j};v=set(range(4))-u
            lines.append(u|{anchor});anchor+=1
            if j<3:lines.append(v|{anchor-1})
            else:lines.append(v|{anchor});anchor+=1
    elif kind==1:
        h=rnd.randrange(3,8);anchor=h+2;lines=[set(range(h))|{h}]
    else:
        h=3;anchor=5;lines=[{0,1,3},{0,2,4}]
    R=set(range(h,anchor));V=set(range(anchor));lines.append(R)
    V={i+k for i in V};R={i+k for i in R};lines=[{i+k for i in l} for l in lines]
    return V,R,lines


def unir(a,b):
    VA,RA,fa,pa=a;VB,RB,fb,pb=b
    q,first=pb[0]
    singles=lambda pts:tuple(frozenset([p]) for p in pts)
    right=singles([q]+[i for g in first for i in sorted(g)])
    left=pa[-1][1]
    assert set(left)==set(singles(RA))
    pile=[(p,r+right) for p,r in pa]+[(p,left+r) for p,r in pb]
    L=RA|RB;F=[l for l in fa if l!=RA]+[l for l in fb if l!=RB]+[L]
    return VA|VB,L,F,pile


def revisar(mod,w):
    V,R,F,pile=mod;ls=completar(V,F);prev=None;rest=set(V);offset=0
    d=sum(w)-3;num=Counter()
    for p,r in pile:
        rest.remove(p)
        assert set(r)=={l&rest for l in ls if p in l and l&rest}
        assert prev is None or sucesor(prev,r,w)
        prev=r
        total=sum(w[j] for j in rest);start=0
        for g in r[:-1]:
            size=sum(w[j] for j in g);X=total-start-size;Y=size;Z=w[p]
            # Numerador del bloque rectangular y^start [X][Y][Z].
            for a in (0,X):
                for b in (0,Y):
                    for c in (0,Z):
                        num[offset+start+a+b+c]+=(-1)**sum(bool(v) for v in (a,b,c))
            start+=size
        offset+=w[p]
    assert rest==R
    coef=[num[k] for k in range(d+1)]
    for _ in range(3):coef=list(accumulate(coef))
    assert coef==href(ls,w)
    return sum(coef)


if __name__=='__main__':
    rnd=Random(55329);nmon=0
    for nmod in (2,3,4,5,6,8,10):
        parts=[];w=[];i=0
        for j in range(nmod):
            V,R,F=modulo(i,j%3,rnd);i+=len(V)
            w+= [rnd.randrange(1,8) for p in V]
            pile=local(V,R,completar(V,F),w);assert pile
            parts.append((V,R,F,pile))
        whole=parts[0]
        for b in parts[1:]:whole=unir(whole,b)
        mon=revisar(whole,w);nmon+=mon
        print('módulos',nmod,'puntos',i,'peso total',sum(w),'monomios',mon)
    print('monomios en total',nmon)
