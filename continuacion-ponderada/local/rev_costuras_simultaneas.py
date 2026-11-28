"""Caminos en partes distintas, con pesos libres sólo para las costuras fuertes."""
from collections import Counter
from itertools import accumulate,combinations
from random import Random
from rev_costura_de_pisos import floors
from prolongar_maxima import allocate
from rev_pegado_masa_cinco import lines_on
from recta_y_centro import check_h

def one_path(rows,goal,strong,blocked,rng):
    n=len(rows);cells=[];edges=[]
    for g in rows:
        cells.append([(j,s) for j,s in enumerate(g) for _ in range(s)])
        edges.append(set(list(accumulate(g))[:-1]))
    def rec(i,v):
        j,size=cells[i][v]
        if (i,j) in blocked or goal[size]==0:return None
        if i+1==n:return [(v,j)]
        goal[size]-=1;vs=[v,v-1];rng.shuffle(vs);path=None
        for w in vs:
            if 0<=w<len(cells[i+1]) and (not strong or v not in edges[i+1] or (v if w==v else v+1) in edges[i]):
                rem=rec(i+1,w)
                if rem is not None:path=[(v,j)]+rem;break
        goal[size]+=1;return path
    vv=list(range(len(cells[0])));rng.shuffle(vv)
    for v in vv:
        out=rec(0,v)
        if out:return out
    return None

def verify(rows,paths,w,b,n,ls,marks):
    z=0;boxes=[];prev=None;trans=0
    for i,g in enumerate(rows):
        new=[b*s for s in g];h=[path[i][1] for path in paths];assert len(h)==len(set(h))
        for j,a in zip(h,w):new[j]+=a-b
        c=list(accumulate(new))[:-1];total=sum(new);z+=b
        if prev:
            for x in c:
                assert any(x<=u<=x+b for u in prev);trans+=1
        prev=c;boxes.extend((j,total-j,z) for j in c)
    mult=[b]*n
    for v,a in zip(marks,w):mult[v]=a
    return check_h(boxes,n,[e for e in ls if len(e)>=3],mult),trans

def main():
    rng=Random(8818821);st=Counter()
    for t in range(220):
        n=rng.randrange(7,17);L=[];seen=set()
        for j in range(3*n):
            g=tuple(sorted(rng.sample(range(n),rng.randint(3,min(6,n-1)))));pairs=set(combinations(g,2))
            if not pairs&seen:L.append(g);seen|=pairs
        ls=lines_on(range(n),L);A=max(ls,key=len);k=n-len(A)
        C=allocate([len(A)]+[1]*k,[l for l in ls if l!=A])
        mark=rng.sample(A,min(rng.choice([2,2,3]),len(A)));m=len(mark)
        dom=[int(j==0 or t%4==0) for j in range(m)]
        goal=[Counter(s for g in ls if p in g and g!=A for s in range(1,len(g))) for p in mark]
        solved=False
        for _ in range(30):
            rows=floors(n,k,C,rng)
            if not rows:continue
            used=set();paths=[]
            for target,strong in zip(goal,dom):
                path=one_path(rows,target,strong,used,rng)
                if not path:break
                used|={(i,j) for i,(v,j) in enumerate(path)};paths.append(path)
            if len(paths)<m:continue
            for b in (2,4):
                w=[rng.randrange(b+1,3*b+2) if strong else rng.randint(1,b) for strong in dom]
                v,steps=verify(rows,paths,w,b,n,ls,mark);st['monomios']+=v;st['ventanas']+=steps
            st['con_tres_marcados']+=(m==3);st['todas_fuertes']+=all(dom);solved=True;break
        st['geometrias']+=1;st['con_testigo']+=solved
    print(dict(st));assert st['con_tres_marcados']>10
if __name__=='__main__':main()
