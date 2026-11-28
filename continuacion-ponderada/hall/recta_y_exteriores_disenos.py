"""Líneas afines completas, más caps exteriores ubicados en una capa disjunta."""
from collections import Counter
from itertools import combinations,product,accumulate
from random import Random
from math import comb
from disenos_y_caps import plane,board,ranked


def affine3(q):
    red={4:7,8:11}.get(q)
    def add(x,y):return x^y if red else (x+y)%q
    def mul(x,y):
        if not red:return x*y%q
        z=0
        while y:
            if y&1:z^=x
            x<<=1;y>>=1
            if x>=q:x^=red
        return z
    pts=list(product(range(q),repeat=3));idx={p:i for i,p in enumerate(pts)}
    directions=[v for v in pts if v!=(0,0,0) and next(x for x in v if x)==1]
    lines=set()
    for d in directions:
        for p in pts:
            line=frozenset(idx[tuple(add(x,mul(t,y)) for x,y in zip(p,d))] for t in range(q));lines.add(line)
    L=set(idx[x,0,0] for x in range(q));cap={idx[x,mul(x,x),1] for x in range(q)}
    return set(range(len(pts))),list(lines),L,cap


def sample(U,lines,L,X,r,stats):
    k=len(L);c=k-2;d=c+1;n=(len(U)-1)//d;F=U-L-X;E=L|X;m=len(E)-1
    for line in lines:assert line==L or len(line&E)<=2
    assert len(lines)*comb(k,2)==comb(len(U),2) and all(len(v)==k for v in lines)
    g,dist,types=board(c,n,m,r,long_line=True);stats.update(types)
    fw=len(F);dif=Counter()
    for (u,v),z in dist.items():
        h=fw-2-u-v-z;assert h>=0
        dif[u+v]+=1;dif[u+v+h]-=1
    base=list(accumulate(dif[i] for i in range(fw-2)))
    assert base==ranked(lines,{p:1 for p in U},F)
    b=r.randrange(1,4);w={p:(b if p in F else r.randrange(1,4*b+3)) for p in U}
    A=list(X);r.shuffle(A);x=A[-1];w[x]=r.randrange(c*b,(c+3)*b)
    Ls=list(L);r.shuffle(Ls);rebuild=A+Ls;alive=set(F);parts=[j*b for j in g];h=ranked(lines,w,F)
    final=None;inserted=0
    for pos,u in enumerate(rebuild):
        actual=sorted(sum(w[y] for y in l&alive) for l in lines if u in l and l&alive)
        assert actual==sorted(parts)
        N=sum(parts);deg=[0]*(N-1);deg[0]=1
        for val in parts:
            if val>1:deg[N-val]-=1
        E2=list(accumulate(accumulate(deg)));t=w[u]
        H=[0]*t+h;dif=[0]*(len(H)+1)
        for i,v in enumerate(E2):dif[i]+=v;dif[i+t]-=v
        h=[v+z for v,z in zip(H,accumulate(dif))]
        alive.add(u);old=list(accumulate(parts))[:-1]
        if pos+1<len(A):
            at=m-1-pos;parts[at]+=t
        elif pos+1==len(A):
            assert parts[:k]==[c*b]*k
            parts[:k]=[t+c*b]+[d*b]*(k-2)
        elif pos+1<len(rebuild):
            if inserted:parts[0]+=t
            else:parts.insert(0,t)
            inserted+=1
        if alive!=U:
            new=list(accumulate(parts))[:-1]
            assert all(any(j<=z<=j+t for z in new) for j in old)
    assert h==ranked(lines,w,U)
    stats.update(espacios=1,celdas=len(dist),monomios=sum(h),varios_exteriores=len(X)>1)


def main():
    r=Random(51329);st=Counter()
    for q in [3,4,5,7,8]:
        U,lines,cap=plane(q);L=set(lines[0])
        for j in range(3):sample(set(U),lines,L,{r.choice(sorted(U-L))},r,st)
        if q not in (4,5,7):continue
        U,lines,L,cap=affine3(q)
        for j in range(3):sample(U,lines,L,set(r.sample(sorted(cap),r.randrange(2,len(cap)+1))),r,st)
    print(dict(st),flush=True)
    total=Counter()
    for c in range(2,9):
        for n in range(c+2,17):
            if n*(n-1)%(c+2):continue
            for m in set(range(max(c+2,n-3),n+1)):
                _,wall,types=board(c,n,m,r,True)
                total.update(types);total.update(tableros=1,celdas=len(wall))
    print('Pruebas estructurales adicionales',dict(total))
if __name__=='__main__':main()
